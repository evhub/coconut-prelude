#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcab14805

# Compiled with Coconut version 3.4.0-post_dev6
# This file was compiled from ../../prelude-source/Data/Aeson.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Aeson: JSON (the aeson package).

JSON values are the Value sum type (Object, Array, String, Number, Bool,
Null), so they can be built and taken apart with pattern matching.
toJSON and fromJSON convert to and from Python values, choosing a
conversion from the type, much as aeson's ToJSON and FromJSON instances
(with Generic deriving) do:

    import prelude.Data.Aeson as A

    data Person(name: str, age: int, email: Maybe[str])

    A.encode(Person("Ada", 36, nothing)) == b'{"name":"Ada","age":36,"email":null}'
    A.decode(Person, b'{"name":"Ada","age":36}') == Just(Person("Ada", 36, nothing))
    A.eitherDecode(Person, b'{"name":"Ada"}')
    # Left('Error in $: parsing Person failed, key "age" not found')

Types convert as follows: None, bool, int, float, and str to Null, Bool,
Number, and String; lists, tuples, and sets to Arrays; mappings to Objects
(int keys become strings); Maybe to its value or null, Either to
{"Left": x} or {"Right": y}; a data type to an Object of its fields; and
a union's variants to Objects with a "tag" field naming the variant (or,
if no variant has fields, to the variant's name as a String). Define __toJSON__
(returning a Value) and a static __parseJSON__ (taking a Value and
returning Either an error or the result) to override them. Decoding to
T.Any gives plain Python values (dicts, lists, and so on).

The aeson operators (.:) and (.:?) can't be custom operators (Coconut
operators can't contain ':'), and (.=) is Coconut's own, so they are the
functions field, fieldMaybe, and pair; (.!=) is an operator.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev6', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import json as _json  #34 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    import typing as T  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    try:  #35 (line in Coconut source)
        T = _coconut.typing  #35 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #35 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #35 (line in Coconut source)
import collections.abc as _abc  #36 (line in Coconut source)

from prelude.base.instances import defines  #38 (line in Coconut source)
from prelude.base.instances import method  #38 (line in Coconut source)
from prelude.base.types import Maybe  #39 (line in Coconut source)
from prelude.base.types import Just  #39 (line in Coconut source)
from prelude.base.types import Nothing  #39 (line in Coconut source)
from prelude.base.types import nothing  #39 (line in Coconut source)
from prelude.base.types import Either  #39 (line in Coconut source)
from prelude.base.types import Left  #39 (line in Coconut source)
from prelude.base.types import Right  #39 (line in Coconut source)
from prelude.util import _union_of as _variant_base  #40 (line in Coconut source)
from prelude.util import _union_variants as _cases  #40 (line in Coconut source)
from prelude.util import type_parts  #40 (line in Coconut source)


# Values:


class _coconut_union_Value(_coconut.union_base):  #46 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int
    --  or a float
    """  #51 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Object], _coconut.typing.Type[Array], _coconut.typing.Type[String], _coconut.typing.Type[Number], _coconut.typing.Type[Bool], _coconut.typing.Type[Null]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'String', 'Number', 'Bool', 'Null')  #46 (line in Coconut source)
_coconut_union_Value.__name__ = _coconut_union_Value.__qualname__ = _coconut_py_str('Value')  #46 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.typing.NamedTuple("Object", [("items", 'T.Mapping[str, T.Any]')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('items',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class Array(_coconut_union_Value, _coconut.typing.NamedTuple("Array", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('elems',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class String(_coconut_union_Value, _coconut.typing.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('text',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class Number(_coconut_union_Value, _coconut.typing.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float]')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('n',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class Bool(_coconut_union_Value, _coconut.typing.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('b',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)



if TYPE_CHECKING:  #46 (line in Coconut source)
    Value = Object | Array | String | Number | Bool | Null  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, String, Number, Bool, Null)  #46 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #46 (line in Coconut source)
    Value = _coconut_union_Value  #46 (line in Coconut source)

def _value_type_name(v: T.Any) -> str:  #60 (line in Coconut source)
    return type(v).__name__ if (isinstance)(v, Value) else "a non-Value"  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #60 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #63 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #68 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(kwargs.items())  #70 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #63 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #73 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #76 (line in Coconut source)
    return (key, toJSON(value))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #73 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
emptyArray: Value = Array(())  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)


# Encoding:


def _all_nullary(base: type) -> bool:  #87 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #87 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def toJSON(x: T.Any) -> Value:  #91 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #91 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_mark_as_match  #94 (line in Coconut source)
    def toJSON(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #91 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #91 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #91 (line in Coconut source)
        while True:  #91 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #91 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #91 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #91 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #91 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #91 (line in Coconut source)
            if not _coconut_match_check_0:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #96 (line in Coconut source)
                if TYPE_CHECKING:  #96 (line in Coconut source)
                    x = _coconut_sentinel  #96 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #96 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Value):  #96 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #96 (line in Coconut source)
                        x = _coconut_match_set_name_x  #96 (line in Coconut source)

                if _coconut_match_check_0:  #96 (line in Coconut source)

                        return x  #96 (line in Coconut source)

            if not _coconut_match_check_0:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #97 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #97 (line in Coconut source)
                if TYPE_CHECKING:  #97 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #97 (line in Coconut source)
                    x = _coconut_sentinel  #97 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #97 (line in Coconut source)
                        x = _coconut_match_set_name_x  #97 (line in Coconut source)
                if _coconut_match_check_0 and not ((defines)(x, "__toJSON__")):  #97 (line in Coconut source)
                    _coconut_match_check_0 = False  #97 (line in Coconut source)

                if _coconut_match_check_0:  #97 (line in Coconut source)

                        if TYPE_CHECKING:  #97 (line in Coconut source)
                            assert (defines)(x, "__toJSON__")  #97 (line in Coconut source)
                        return _coconut_tail_call_of(method(x, "__toJSON__"))()  #97 (line in Coconut source)

            if not _coconut_match_check_0:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #98 (line in Coconut source)
                if TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #98 (line in Coconut source)
                if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)

                if _coconut_match_check_0:  #98 (line in Coconut source)

                        return _coconut_tail_call_of(Null)()  #98 (line in Coconut source)

            if not _coconut_match_check_0:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #99 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #99 (line in Coconut source)
                if TYPE_CHECKING:  #99 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #99 (line in Coconut source)
                    x = _coconut_sentinel  #99 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, bool):  #99 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_match_check_0:  #99 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #99 (line in Coconut source)
                        x = _coconut_match_set_name_x  #99 (line in Coconut source)

                if _coconut_match_check_0:  #99 (line in Coconut source)

                        return _coconut_tail_call_of(Bool)(x)  #99 (line in Coconut source)

            if not _coconut_match_check_0:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #100 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #100 (line in Coconut source)
                if TYPE_CHECKING:  #100 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                    x = _coconut_sentinel  #100 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #100 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, (int, float)):  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
                if _coconut_match_check_0:  #100 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #100 (line in Coconut source)
                        x = _coconut_match_set_name_x  #100 (line in Coconut source)

                if _coconut_match_check_0:  #100 (line in Coconut source)

                        return _coconut_tail_call_of(Number)(x)  #100 (line in Coconut source)

            if not _coconut_match_check_0:  #101 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #101 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #101 (line in Coconut source)
                if TYPE_CHECKING:  #101 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                    x = _coconut_sentinel  #101 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #101 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, str):  #101 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
                if _coconut_match_check_0:  #101 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #101 (line in Coconut source)
                        x = _coconut_match_set_name_x  #101 (line in Coconut source)

                if _coconut_match_check_0:  #101 (line in Coconut source)

                        return _coconut_tail_call_of(String)(x)  #101 (line in Coconut source)

            if not _coconut_match_check_0:  #102 (line in Coconut source)
                if not TYPE_CHECKING:  #102 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #102 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Just)):  #102 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
                    if TYPE_CHECKING:  #102 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_sentinel  #102 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_sentinel  #102 (line in Coconut source)
                        _coconut_match_temp_7 = False  # type: _coconut.bool  #102 (line in Coconut source)
                        y = _coconut_sentinel  #102 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #102 (line in Coconut source)
                        _coconut_match_temp_8 = Just  #102 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, _coconut_match_temp_8)):  #102 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_0 = True  #102 (line in Coconut source)
                    if _coconut_match_check_0:  #102 (line in Coconut source)
                        _coconut_match_check_0 = False  #102 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #102 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #102 (line in Coconut source)
                            if _coconut_match_temp_6:  #102 (line in Coconut source)
                                if TYPE_CHECKING:  #102 (line in Coconut source)
                                    _coconut_match_temp_9 = _coconut_match_temp_5  #102 (line in Coconut source)
                                else:  #102 (line in Coconut source)
                                    _coconut_match_temp_9 = _coconut_tuple_getitem(_coconut_match_temp_5, _coconut_all_fields)  #102 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_9) >= 1:  #102 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_9[0]  #102 (line in Coconut source)
                                    _coconut_match_temp_10 = (_coconut.len(_coconut_match_temp_9) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_5, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_match_temp_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_5, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #102 (line in Coconut source)
                                    if _coconut_match_temp_10:  #102 (line in Coconut source)
                                        _coconut_match_check_0 = True  #102 (line in Coconut source)
                            if _coconut_match_check_0:  #102 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #102 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #102 (line in Coconut source)

                        if not _coconut_match_check_0:  #102 (line in Coconut source)
                            if not _coconut_match_temp_6:  #102 (line in Coconut source)
                                if TYPE_CHECKING:  #102 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_5, Just)  #102 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut_self_match(Just, _coconut_match_temp_5)  #102 (line in Coconut source)
                                else:  #102 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut_self_match(Just, _coconut_match_temp_5)  #102 (line in Coconut source)
                                _coconut_match_check_0 = True  #102 (line in Coconut source)
                            if _coconut_match_check_0:  #102 (line in Coconut source)
                                _coconut_match_check_0 = False  #102 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #102 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_sentinel  #102 (line in Coconut source)
                                    if _coconut_match_temp_7:  #102 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_5  #102 (line in Coconut source)
                                        _coconut_match_check_0 = True  #102 (line in Coconut source)
                                    if _coconut_match_check_0:  #102 (line in Coconut source)
                                        if _coconut_match_set_name_y is not _coconut_sentinel:  #102 (line in Coconut source)
                                            y = _coconut_match_set_name_y  #102 (line in Coconut source)

                                if not _coconut_match_check_0:  #102 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_sentinel  #102 (line in Coconut source)
                                    if not _coconut_match_temp_7:  #102 (line in Coconut source)
                                        _coconut_match_temp_11 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #102 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_11) is not _coconut.tuple:  #102 (line in Coconut source)
                                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #102 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_11) < 1:  #102 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_11),))  #102 (line in Coconut source)
                                        _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_5, _coconut_match_temp_11[0], _coconut_sentinel)  #102 (line in Coconut source)
                                        if _coconut_match_temp_12 is not _coconut_sentinel:  #102 (line in Coconut source)
                                            _coconut_match_set_name_y = _coconut_match_temp_12  #102 (line in Coconut source)
                                            _coconut_match_check_0 = True  #102 (line in Coconut source)
                                    if _coconut_match_check_0:  #102 (line in Coconut source)
                                        if _coconut_match_set_name_y is not _coconut_sentinel:  #102 (line in Coconut source)
                                            y = _coconut_match_set_name_y  #102 (line in Coconut source)





                if _coconut_match_check_0:  #102 (line in Coconut source)

                        try:  #102 (line in Coconut source)
                            _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #102 (line in Coconut source)
                        except _coconut.NameError:  #102 (line in Coconut source)
                            _coconut_tre_check_0 = False  #102 (line in Coconut source)
                        if _coconut_tre_check_0:  #102 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #102 (line in Coconut source)
                            continue  #102 (line in Coconut source)
                        else:  #102 (line in Coconut source)
                            return _coconut_tail_call_of(toJSON)(y)  #102 (line in Coconut source)


            if not _coconut_match_check_0:  #103 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #103 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
                    if TYPE_CHECKING:  #103 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_sentinel  #103 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_sentinel  #103 (line in Coconut source)
                        _coconut_match_temp_15 = False  # type: _coconut.bool  #103 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0]  #103 (line in Coconut source)
                        _coconut_match_temp_16 = Nothing  #103 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, _coconut_match_temp_16)):  #103 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut.getattr(_coconut_match_temp_16, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_16)  #103 (line in Coconut source)
                            if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                _coconut_match_check_0 = True  #103 (line in Coconut source)
                    if _coconut_match_check_0:  #103 (line in Coconut source)
                        _coconut_match_check_0 = False  #103 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #103 (line in Coconut source)
                            if _coconut_match_temp_14:  #103 (line in Coconut source)
                                _coconut_match_temp_17 = (_coconut_tuple_len(_coconut_match_temp_13) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_13) <= _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_13, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_13, i) == _coconut.getattr(_coconut_match_temp_13, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_13, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_13) == 0  #103 (line in Coconut source)
                                if _coconut_match_temp_17:  #103 (line in Coconut source)
                                    _coconut_match_check_0 = True  #103 (line in Coconut source)

                        if not _coconut_match_check_0:  #103 (line in Coconut source)
                            if not _coconut_match_temp_14:  #103 (line in Coconut source)
                                if TYPE_CHECKING:  #103 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_13, Nothing)  #103 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut_self_match(Nothing, _coconut_match_temp_13)  #103 (line in Coconut source)
                                else:  #103 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut_self_match(Nothing, _coconut_match_temp_13)  #103 (line in Coconut source)
                                _coconut_match_check_0 = True  #103 (line in Coconut source)
                            if _coconut_match_check_0:  #103 (line in Coconut source)
                                _coconut_match_check_0 = False  #103 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #103 (line in Coconut source)
                                    if _coconut_match_temp_15:  #103 (line in Coconut source)
                                        _coconut_match_check_0 = True  #103 (line in Coconut source)

                                if not _coconut_match_check_0:  #103 (line in Coconut source)
                                    if not _coconut_match_temp_15:  #103 (line in Coconut source)
                                        _coconut_match_check_0 = True  #103 (line in Coconut source)





                if _coconut_match_check_0:  #103 (line in Coconut source)

                        return _coconut_tail_call_of(Null)()  #103 (line in Coconut source)

            if not _coconut_match_check_0:  #104 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Left)):  #104 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
                    if TYPE_CHECKING:  #104 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_sentinel  #104 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_sentinel  #104 (line in Coconut source)
                        _coconut_match_temp_20 = False  # type: _coconut.bool  #104 (line in Coconut source)
                        l = _coconut_sentinel  #104 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0]  #104 (line in Coconut source)
                        _coconut_match_temp_21 = Left  #104 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, _coconut_match_temp_21)):  #104 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut.getattr(_coconut_match_temp_21, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_21)  #104 (line in Coconut source)
                            if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                _coconut_match_check_0 = True  #104 (line in Coconut source)
                    if _coconut_match_check_0:  #104 (line in Coconut source)
                        _coconut_match_check_0 = False  #104 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #104 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_sentinel  #104 (line in Coconut source)
                            if _coconut_match_temp_19:  #104 (line in Coconut source)
                                if TYPE_CHECKING:  #104 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut_match_temp_18  #104 (line in Coconut source)
                                else:  #104 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut_tuple_getitem(_coconut_match_temp_18, _coconut_all_fields)  #104 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_22) >= 1:  #104 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_match_temp_22[0]  #104 (line in Coconut source)
                                    _coconut_match_temp_23 = (_coconut.len(_coconut_match_temp_22) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_22) <= _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {}) and _coconut_match_temp_22[i] == _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_18, "__match_args__") else _coconut.len(_coconut_match_temp_22) == 1  #104 (line in Coconut source)
                                    if _coconut_match_temp_23:  #104 (line in Coconut source)
                                        _coconut_match_check_0 = True  #104 (line in Coconut source)
                            if _coconut_match_check_0:  #104 (line in Coconut source)
                                if _coconut_match_set_name_l is not _coconut_sentinel:  #104 (line in Coconut source)
                                    l = _coconut_match_set_name_l  #104 (line in Coconut source)

                        if not _coconut_match_check_0:  #104 (line in Coconut source)
                            if not _coconut_match_temp_19:  #104 (line in Coconut source)
                                if TYPE_CHECKING:  #104 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_18, Left)  #104 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut_self_match(Left, _coconut_match_temp_18)  #104 (line in Coconut source)
                                else:  #104 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut_self_match(Left, _coconut_match_temp_18)  #104 (line in Coconut source)
                                _coconut_match_check_0 = True  #104 (line in Coconut source)
                            if _coconut_match_check_0:  #104 (line in Coconut source)
                                _coconut_match_check_0 = False  #104 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #104 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_sentinel  #104 (line in Coconut source)
                                    if _coconut_match_temp_20:  #104 (line in Coconut source)
                                        _coconut_match_set_name_l = _coconut_match_temp_18  #104 (line in Coconut source)
                                        _coconut_match_check_0 = True  #104 (line in Coconut source)
                                    if _coconut_match_check_0:  #104 (line in Coconut source)
                                        if _coconut_match_set_name_l is not _coconut_sentinel:  #104 (line in Coconut source)
                                            l = _coconut_match_set_name_l  #104 (line in Coconut source)

                                if not _coconut_match_check_0:  #104 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_sentinel  #104 (line in Coconut source)
                                    if not _coconut_match_temp_20:  #104 (line in Coconut source)
                                        _coconut_match_temp_24 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #104 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_24) is not _coconut.tuple:  #104 (line in Coconut source)
                                            raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #104 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_24) < 1:  #104 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_24),))  #104 (line in Coconut source)
                                        _coconut_match_temp_25 = _coconut.getattr(_coconut_match_temp_18, _coconut_match_temp_24[0], _coconut_sentinel)  #104 (line in Coconut source)
                                        if _coconut_match_temp_25 is not _coconut_sentinel:  #104 (line in Coconut source)
                                            _coconut_match_set_name_l = _coconut_match_temp_25  #104 (line in Coconut source)
                                            _coconut_match_check_0 = True  #104 (line in Coconut source)
                                    if _coconut_match_check_0:  #104 (line in Coconut source)
                                        if _coconut_match_set_name_l is not _coconut_sentinel:  #104 (line in Coconut source)
                                            l = _coconut_match_set_name_l  #104 (line in Coconut source)





                if _coconut_match_check_0:  #104 (line in Coconut source)

                        return _coconut_tail_call_of(Object)(_coconut_frozendict({"Left": toJSON(l)}))  #104 (line in Coconut source)

            if not _coconut_match_check_0:  #105 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Right)):  #105 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #105 (line in Coconut source)
                    if TYPE_CHECKING:  #105 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_sentinel  #105 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_sentinel  #105 (line in Coconut source)
                        _coconut_match_temp_28 = False  # type: _coconut.bool  #105 (line in Coconut source)
                        r = _coconut_sentinel  #105 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[0]  #105 (line in Coconut source)
                        _coconut_match_temp_29 = Right  #105 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, _coconut_match_temp_29)):  #105 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.getattr(_coconut_match_temp_29, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_29)  #105 (line in Coconut source)
                            if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                _coconut_match_check_0 = True  #105 (line in Coconut source)
                    if _coconut_match_check_0:  #105 (line in Coconut source)
                        _coconut_match_check_0 = False  #105 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #105 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #105 (line in Coconut source)
                            if _coconut_match_temp_27:  #105 (line in Coconut source)
                                if TYPE_CHECKING:  #105 (line in Coconut source)
                                    _coconut_match_temp_30 = _coconut_match_temp_26  #105 (line in Coconut source)
                                else:  #105 (line in Coconut source)
                                    _coconut_match_temp_30 = _coconut_tuple_getitem(_coconut_match_temp_26, _coconut_all_fields)  #105 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_30) >= 1:  #105 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_30[0]  #105 (line in Coconut source)
                                    _coconut_match_temp_31 = (_coconut.len(_coconut_match_temp_30) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_30) <= _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_26, "_coconut_data_defaults", {}) and _coconut_match_temp_30[i] == _coconut.getattr(_coconut_match_temp_26, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_26, "__match_args__") else _coconut.len(_coconut_match_temp_30) == 1  #105 (line in Coconut source)
                                    if _coconut_match_temp_31:  #105 (line in Coconut source)
                                        _coconut_match_check_0 = True  #105 (line in Coconut source)
                            if _coconut_match_check_0:  #105 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #105 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #105 (line in Coconut source)

                        if not _coconut_match_check_0:  #105 (line in Coconut source)
                            if not _coconut_match_temp_27:  #105 (line in Coconut source)
                                if TYPE_CHECKING:  #105 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_26, Right)  #105 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut_self_match(Right, _coconut_match_temp_26)  #105 (line in Coconut source)
                                else:  #105 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut_self_match(Right, _coconut_match_temp_26)  #105 (line in Coconut source)
                                _coconut_match_check_0 = True  #105 (line in Coconut source)
                            if _coconut_match_check_0:  #105 (line in Coconut source)
                                _coconut_match_check_0 = False  #105 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #105 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_sentinel  #105 (line in Coconut source)
                                    if _coconut_match_temp_28:  #105 (line in Coconut source)
                                        _coconut_match_set_name_r = _coconut_match_temp_26  #105 (line in Coconut source)
                                        _coconut_match_check_0 = True  #105 (line in Coconut source)
                                    if _coconut_match_check_0:  #105 (line in Coconut source)
                                        if _coconut_match_set_name_r is not _coconut_sentinel:  #105 (line in Coconut source)
                                            r = _coconut_match_set_name_r  #105 (line in Coconut source)

                                if not _coconut_match_check_0:  #105 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_sentinel  #105 (line in Coconut source)
                                    if not _coconut_match_temp_28:  #105 (line in Coconut source)
                                        _coconut_match_temp_32 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #105 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_32) is not _coconut.tuple:  #105 (line in Coconut source)
                                            raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #105 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_32) < 1:  #105 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_32),))  #105 (line in Coconut source)
                                        _coconut_match_temp_33 = _coconut.getattr(_coconut_match_temp_26, _coconut_match_temp_32[0], _coconut_sentinel)  #105 (line in Coconut source)
                                        if _coconut_match_temp_33 is not _coconut_sentinel:  #105 (line in Coconut source)
                                            _coconut_match_set_name_r = _coconut_match_temp_33  #105 (line in Coconut source)
                                            _coconut_match_check_0 = True  #105 (line in Coconut source)
                                    if _coconut_match_check_0:  #105 (line in Coconut source)
                                        if _coconut_match_set_name_r is not _coconut_sentinel:  #105 (line in Coconut source)
                                            r = _coconut_match_set_name_r  #105 (line in Coconut source)





                if _coconut_match_check_0:  #105 (line in Coconut source)

                        return _coconut_tail_call_of(Object)(_coconut_frozendict({"Right": toJSON(r)}))  #105 (line in Coconut source)

            if not _coconut_match_check_0:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #106 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #106 (line in Coconut source)
                if TYPE_CHECKING:  #106 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                    x = _coconut_sentinel  #106 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #106 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_0 = True  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #106 (line in Coconut source)
                        x = _coconut_match_set_name_x  #106 (line in Coconut source)
                if _coconut_match_check_0 and not ((hasattr)(x, "_fields")):  #106 (line in Coconut source)
                    _coconut_match_check_0 = False  #106 (line in Coconut source)

                if _coconut_match_check_0:  #106 (line in Coconut source)

                        if TYPE_CHECKING:  #106 (line in Coconut source)
                            assert (hasattr)(x, "_fields")  #106 (line in Coconut source)
                        return _coconut_tail_call_of(_data_to_json)(x)  #106 (line in Coconut source)

            if not _coconut_match_check_0:  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #107 (line in Coconut source)
                if TYPE_CHECKING:  #107 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                    x = _coconut_sentinel  #107 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #107 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_35, _abc.Mapping):  #107 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
                if _coconut_match_check_0:  #107 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #107 (line in Coconut source)
                        x = _coconut_match_set_name_x  #107 (line in Coconut source)

                if _coconut_match_check_0:  #107 (line in Coconut source)

                        return _coconut_tail_call_of(_mapping_to_json)(x)  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #108 (line in Coconut source)
                if TYPE_CHECKING:  #108 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                    x = _coconut_sentinel  #108 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_36, (frozenset, set)):  #108 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #108 (line in Coconut source)
                        x = _coconut_match_set_name_x  #108 (line in Coconut source)

                if _coconut_match_check_0:  #108 (line in Coconut source)

                        return _coconut_tail_call_of(Array)(tuple(map(toJSON, _sorted_if_possible(x))))  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                    x = _coconut_sentinel  #109 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_37, _abc.Iterable):  #109 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37  #109 (line in Coconut source)
                        if not _coconut_match_kwargs:  #109 (line in Coconut source)
                            _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #109 (line in Coconut source)
                        x = _coconut_match_set_name_x  #109 (line in Coconut source)
                if _coconut_match_check_0 and not (not (isinstance)(x, (bytes, bytearray))):  #109 (line in Coconut source)
                    _coconut_match_check_0 = False  #109 (line in Coconut source)

                if _coconut_match_check_0:  #109 (line in Coconut source)

                        if TYPE_CHECKING:  #109 (line in Coconut source)
                            assert not (isinstance)(x, (bytes, bytearray))  #109 (line in Coconut source)
                        return _coconut_tail_call_of(Array)(tuple(map(toJSON, x)))  #109 (line in Coconut source)

            if not _coconut_match_check_0:  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #110 (line in Coconut source)
                if TYPE_CHECKING:  #110 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                    x = _coconut_sentinel  #110 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_0 = True  #110 (line in Coconut source)
                if _coconut_match_check_0:  #110 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #110 (line in Coconut source)
                        x = _coconut_match_set_name_x  #110 (line in Coconut source)

                if _coconut_match_check_0:  #110 (line in Coconut source)

                        raise TypeError("no ToJSON instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #111 (line in Coconut source)



            if _coconut_match_check_0 is False:  #91 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON:', _coconut_match_args)  #91 (line in Coconut source)
            return None  #91 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #91 (line in Coconut source)



def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #114 (line in Coconut source)
    return sorted(xs) if all(((isinstance)(x, (int, float, str)) for x in xs)) else list(xs)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #114 (line in Coconut source)


def _data_to_json(x: T.Any) -> Value:  #118 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #126 (line in Coconut source)
    _coconut_where_fields_0 = _coconut_frozendict({name: toJSON(getattr(x, name)) for name in x._fields})  #127 (line in Coconut source)


    return (String(type(x).__name__) if _coconut_where_base_0 is not None and _all_nullary(_coconut_where_base_0) else Object(_coconut_frozendict({"tag": String(type(x).__name__)}) | _coconut_where_fields_0) if _coconut_where_base_0 is not None else Object(_coconut_where_fields_0))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_to_json)  #118 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #119 (line in Coconut source)
    if all(((isinstance)(k, (str, int)) and not (isinstance)(k, bool) for k in m)):  #130 (line in Coconut source)
        return _coconut_tail_call_of(Object)(_coconut_frozendict({str(k): toJSON(v) for k, v in m.items()}))  #130 (line in Coconut source)
    return _coconut_tail_call_of(Array)(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items())))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #130 (line in Coconut source)


def _plain(v: Value) -> T.Any:  #137 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #138 (line in Coconut source)
    _coconut_case_match_to_0 = v  #139 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #140 (line in Coconut source)
    if TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #140 (line in Coconut source)
        items = _coconut_sentinel  #140 (line in Coconut source)
    _coconut_match_temp_39 = Object  #140 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_39)):  #140 (line in Coconut source)
        _coconut_match_temp_40 = _coconut.getattr(_coconut_match_temp_39, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_39)  #140 (line in Coconut source)
        _coconut_case_match_check_0 = True  #140 (line in Coconut source)
    if _coconut_case_match_check_0:  #140 (line in Coconut source)
        _coconut_case_match_check_0 = False  #140 (line in Coconut source)
        if not _coconut_case_match_check_0:  #140 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut_match_temp_40:  #140 (line in Coconut source)
                if TYPE_CHECKING:  #140 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_0, Object)  #140 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_case_match_to_0  #140 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #140 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_41) >= 1:  #140 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_41[0]  #140 (line in Coconut source)
                    _coconut_match_temp_42 = (_coconut.len(_coconut_match_temp_41) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_41) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_41[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_41) == 1  #140 (line in Coconut source)
                    if _coconut_match_temp_42:  #140 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_case_match_check_0:  #140 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #140 (line in Coconut source)
                    items = _coconut_match_set_name_items  #140 (line in Coconut source)

        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #140 (line in Coconut source)
            if not _coconut_match_temp_40:  #140 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_self_match(Object, _coconut_case_match_to_0)  #140 (line in Coconut source)
                _coconut_case_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_case_match_check_0:  #140 (line in Coconut source)
                _coconut_case_match_check_0 = False  #140 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #140 (line in Coconut source)
                    if _coconut_match_temp_43:  #140 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_case_match_to_0  #140 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #140 (line in Coconut source)
                    if _coconut_case_match_check_0:  #140 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #140 (line in Coconut source)
                            items = _coconut_match_set_name_items  #140 (line in Coconut source)

                if not _coconut_case_match_check_0:  #140 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #140 (line in Coconut source)
                    if not _coconut_match_temp_43:  #140 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #140 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_44) is not _coconut.tuple:  #140 (line in Coconut source)
                            raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #140 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_44) < 1:  #140 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_44),))  #140 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_44[0], _coconut_sentinel)  #140 (line in Coconut source)
                        if _coconut_match_temp_45 is not _coconut_sentinel:  #140 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_45  #140 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #140 (line in Coconut source)
                    if _coconut_case_match_check_0:  #140 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #140 (line in Coconut source)
                            items = _coconut_match_set_name_items  #140 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
        return {k: _plain(item) for k, item in items.items()}  #141 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #142 (line in Coconut source)
            elems = _coconut_sentinel  #142 (line in Coconut source)
        _coconut_match_temp_46 = Array  #142 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_46)):  #142 (line in Coconut source)
            _coconut_match_temp_47 = _coconut.getattr(_coconut_match_temp_46, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_46)  #142 (line in Coconut source)
            _coconut_case_match_check_0 = True  #142 (line in Coconut source)
        if _coconut_case_match_check_0:  #142 (line in Coconut source)
            _coconut_case_match_check_0 = False  #142 (line in Coconut source)
            if not _coconut_case_match_check_0:  #142 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #142 (line in Coconut source)
                if _coconut_match_temp_47:  #142 (line in Coconut source)
                    if TYPE_CHECKING:  #142 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, Array)  #142 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_case_match_to_0  #142 (line in Coconut source)
                    else:  #142 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #142 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_48) >= 1:  #142 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_48[0]  #142 (line in Coconut source)
                        _coconut_match_temp_49 = (_coconut.len(_coconut_match_temp_48) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_48) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_48[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_48) == 1  #142 (line in Coconut source)
                        if _coconut_match_temp_49:  #142 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_case_match_check_0:  #142 (line in Coconut source)
                    if _coconut_match_set_name_elems is not _coconut_sentinel:  #142 (line in Coconut source)
                        elems = _coconut_match_set_name_elems  #142 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #142 (line in Coconut source)
                if not _coconut_match_temp_47:  #142 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_self_match(Array, _coconut_case_match_to_0)  #142 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_case_match_check_0:  #142 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #142 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #142 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_sentinel  #142 (line in Coconut source)
                        if _coconut_match_temp_50:  #142 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_case_match_to_0  #142 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                        if _coconut_case_match_check_0:  #142 (line in Coconut source)
                            if _coconut_match_set_name_elems is not _coconut_sentinel:  #142 (line in Coconut source)
                                elems = _coconut_match_set_name_elems  #142 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #142 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_sentinel  #142 (line in Coconut source)
                        if not _coconut_match_temp_50:  #142 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut.getattr(Array, '__match_args__', ())  # type: _coconut.typing.Any  #142 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_51) is not _coconut.tuple:  #142 (line in Coconut source)
                                raise _coconut.TypeError("Array.__match_args__ must be a tuple")  #142 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_51) < 1:  #142 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Array' only supports %s)" % (_coconut.len(_coconut_match_temp_51),))  #142 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_51[0], _coconut_sentinel)  #142 (line in Coconut source)
                            if _coconut_match_temp_52 is not _coconut_sentinel:  #142 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_52  #142 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #142 (line in Coconut source)
                        if _coconut_case_match_check_0:  #142 (line in Coconut source)
                            if _coconut_match_set_name_elems is not _coconut_sentinel:  #142 (line in Coconut source)
                                elems = _coconut_match_set_name_elems  #142 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #142 (line in Coconut source)
            return [_plain(e) for e in elems]  #143 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #144 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #144 (line in Coconut source)
            text = _coconut_sentinel  #144 (line in Coconut source)
        _coconut_match_temp_53 = String  #144 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_53)):  #144 (line in Coconut source)
            _coconut_match_temp_54 = _coconut.getattr(_coconut_match_temp_53, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_53)  #144 (line in Coconut source)
            _coconut_case_match_check_0 = True  #144 (line in Coconut source)
        if _coconut_case_match_check_0:  #144 (line in Coconut source)
            _coconut_case_match_check_0 = False  #144 (line in Coconut source)
            if not _coconut_case_match_check_0:  #144 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #144 (line in Coconut source)
                if _coconut_match_temp_54:  #144 (line in Coconut source)
                    if TYPE_CHECKING:  #144 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, String)  #144 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_case_match_to_0  #144 (line in Coconut source)
                    else:  #144 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #144 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_55) >= 1:  #144 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_55[0]  #144 (line in Coconut source)
                        _coconut_match_temp_56 = (_coconut.len(_coconut_match_temp_55) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_55) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_55[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_55) == 1  #144 (line in Coconut source)
                        if _coconut_match_temp_56:  #144 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #144 (line in Coconut source)
                if _coconut_case_match_check_0:  #144 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #144 (line in Coconut source)
                        text = _coconut_match_set_name_text  #144 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #144 (line in Coconut source)
                if not _coconut_match_temp_54:  #144 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_self_match(String, _coconut_case_match_to_0)  #144 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #144 (line in Coconut source)
                if _coconut_case_match_check_0:  #144 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #144 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #144 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #144 (line in Coconut source)
                        if _coconut_match_temp_57:  #144 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_case_match_to_0  #144 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #144 (line in Coconut source)
                        if _coconut_case_match_check_0:  #144 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #144 (line in Coconut source)
                                text = _coconut_match_set_name_text  #144 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #144 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #144 (line in Coconut source)
                        if not _coconut_match_temp_57:  #144 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #144 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_58) is not _coconut.tuple:  #144 (line in Coconut source)
                                raise _coconut.TypeError("String.__match_args__ must be a tuple")  #144 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_58) < 1:  #144 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_58),))  #144 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_58[0], _coconut_sentinel)  #144 (line in Coconut source)
                            if _coconut_match_temp_59 is not _coconut_sentinel:  #144 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_59  #144 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #144 (line in Coconut source)
                        if _coconut_case_match_check_0:  #144 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #144 (line in Coconut source)
                                text = _coconut_match_set_name_text  #144 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
            return text  #145 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
            n = _coconut_sentinel  #146 (line in Coconut source)
        _coconut_match_temp_60 = Number  #146 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_60)):  #146 (line in Coconut source)
            _coconut_match_temp_61 = _coconut.getattr(_coconut_match_temp_60, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_60)  #146 (line in Coconut source)
            _coconut_case_match_check_0 = True  #146 (line in Coconut source)
        if _coconut_case_match_check_0:  #146 (line in Coconut source)
            _coconut_case_match_check_0 = False  #146 (line in Coconut source)
            if not _coconut_case_match_check_0:  #146 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #146 (line in Coconut source)
                if _coconut_match_temp_61:  #146 (line in Coconut source)
                    if TYPE_CHECKING:  #146 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, Number)  #146 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_case_match_to_0  #146 (line in Coconut source)
                    else:  #146 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #146 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_62) >= 1:  #146 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_62[0]  #146 (line in Coconut source)
                        _coconut_match_temp_63 = (_coconut.len(_coconut_match_temp_62) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_62) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_62[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_62) == 1  #146 (line in Coconut source)
                        if _coconut_match_temp_63:  #146 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #146 (line in Coconut source)
                if _coconut_case_match_check_0:  #146 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #146 (line in Coconut source)
                        n = _coconut_match_set_name_n  #146 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #146 (line in Coconut source)
                if not _coconut_match_temp_61:  #146 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_self_match(Number, _coconut_case_match_to_0)  #146 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #146 (line in Coconut source)
                if _coconut_case_match_check_0:  #146 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #146 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #146 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #146 (line in Coconut source)
                        if _coconut_match_temp_64:  #146 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_case_match_to_0  #146 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #146 (line in Coconut source)
                        if _coconut_case_match_check_0:  #146 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #146 (line in Coconut source)
                                n = _coconut_match_set_name_n  #146 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #146 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #146 (line in Coconut source)
                        if not _coconut_match_temp_64:  #146 (line in Coconut source)
                            _coconut_match_temp_65 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #146 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_65) is not _coconut.tuple:  #146 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #146 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_65) < 1:  #146 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_65),))  #146 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_65[0], _coconut_sentinel)  #146 (line in Coconut source)
                            if _coconut_match_temp_66 is not _coconut_sentinel:  #146 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_66  #146 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #146 (line in Coconut source)
                        if _coconut_case_match_check_0:  #146 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #146 (line in Coconut source)
                                n = _coconut_match_set_name_n  #146 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
            return n  #147 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
        if TYPE_CHECKING:  #148 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #148 (line in Coconut source)
            b = _coconut_sentinel  #148 (line in Coconut source)
        _coconut_match_temp_67 = Bool  #148 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_67)):  #148 (line in Coconut source)
            _coconut_match_temp_68 = _coconut.getattr(_coconut_match_temp_67, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_67)  #148 (line in Coconut source)
            _coconut_case_match_check_0 = True  #148 (line in Coconut source)
        if _coconut_case_match_check_0:  #148 (line in Coconut source)
            _coconut_case_match_check_0 = False  #148 (line in Coconut source)
            if not _coconut_case_match_check_0:  #148 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #148 (line in Coconut source)
                if _coconut_match_temp_68:  #148 (line in Coconut source)
                    if TYPE_CHECKING:  #148 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, Bool)  #148 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_case_match_to_0  #148 (line in Coconut source)
                    else:  #148 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #148 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_69) >= 1:  #148 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_69[0]  #148 (line in Coconut source)
                        _coconut_match_temp_70 = (_coconut.len(_coconut_match_temp_69) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_69) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_69[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_69) == 1  #148 (line in Coconut source)
                        if _coconut_match_temp_70:  #148 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_case_match_check_0:  #148 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #148 (line in Coconut source)
                        b = _coconut_match_set_name_b  #148 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #148 (line in Coconut source)
                if not _coconut_match_temp_68:  #148 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_self_match(Bool, _coconut_case_match_to_0)  #148 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_case_match_check_0:  #148 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #148 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #148 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #148 (line in Coconut source)
                        if _coconut_match_temp_71:  #148 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_case_match_to_0  #148 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #148 (line in Coconut source)
                        if _coconut_case_match_check_0:  #148 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #148 (line in Coconut source)
                                b = _coconut_match_set_name_b  #148 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #148 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #148 (line in Coconut source)
                        if not _coconut_match_temp_71:  #148 (line in Coconut source)
                            _coconut_match_temp_72 = _coconut.getattr(Bool, '__match_args__', ())  # type: _coconut.typing.Any  #148 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_72) is not _coconut.tuple:  #148 (line in Coconut source)
                                raise _coconut.TypeError("Bool.__match_args__ must be a tuple")  #148 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_72) < 1:  #148 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Bool' only supports %s)" % (_coconut.len(_coconut_match_temp_72),))  #148 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_72[0], _coconut_sentinel)  #148 (line in Coconut source)
                            if _coconut_match_temp_73 is not _coconut_sentinel:  #148 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_73  #148 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #148 (line in Coconut source)
                        if _coconut_case_match_check_0:  #148 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #148 (line in Coconut source)
                                b = _coconut_match_set_name_b  #148 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #148 (line in Coconut source)
            return b  #149 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #150 (line in Coconut source)
        return None  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #137 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _from_plain(x: T.Any) -> Value:  #154 (line in Coconut source)
    """The Value for json.loads's result."""  #155 (line in Coconut source)
    _coconut_case_match_to_1 = x  #156 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #157 (line in Coconut source)
    if TYPE_CHECKING:  #157 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #157 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #157 (line in Coconut source)
        _coconut_case_match_check_1 = True  #157 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #157 (line in Coconut source)
        return _coconut_tail_call_of(Null)()  #158 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #159 (line in Coconut source)
            _coconut_match_temp_74 = False  # type: _coconut.bool  #159 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, bool):  #159 (line in Coconut source)
            _coconut_match_temp_74 = _coconut_self_match(bool, _coconut_case_match_to_1)  #159 (line in Coconut source)
            _coconut_case_match_check_1 = True  #159 (line in Coconut source)
        if _coconut_case_match_check_1:  #159 (line in Coconut source)
            _coconut_case_match_check_1 = False  #159 (line in Coconut source)
            if not _coconut_case_match_check_1:  #159 (line in Coconut source)
                if _coconut_match_temp_74:  #159 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #159 (line in Coconut source)

            if not _coconut_case_match_check_1:  #159 (line in Coconut source)
                if not _coconut_match_temp_74:  #159 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #159 (line in Coconut source)


        if _coconut_case_match_check_1 is True:  #159 (line in Coconut source)
            return _coconut_tail_call_of(Bool)(x)  #160 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #161 (line in Coconut source)
        if TYPE_CHECKING:  #161 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #161 (line in Coconut source)
            _coconut_match_temp_75 = False  # type: _coconut.bool  #161 (line in Coconut source)
            _coconut_match_temp_76 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_case_match_check_1 = True  #161 (line in Coconut source)
        if _coconut_case_match_check_1:  #161 (line in Coconut source)
            _coconut_case_match_check_1 = False  #161 (line in Coconut source)
            if not _coconut_case_match_check_1:  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, int):  #161 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_self_match(int, _coconut_case_match_to_1)  #161 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #161 (line in Coconut source)
                if _coconut_case_match_check_1:  #161 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #161 (line in Coconut source)
                    if not _coconut_case_match_check_1:  #161 (line in Coconut source)
                        if _coconut_match_temp_75:  #161 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #161 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #161 (line in Coconut source)
                        if not _coconut_match_temp_75:  #161 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #161 (line in Coconut source)



            if not _coconut_case_match_check_1:  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, float):  #161 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_self_match(float, _coconut_case_match_to_1)  #161 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #161 (line in Coconut source)
                if _coconut_case_match_check_1:  #161 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #161 (line in Coconut source)
                    if not _coconut_case_match_check_1:  #161 (line in Coconut source)
                        if _coconut_match_temp_76:  #161 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #161 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #161 (line in Coconut source)
                        if not _coconut_match_temp_76:  #161 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #161 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #161 (line in Coconut source)
            return _coconut_tail_call_of(Number)(x)  #162 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #163 (line in Coconut source)
            _coconut_match_temp_77 = False  # type: _coconut.bool  #163 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, str):  #163 (line in Coconut source)
            _coconut_match_temp_77 = _coconut_self_match(str, _coconut_case_match_to_1)  #163 (line in Coconut source)
            _coconut_case_match_check_1 = True  #163 (line in Coconut source)
        if _coconut_case_match_check_1:  #163 (line in Coconut source)
            _coconut_case_match_check_1 = False  #163 (line in Coconut source)
            if not _coconut_case_match_check_1:  #163 (line in Coconut source)
                if _coconut_match_temp_77:  #163 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #163 (line in Coconut source)

            if not _coconut_case_match_check_1:  #163 (line in Coconut source)
                if not _coconut_match_temp_77:  #163 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #163 (line in Coconut source)


        if _coconut_case_match_check_1 is True:  #163 (line in Coconut source)
            return _coconut_tail_call_of(String)(x)  #164 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #165 (line in Coconut source)
        if TYPE_CHECKING:  #165 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #165 (line in Coconut source)
            _coconut_match_temp_78 = False  # type: _coconut.bool  #165 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, list):  #165 (line in Coconut source)
            _coconut_match_temp_78 = _coconut_self_match(list, _coconut_case_match_to_1)  #165 (line in Coconut source)
            _coconut_case_match_check_1 = True  #165 (line in Coconut source)
        if _coconut_case_match_check_1:  #165 (line in Coconut source)
            _coconut_case_match_check_1 = False  #165 (line in Coconut source)
            if not _coconut_case_match_check_1:  #165 (line in Coconut source)
                if _coconut_match_temp_78:  #165 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #165 (line in Coconut source)

            if not _coconut_case_match_check_1:  #165 (line in Coconut source)
                if not _coconut_match_temp_78:  #165 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #165 (line in Coconut source)


        if _coconut_case_match_check_1 is True:  #165 (line in Coconut source)
            return _coconut_tail_call_of(Array)(tuple(map(_from_plain, x)))  #166 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #167 (line in Coconut source)
        return _coconut_tail_call_of(Object)(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #154 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #171 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_json.dumps(_plain(toJSON(x)), separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode)("utf-8")  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #171 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #180 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_json.dumps(_plain(toJSON(x)), indent=indent, ensure_ascii=False, allow_nan=False).encode)("utf-8")  #185 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #180 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #191 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #194 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    if TYPE_CHECKING:  #191 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Error], _coconut.typing.Type[Success]], ...]]'  #191 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #191 (line in Coconut source)
    else:  #191 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #191 (line in Coconut source)
_coconut_union_Result.__name__ = _coconut_union_Result.__qualname__ = _coconut_py_str('Result')  #191 (line in Coconut source)
class Error(_coconut_union_Result, _coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.union_variant):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('msg',)  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)

class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("x", 'T.Any')]), _coconut.union_variant):  #196 (line in Coconut source)
    __slots__ = ()  #196 (line in Coconut source)
    _coconut_is_data = True  #196 (line in Coconut source)
    __match_args__ = ('x',)  #196 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #196 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #196 (line in Coconut source)
    def __eq__(self, other):  #196 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #196 (line in Coconut source)
    def __hash__(self):  #196 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #196 (line in Coconut source)
    if not TYPE_CHECKING:  #196 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #196 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #196 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #196 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #196 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #196 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #196 (line in Coconut source)



if TYPE_CHECKING:  #191 (line in Coconut source)
    Result = Error | Success  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #191 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #191 (line in Coconut source)
    Result = _coconut_union_Result  #191 (line in Coconut source)

def _type_name(tp: T.Any) -> str:  #199 (line in Coconut source)
    return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #199 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #203 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(tp_name), _coconut_format_1=(expected), _coconut_format_2=(_value_type_name(v))))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #203 (line in Coconut source)


def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #207 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #208 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #210 (line in Coconut source)


    return (Right([r.x for r in _coconut_where_items_1]) if (__coconut_none_coalesce_0__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None else __coconut_none_coalesce_0__)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #207 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #213 (line in Coconut source)
# prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #215 (line in Coconut source)
        return _coconut_tail_call_of(Left)(path + _path_sep(result.x))  #215 (line in Coconut source)
    return result  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #213 (line in Coconut source)


def _path_sep(msg: str) -> str:  #218 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #218 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def _type_hints(cls: T.Any) -> T.Dict[str, T.Any]:  #222 (line in Coconut source)
    if hasattr(cls, "__annotations__"):  #223 (line in Coconut source)
        return _coconut_tail_call_of(T.get_type_hints)(cls)  #223 (line in Coconut source)
    return {}  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_hints)  #222 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #226 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #228 (line in Coconut source)


    return _coconut_where_origin_0 is Maybe or _coconut_where_origin_0 is Just or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #226 (line in Coconut source)


def _is_value_type(origin: T.Any) -> bool:  #231 (line in Coconut source)
    return origin is Value or (isinstance)(origin, type) and (issubclass)(origin, Value)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_value_type)  #231 (line in Coconut source)


def _is_array_type(origin: T.Any) -> bool:  #235 (line in Coconut source)
    return origin is tuple or origin in _SEQUENCES or origin in _SETS  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array_type)  #235 (line in Coconut source)


def _parse(tp: T.Any, v: Value) -> Either:  #239 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #240 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_0 = type_parts(tp)  #242 (line in Coconut source)


    return _parse_as(_coconut_where_origin_1, _coconut_where_args_0, tp, v)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #239 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def _parse_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, v: Value) -> Either:  #245 (line in Coconut source)
        """_parse, given tp's origin and args."""  #245 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #245 (line in Coconut source)
else:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    @_coconut_mark_as_match  #246 (line in Coconut source)
    def _parse_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)
        """_parse, given tp's origin and args."""  #245 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #245 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #245 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #245 (line in Coconut source)
        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #245 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #245 (line in Coconut source)
        if not _coconut_match_check_1:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #248 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                origin = _coconut_sentinel  #248 (line in Coconut source)
                v = _coconut_sentinel  #248 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #248 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #248 (line in Coconut source)
                if (_is_value_type)(_coconut_match_temp_79):  #248 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_79  #248 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_80  #248 (line in Coconut source)
                    if not _coconut_match_kwargs:  #248 (line in Coconut source)
                        _coconut_match_check_1 = True  #248 (line in Coconut source)
            if _coconut_match_check_1:  #248 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #248 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #248 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #248 (line in Coconut source)
                    v = _coconut_match_set_name_v  #248 (line in Coconut source)

            if _coconut_match_check_1:  #248 (line in Coconut source)

                    if (isinstance)(v, origin):  #248 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(v)  #248 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(_type_name(origin), origin.__name__, v)  #248 (line in Coconut source)

        if not _coconut_match_check_1:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #251 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #251 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #251 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #251 (line in Coconut source)
                origin = _coconut_sentinel  #251 (line in Coconut source)
                args = _coconut_sentinel  #251 (line in Coconut source)
                v = _coconut_sentinel  #251 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #251 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #251 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #251 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_81  #251 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_82  #251 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_83  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_1 = True  #251 (line in Coconut source)
            if _coconut_match_check_1:  #251 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #251 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #251 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #251 (line in Coconut source)
                    args = _coconut_match_set_name_args  #251 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #251 (line in Coconut source)
                    v = _coconut_match_set_name_v  #251 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(origin, "__parseJSON__")):  #251 (line in Coconut source)
                _coconut_match_check_1 = False  #251 (line in Coconut source)

            if _coconut_match_check_1:  #251 (line in Coconut source)

                    if TYPE_CHECKING:  #251 (line in Coconut source)
                        assert (defines)(origin, "__parseJSON__")  #251 (line in Coconut source)
                    return _coconut_tail_call_of(method(origin, "__parseJSON__"))(v, *args)  #251 (line in Coconut source)

        if not _coconut_match_check_1:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #252 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #252 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #252 (line in Coconut source)
                origin = _coconut_sentinel  #252 (line in Coconut source)
                v = _coconut_sentinel  #252 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #252 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #252 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_84  #252 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_85  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_1 = True  #252 (line in Coconut source)
            if _coconut_match_check_1:  #252 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #252 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #252 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #252 (line in Coconut source)
                    v = _coconut_match_set_name_v  #252 (line in Coconut source)
            if _coconut_match_check_1 and not (origin is T.Any or origin is object):  #252 (line in Coconut source)
                _coconut_match_check_1 = False  #252 (line in Coconut source)

            if _coconut_match_check_1:  #252 (line in Coconut source)

                    if TYPE_CHECKING:  #252 (line in Coconut source)
                        assert origin is T.Any or origin is object  #252 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(_plain(v))  #252 (line in Coconut source)

        if not _coconut_match_check_1:  #253 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs_store) and ("tp" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[3], Null)):  #253 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #253 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #253 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #253 (line in Coconut source)
                if TYPE_CHECKING:  #253 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #253 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_sentinel  #253 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_sentinel  #253 (line in Coconut source)
                    origin = _coconut_sentinel  #253 (line in Coconut source)
                    tp = _coconut_sentinel  #253 (line in Coconut source)
                if (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #253 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #253 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #253 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[3]  #253 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_88  #253 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_89  #253 (line in Coconut source)
                    _coconut_match_temp_90 = Null  #253 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_86, _coconut_match_temp_90)):  #253 (line in Coconut source)
                        _coconut_match_temp_87 = _coconut.getattr(_coconut_match_temp_90, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_90)  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_1 = True  #253 (line in Coconut source)
                if _coconut_match_check_1:  #253 (line in Coconut source)
                    _coconut_match_check_1 = False  #253 (line in Coconut source)
                    if not _coconut_match_check_1:  #253 (line in Coconut source)
                        if _coconut_match_temp_87:  #253 (line in Coconut source)
                            if TYPE_CHECKING:  #253 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_86, Null)  #253 (line in Coconut source)
                            _coconut_match_temp_91 = (_coconut_tuple_len(_coconut_match_temp_86) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_86, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_86) <= _coconut.len(_coconut.getattr(_coconut_match_temp_86, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_86, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_86, i) == _coconut.getattr(_coconut_match_temp_86, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_86, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_86, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_86) == 0  #253 (line in Coconut source)
                            if _coconut_match_temp_91:  #253 (line in Coconut source)
                                _coconut_match_check_1 = True  #253 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #253 (line in Coconut source)
                        if not _coconut_match_temp_87:  #253 (line in Coconut source)
                            _coconut_match_temp_92 = _coconut_self_match(Null, _coconut_match_temp_86)  #253 (line in Coconut source)
                            _coconut_match_check_1 = True  #253 (line in Coconut source)
                        if _coconut_match_check_1:  #253 (line in Coconut source)
                            _coconut_match_check_1 = False  #253 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #253 (line in Coconut source)
                                if _coconut_match_temp_92:  #253 (line in Coconut source)
                                    _coconut_match_check_1 = True  #253 (line in Coconut source)

                            if not _coconut_match_check_1:  #253 (line in Coconut source)
                                if not _coconut_match_temp_92:  #253 (line in Coconut source)
                                    _coconut_match_check_1 = True  #253 (line in Coconut source)




                if _coconut_match_check_1:  #253 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #253 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #253 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #253 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #253 (line in Coconut source)
                if _coconut_match_check_1 and not (origin is type(None) or tp is None):  #253 (line in Coconut source)
                    _coconut_match_check_1 = False  #253 (line in Coconut source)

            if _coconut_match_check_1:  #253 (line in Coconut source)

                    if TYPE_CHECKING:  #253 (line in Coconut source)
                        assert origin is type(None) or tp is None  #253 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(None)  #253 (line in Coconut source)

        if not _coconut_match_check_1:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #254 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #254 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #254 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #254 (line in Coconut source)
            if TYPE_CHECKING:  #254 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #254 (line in Coconut source)
                origin = _coconut_sentinel  #254 (line in Coconut source)
                tp = _coconut_sentinel  #254 (line in Coconut source)
                v = _coconut_sentinel  #254 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #254 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #254 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #254 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_93  #254 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_94  #254 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_95  #254 (line in Coconut source)
                if not _coconut_match_kwargs:  #254 (line in Coconut source)
                    _coconut_match_check_1 = True  #254 (line in Coconut source)
            if _coconut_match_check_1:  #254 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #254 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #254 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #254 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #254 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #254 (line in Coconut source)
                    v = _coconut_match_set_name_v  #254 (line in Coconut source)
            if _coconut_match_check_1 and not (origin is type(None) or tp is None):  #254 (line in Coconut source)
                _coconut_match_check_1 = False  #254 (line in Coconut source)

            if _coconut_match_check_1:  #254 (line in Coconut source)

                    if TYPE_CHECKING:  #254 (line in Coconut source)
                        assert origin is type(None) or tp is None  #254 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)("()", "Null", v)  #254 (line in Coconut source)

        if not _coconut_match_check_1:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #255 (line in Coconut source)
            if TYPE_CHECKING:  #255 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #255 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_sentinel  #255 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_sentinel  #255 (line in Coconut source)
                b = _coconut_sentinel  #255 (line in Coconut source)
            if _coconut_match_args_len == 4:  #255 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #255 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[3]  #255 (line in Coconut source)
                    _coconut_match_temp_98 = Bool  #255 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_96, _coconut_match_temp_98)):  #255 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut.getattr(_coconut_match_temp_98, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_98)  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_1 = True  #255 (line in Coconut source)
            if _coconut_match_check_1:  #255 (line in Coconut source)
                _coconut_match_check_1 = False  #255 (line in Coconut source)
                if not _coconut_match_check_1:  #255 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #255 (line in Coconut source)
                    if _coconut_match_temp_97:  #255 (line in Coconut source)
                        if TYPE_CHECKING:  #255 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_96, Bool)  #255 (line in Coconut source)
                            _coconut_match_temp_99 = _coconut_match_temp_96  #255 (line in Coconut source)
                        else:  #255 (line in Coconut source)
                            _coconut_match_temp_99 = _coconut_tuple_getitem(_coconut_match_temp_96, _coconut_all_fields)  #255 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_99) >= 1:  #255 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_99[0]  #255 (line in Coconut source)
                            _coconut_match_temp_100 = (_coconut.len(_coconut_match_temp_99) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_96, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_99) <= _coconut.len(_coconut.getattr(_coconut_match_temp_96, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_96, "_coconut_data_defaults", {}) and _coconut_match_temp_99[i] == _coconut.getattr(_coconut_match_temp_96, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_96, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_96, "__match_args__") else _coconut.len(_coconut_match_temp_99) == 1  #255 (line in Coconut source)
                            if _coconut_match_temp_100:  #255 (line in Coconut source)
                                _coconut_match_check_1 = True  #255 (line in Coconut source)
                    if _coconut_match_check_1:  #255 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #255 (line in Coconut source)
                            b = _coconut_match_set_name_b  #255 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #255 (line in Coconut source)
                    if not _coconut_match_temp_97:  #255 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_self_match(Bool, _coconut_match_temp_96)  #255 (line in Coconut source)
                        _coconut_match_check_1 = True  #255 (line in Coconut source)
                    if _coconut_match_check_1:  #255 (line in Coconut source)
                        _coconut_match_check_1 = False  #255 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #255 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_sentinel  #255 (line in Coconut source)
                            if _coconut_match_temp_101:  #255 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_96  #255 (line in Coconut source)
                                _coconut_match_check_1 = True  #255 (line in Coconut source)
                            if _coconut_match_check_1:  #255 (line in Coconut source)
                                if _coconut_match_set_name_b is not _coconut_sentinel:  #255 (line in Coconut source)
                                    b = _coconut_match_set_name_b  #255 (line in Coconut source)

                        if not _coconut_match_check_1:  #255 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_sentinel  #255 (line in Coconut source)
                            if not _coconut_match_temp_101:  #255 (line in Coconut source)
                                _coconut_match_temp_102 = _coconut.getattr(Bool, '__match_args__', ())  # type: _coconut.typing.Any  #255 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_102) is not _coconut.tuple:  #255 (line in Coconut source)
                                    raise _coconut.TypeError("Bool.__match_args__ must be a tuple")  #255 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_102) < 1:  #255 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Bool' only supports %s)" % (_coconut.len(_coconut_match_temp_102),))  #255 (line in Coconut source)
                                _coconut_match_temp_103 = _coconut.getattr(_coconut_match_temp_96, _coconut_match_temp_102[0], _coconut_sentinel)  #255 (line in Coconut source)
                                if _coconut_match_temp_103 is not _coconut_sentinel:  #255 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_103  #255 (line in Coconut source)
                                    _coconut_match_check_1 = True  #255 (line in Coconut source)
                            if _coconut_match_check_1:  #255 (line in Coconut source)
                                if _coconut_match_set_name_b is not _coconut_sentinel:  #255 (line in Coconut source)
                                    b = _coconut_match_set_name_b  #255 (line in Coconut source)





            if _coconut_match_check_1:  #255 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(b)  #255 (line in Coconut source)

        if not _coconut_match_check_1:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #256 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #256 (line in Coconut source)
            if TYPE_CHECKING:  #256 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #256 (line in Coconut source)
                v = _coconut_sentinel  #256 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #256 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #256 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_104  #256 (line in Coconut source)
                    if not _coconut_match_kwargs:  #256 (line in Coconut source)
                        _coconut_match_check_1 = True  #256 (line in Coconut source)
            if _coconut_match_check_1:  #256 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #256 (line in Coconut source)
                    v = _coconut_match_set_name_v  #256 (line in Coconut source)

            if _coconut_match_check_1:  #256 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("Bool", "Bool", v)  #256 (line in Coconut source)

        if not _coconut_match_check_1:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #257 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_sentinel  #257 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_sentinel  #257 (line in Coconut source)
                n = _coconut_sentinel  #257 (line in Coconut source)
            if _coconut_match_args_len == 4:  #257 (line in Coconut source)
                if _coconut_match_args[0] == int:  #257 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[3]  #257 (line in Coconut source)
                    _coconut_match_temp_107 = Number  #257 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_105, _coconut_match_temp_107)):  #257 (line in Coconut source)
                        _coconut_match_temp_106 = _coconut.getattr(_coconut_match_temp_107, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_107)  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_1 = True  #257 (line in Coconut source)
            if _coconut_match_check_1:  #257 (line in Coconut source)
                _coconut_match_check_1 = False  #257 (line in Coconut source)
                if not _coconut_match_check_1:  #257 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #257 (line in Coconut source)
                    if _coconut_match_temp_106:  #257 (line in Coconut source)
                        if TYPE_CHECKING:  #257 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_105, Number)  #257 (line in Coconut source)
                            _coconut_match_temp_108 = _coconut_match_temp_105  #257 (line in Coconut source)
                        else:  #257 (line in Coconut source)
                            _coconut_match_temp_108 = _coconut_tuple_getitem(_coconut_match_temp_105, _coconut_all_fields)  #257 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_108) >= 1:  #257 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_108[0]  #257 (line in Coconut source)
                            _coconut_match_temp_109 = (_coconut.len(_coconut_match_temp_108) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_108) <= _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_105, "_coconut_data_defaults", {}) and _coconut_match_temp_108[i] == _coconut.getattr(_coconut_match_temp_105, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_105, "__match_args__") else _coconut.len(_coconut_match_temp_108) == 1  #257 (line in Coconut source)
                            if _coconut_match_temp_109:  #257 (line in Coconut source)
                                _coconut_match_check_1 = True  #257 (line in Coconut source)
                    if _coconut_match_check_1:  #257 (line in Coconut source)
                        if _coconut_match_set_name_n is not _coconut_sentinel:  #257 (line in Coconut source)
                            n = _coconut_match_set_name_n  #257 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #257 (line in Coconut source)
                    if not _coconut_match_temp_106:  #257 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_self_match(Number, _coconut_match_temp_105)  #257 (line in Coconut source)
                        _coconut_match_check_1 = True  #257 (line in Coconut source)
                    if _coconut_match_check_1:  #257 (line in Coconut source)
                        _coconut_match_check_1 = False  #257 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #257 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_sentinel  #257 (line in Coconut source)
                            if _coconut_match_temp_110:  #257 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_105  #257 (line in Coconut source)
                                _coconut_match_check_1 = True  #257 (line in Coconut source)
                            if _coconut_match_check_1:  #257 (line in Coconut source)
                                if _coconut_match_set_name_n is not _coconut_sentinel:  #257 (line in Coconut source)
                                    n = _coconut_match_set_name_n  #257 (line in Coconut source)

                        if not _coconut_match_check_1:  #257 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_sentinel  #257 (line in Coconut source)
                            if not _coconut_match_temp_110:  #257 (line in Coconut source)
                                _coconut_match_temp_111 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #257 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_111) is not _coconut.tuple:  #257 (line in Coconut source)
                                    raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #257 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_111) < 1:  #257 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_111),))  #257 (line in Coconut source)
                                _coconut_match_temp_112 = _coconut.getattr(_coconut_match_temp_105, _coconut_match_temp_111[0], _coconut_sentinel)  #257 (line in Coconut source)
                                if _coconut_match_temp_112 is not _coconut_sentinel:  #257 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_112  #257 (line in Coconut source)
                                    _coconut_match_check_1 = True  #257 (line in Coconut source)
                            if _coconut_match_check_1:  #257 (line in Coconut source)
                                if _coconut_match_set_name_n is not _coconut_sentinel:  #257 (line in Coconut source)
                                    n = _coconut_match_set_name_n  #257 (line in Coconut source)




            if _coconut_match_check_1 and not ((isinstance)(n, int) or n == int(n)):  #257 (line in Coconut source)
                _coconut_match_check_1 = False  #257 (line in Coconut source)

            if _coconut_match_check_1:  #257 (line in Coconut source)

                    if TYPE_CHECKING:  #257 (line in Coconut source)
                        assert (isinstance)(n, int) or n == int(n)  #257 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(int(n))  #257 (line in Coconut source)

        if not _coconut_match_check_1:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #258 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_sentinel  #258 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_sentinel  #258 (line in Coconut source)
                m = _coconut_sentinel  #258 (line in Coconut source)
            if _coconut_match_args_len == 4:  #258 (line in Coconut source)
                if _coconut_match_args[0] == int:  #258 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[3]  #258 (line in Coconut source)
                    _coconut_match_temp_115 = Number  #258 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_113, _coconut_match_temp_115)):  #258 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut.getattr(_coconut_match_temp_115, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_115, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_115)  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_1 = True  #258 (line in Coconut source)
            if _coconut_match_check_1:  #258 (line in Coconut source)
                _coconut_match_check_1 = False  #258 (line in Coconut source)
                if not _coconut_match_check_1:  #258 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #258 (line in Coconut source)
                    if _coconut_match_temp_114:  #258 (line in Coconut source)
                        if TYPE_CHECKING:  #258 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_113, Number)  #258 (line in Coconut source)
                            _coconut_match_temp_116 = _coconut_match_temp_113  #258 (line in Coconut source)
                        else:  #258 (line in Coconut source)
                            _coconut_match_temp_116 = _coconut_tuple_getitem(_coconut_match_temp_113, _coconut_all_fields)  #258 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_116) >= 1:  #258 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_116[0]  #258 (line in Coconut source)
                            _coconut_match_temp_117 = (_coconut.len(_coconut_match_temp_116) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_113, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_116) <= _coconut.len(_coconut.getattr(_coconut_match_temp_113, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_113, "_coconut_data_defaults", {}) and _coconut_match_temp_116[i] == _coconut.getattr(_coconut_match_temp_113, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_113, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_113, "__match_args__") else _coconut.len(_coconut_match_temp_116) == 1  #258 (line in Coconut source)
                            if _coconut_match_temp_117:  #258 (line in Coconut source)
                                _coconut_match_check_1 = True  #258 (line in Coconut source)
                    if _coconut_match_check_1:  #258 (line in Coconut source)
                        if _coconut_match_set_name_m is not _coconut_sentinel:  #258 (line in Coconut source)
                            m = _coconut_match_set_name_m  #258 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #258 (line in Coconut source)
                    if not _coconut_match_temp_114:  #258 (line in Coconut source)
                        _coconut_match_temp_118 = _coconut_self_match(Number, _coconut_match_temp_113)  #258 (line in Coconut source)
                        _coconut_match_check_1 = True  #258 (line in Coconut source)
                    if _coconut_match_check_1:  #258 (line in Coconut source)
                        _coconut_match_check_1 = False  #258 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #258 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_sentinel  #258 (line in Coconut source)
                            if _coconut_match_temp_118:  #258 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_113  #258 (line in Coconut source)
                                _coconut_match_check_1 = True  #258 (line in Coconut source)
                            if _coconut_match_check_1:  #258 (line in Coconut source)
                                if _coconut_match_set_name_m is not _coconut_sentinel:  #258 (line in Coconut source)
                                    m = _coconut_match_set_name_m  #258 (line in Coconut source)

                        if not _coconut_match_check_1:  #258 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_sentinel  #258 (line in Coconut source)
                            if not _coconut_match_temp_118:  #258 (line in Coconut source)
                                _coconut_match_temp_119 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #258 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_119) is not _coconut.tuple:  #258 (line in Coconut source)
                                    raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #258 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_119) < 1:  #258 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_119),))  #258 (line in Coconut source)
                                _coconut_match_temp_120 = _coconut.getattr(_coconut_match_temp_113, _coconut_match_temp_119[0], _coconut_sentinel)  #258 (line in Coconut source)
                                if _coconut_match_temp_120 is not _coconut_sentinel:  #258 (line in Coconut source)
                                    _coconut_match_set_name_m = _coconut_match_temp_120  #258 (line in Coconut source)
                                    _coconut_match_check_1 = True  #258 (line in Coconut source)
                            if _coconut_match_check_1:  #258 (line in Coconut source)
                                if _coconut_match_set_name_m is not _coconut_sentinel:  #258 (line in Coconut source)
                                    m = _coconut_match_set_name_m  #258 (line in Coconut source)





            if _coconut_match_check_1:  #258 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("parsing Int failed, unexpected floating number {_coconut_format_0}".format(_coconut_format_0=(m)))  #258 (line in Coconut source)

        if not _coconut_match_check_1:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #259 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #259 (line in Coconut source)
                v = _coconut_sentinel  #259 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #259 (line in Coconut source)
                if _coconut_match_args[0] == int:  #259 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #259 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_121  #259 (line in Coconut source)
                    if not _coconut_match_kwargs:  #259 (line in Coconut source)
                        _coconut_match_check_1 = True  #259 (line in Coconut source)
            if _coconut_match_check_1:  #259 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #259 (line in Coconut source)
                    v = _coconut_match_set_name_v  #259 (line in Coconut source)

            if _coconut_match_check_1:  #259 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("Int", "Number", v)  #259 (line in Coconut source)

        if not _coconut_match_check_1:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #260 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_sentinel  #260 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_sentinel  #260 (line in Coconut source)
                f = _coconut_sentinel  #260 (line in Coconut source)
            if _coconut_match_args_len == 4:  #260 (line in Coconut source)
                if _coconut_match_args[0] == float:  #260 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_args[3]  #260 (line in Coconut source)
                    _coconut_match_temp_124 = Number  #260 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_122, _coconut_match_temp_124)):  #260 (line in Coconut source)
                        _coconut_match_temp_123 = _coconut.getattr(_coconut_match_temp_124, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_124, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_124)  #260 (line in Coconut source)
                        if not _coconut_match_kwargs:  #260 (line in Coconut source)
                            _coconut_match_check_1 = True  #260 (line in Coconut source)
            if _coconut_match_check_1:  #260 (line in Coconut source)
                _coconut_match_check_1 = False  #260 (line in Coconut source)
                if not _coconut_match_check_1:  #260 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #260 (line in Coconut source)
                    if _coconut_match_temp_123:  #260 (line in Coconut source)
                        if TYPE_CHECKING:  #260 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_122, Number)  #260 (line in Coconut source)
                            _coconut_match_temp_125 = _coconut_match_temp_122  #260 (line in Coconut source)
                        else:  #260 (line in Coconut source)
                            _coconut_match_temp_125 = _coconut_tuple_getitem(_coconut_match_temp_122, _coconut_all_fields)  #260 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_125) >= 1:  #260 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_125[0]  #260 (line in Coconut source)
                            _coconut_match_temp_126 = (_coconut.len(_coconut_match_temp_125) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_122, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_125) <= _coconut.len(_coconut.getattr(_coconut_match_temp_122, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_122, "_coconut_data_defaults", {}) and _coconut_match_temp_125[i] == _coconut.getattr(_coconut_match_temp_122, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_122, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_122, "__match_args__") else _coconut.len(_coconut_match_temp_125) == 1  #260 (line in Coconut source)
                            if _coconut_match_temp_126:  #260 (line in Coconut source)
                                _coconut_match_check_1 = True  #260 (line in Coconut source)
                    if _coconut_match_check_1:  #260 (line in Coconut source)
                        if _coconut_match_set_name_f is not _coconut_sentinel:  #260 (line in Coconut source)
                            f = _coconut_match_set_name_f  #260 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #260 (line in Coconut source)
                    if not _coconut_match_temp_123:  #260 (line in Coconut source)
                        _coconut_match_temp_127 = _coconut_self_match(Number, _coconut_match_temp_122)  #260 (line in Coconut source)
                        _coconut_match_check_1 = True  #260 (line in Coconut source)
                    if _coconut_match_check_1:  #260 (line in Coconut source)
                        _coconut_match_check_1 = False  #260 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #260 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_sentinel  #260 (line in Coconut source)
                            if _coconut_match_temp_127:  #260 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_122  #260 (line in Coconut source)
                                _coconut_match_check_1 = True  #260 (line in Coconut source)
                            if _coconut_match_check_1:  #260 (line in Coconut source)
                                if _coconut_match_set_name_f is not _coconut_sentinel:  #260 (line in Coconut source)
                                    f = _coconut_match_set_name_f  #260 (line in Coconut source)

                        if not _coconut_match_check_1:  #260 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_sentinel  #260 (line in Coconut source)
                            if not _coconut_match_temp_127:  #260 (line in Coconut source)
                                _coconut_match_temp_128 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #260 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_128) is not _coconut.tuple:  #260 (line in Coconut source)
                                    raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #260 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_128) < 1:  #260 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_128),))  #260 (line in Coconut source)
                                _coconut_match_temp_129 = _coconut.getattr(_coconut_match_temp_122, _coconut_match_temp_128[0], _coconut_sentinel)  #260 (line in Coconut source)
                                if _coconut_match_temp_129 is not _coconut_sentinel:  #260 (line in Coconut source)
                                    _coconut_match_set_name_f = _coconut_match_temp_129  #260 (line in Coconut source)
                                    _coconut_match_check_1 = True  #260 (line in Coconut source)
                            if _coconut_match_check_1:  #260 (line in Coconut source)
                                if _coconut_match_set_name_f is not _coconut_sentinel:  #260 (line in Coconut source)
                                    f = _coconut_match_set_name_f  #260 (line in Coconut source)





            if _coconut_match_check_1:  #260 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(float(f))  #260 (line in Coconut source)

        if not _coconut_match_check_1:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #261 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
                v = _coconut_sentinel  #261 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                if _coconut_match_args[0] == float:  #261 (line in Coconut source)
                    _coconut_match_temp_130 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #261 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_130  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_1 = True  #261 (line in Coconut source)
            if _coconut_match_check_1:  #261 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #261 (line in Coconut source)
                    v = _coconut_match_set_name_v  #261 (line in Coconut source)

            if _coconut_match_check_1:  #261 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #261 (line in Coconut source)

        if not _coconut_match_check_1:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #262 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_sentinel  #262 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_sentinel  #262 (line in Coconut source)
                text = _coconut_sentinel  #262 (line in Coconut source)
            if _coconut_match_args_len == 4:  #262 (line in Coconut source)
                if _coconut_match_args[0] == str:  #262 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_args[3]  #262 (line in Coconut source)
                    _coconut_match_temp_133 = String  #262 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_131, _coconut_match_temp_133)):  #262 (line in Coconut source)
                        _coconut_match_temp_132 = _coconut.getattr(_coconut_match_temp_133, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_133, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_133)  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_1 = True  #262 (line in Coconut source)
            if _coconut_match_check_1:  #262 (line in Coconut source)
                _coconut_match_check_1 = False  #262 (line in Coconut source)
                if not _coconut_match_check_1:  #262 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #262 (line in Coconut source)
                    if _coconut_match_temp_132:  #262 (line in Coconut source)
                        if TYPE_CHECKING:  #262 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_131, String)  #262 (line in Coconut source)
                            _coconut_match_temp_134 = _coconut_match_temp_131  #262 (line in Coconut source)
                        else:  #262 (line in Coconut source)
                            _coconut_match_temp_134 = _coconut_tuple_getitem(_coconut_match_temp_131, _coconut_all_fields)  #262 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_134) >= 1:  #262 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_134[0]  #262 (line in Coconut source)
                            _coconut_match_temp_135 = (_coconut.len(_coconut_match_temp_134) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_131, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_134) <= _coconut.len(_coconut.getattr(_coconut_match_temp_131, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_131, "_coconut_data_defaults", {}) and _coconut_match_temp_134[i] == _coconut.getattr(_coconut_match_temp_131, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_131, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_131, "__match_args__") else _coconut.len(_coconut_match_temp_134) == 1  #262 (line in Coconut source)
                            if _coconut_match_temp_135:  #262 (line in Coconut source)
                                _coconut_match_check_1 = True  #262 (line in Coconut source)
                    if _coconut_match_check_1:  #262 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #262 (line in Coconut source)
                            text = _coconut_match_set_name_text  #262 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #262 (line in Coconut source)
                    if not _coconut_match_temp_132:  #262 (line in Coconut source)
                        _coconut_match_temp_136 = _coconut_self_match(String, _coconut_match_temp_131)  #262 (line in Coconut source)
                        _coconut_match_check_1 = True  #262 (line in Coconut source)
                    if _coconut_match_check_1:  #262 (line in Coconut source)
                        _coconut_match_check_1 = False  #262 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #262 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_sentinel  #262 (line in Coconut source)
                            if _coconut_match_temp_136:  #262 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_131  #262 (line in Coconut source)
                                _coconut_match_check_1 = True  #262 (line in Coconut source)
                            if _coconut_match_check_1:  #262 (line in Coconut source)
                                if _coconut_match_set_name_text is not _coconut_sentinel:  #262 (line in Coconut source)
                                    text = _coconut_match_set_name_text  #262 (line in Coconut source)

                        if not _coconut_match_check_1:  #262 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_sentinel  #262 (line in Coconut source)
                            if not _coconut_match_temp_136:  #262 (line in Coconut source)
                                _coconut_match_temp_137 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #262 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_137) is not _coconut.tuple:  #262 (line in Coconut source)
                                    raise _coconut.TypeError("String.__match_args__ must be a tuple")  #262 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_137) < 1:  #262 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_137),))  #262 (line in Coconut source)
                                _coconut_match_temp_138 = _coconut.getattr(_coconut_match_temp_131, _coconut_match_temp_137[0], _coconut_sentinel)  #262 (line in Coconut source)
                                if _coconut_match_temp_138 is not _coconut_sentinel:  #262 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_138  #262 (line in Coconut source)
                                    _coconut_match_check_1 = True  #262 (line in Coconut source)
                            if _coconut_match_check_1:  #262 (line in Coconut source)
                                if _coconut_match_set_name_text is not _coconut_sentinel:  #262 (line in Coconut source)
                                    text = _coconut_match_set_name_text  #262 (line in Coconut source)





            if _coconut_match_check_1:  #262 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(text)  #262 (line in Coconut source)

        if not _coconut_match_check_1:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #263 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                v = _coconut_sentinel  #263 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                if _coconut_match_args[0] == str:  #263 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #263 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_139  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_1 = True  #263 (line in Coconut source)
            if _coconut_match_check_1:  #263 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #263 (line in Coconut source)
                    v = _coconut_match_set_name_v  #263 (line in Coconut source)

            if _coconut_match_check_1:  #263 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #263 (line in Coconut source)

        if not _coconut_match_check_1:  #264 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #264 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #264 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #264 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #264 (line in Coconut source)
                args = _coconut_sentinel  #264 (line in Coconut source)
                tp = _coconut_sentinel  #264 (line in Coconut source)
                v = _coconut_sentinel  #264 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #264 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #264 (line in Coconut source)
                    _coconut_match_temp_140 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #264 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #264 (line in Coconut source)
                    _coconut_match_temp_142 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #264 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_140  #264 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_141  #264 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_142  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_1 = True  #264 (line in Coconut source)
            if _coconut_match_check_1:  #264 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #264 (line in Coconut source)
                    args = _coconut_match_set_name_args  #264 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #264 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #264 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #264 (line in Coconut source)
                    v = _coconut_match_set_name_v  #264 (line in Coconut source)

            if _coconut_match_check_1:  #264 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_union)(tp, args, v)  #264 (line in Coconut source)

        if not _coconut_match_check_1:  #265 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[3], Null)):  #265 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #265 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #265 (line in Coconut source)
                if TYPE_CHECKING:  #265 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_sentinel  #265 (line in Coconut source)
                    _coconut_match_temp_144 = _coconut_sentinel  #265 (line in Coconut source)
                    origin = _coconut_sentinel  #265 (line in Coconut source)
                if (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                    _coconut_match_temp_145 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #265 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_args[3]  #265 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_145  #265 (line in Coconut source)
                    _coconut_match_temp_146 = Null  #265 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_143, _coconut_match_temp_146)):  #265 (line in Coconut source)
                        _coconut_match_temp_144 = _coconut.getattr(_coconut_match_temp_146, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_146, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_146)  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_1 = True  #265 (line in Coconut source)
                if _coconut_match_check_1:  #265 (line in Coconut source)
                    _coconut_match_check_1 = False  #265 (line in Coconut source)
                    if not _coconut_match_check_1:  #265 (line in Coconut source)
                        if _coconut_match_temp_144:  #265 (line in Coconut source)
                            if TYPE_CHECKING:  #265 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_143, Null)  #265 (line in Coconut source)
                            _coconut_match_temp_147 = (_coconut_tuple_len(_coconut_match_temp_143) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_143, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_143) <= _coconut.len(_coconut.getattr(_coconut_match_temp_143, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_143, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_143, i) == _coconut.getattr(_coconut_match_temp_143, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_143, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_143, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_143) == 0  #265 (line in Coconut source)
                            if _coconut_match_temp_147:  #265 (line in Coconut source)
                                _coconut_match_check_1 = True  #265 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #265 (line in Coconut source)
                        if not _coconut_match_temp_144:  #265 (line in Coconut source)
                            _coconut_match_temp_148 = _coconut_self_match(Null, _coconut_match_temp_143)  #265 (line in Coconut source)
                            _coconut_match_check_1 = True  #265 (line in Coconut source)
                        if _coconut_match_check_1:  #265 (line in Coconut source)
                            _coconut_match_check_1 = False  #265 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #265 (line in Coconut source)
                                if _coconut_match_temp_148:  #265 (line in Coconut source)
                                    _coconut_match_check_1 = True  #265 (line in Coconut source)

                            if not _coconut_match_check_1:  #265 (line in Coconut source)
                                if not _coconut_match_temp_148:  #265 (line in Coconut source)
                                    _coconut_match_check_1 = True  #265 (line in Coconut source)




                if _coconut_match_check_1:  #265 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #265 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #265 (line in Coconut source)
                if _coconut_match_check_1 and not (origin is Maybe or origin is Just):  #265 (line in Coconut source)
                    _coconut_match_check_1 = False  #265 (line in Coconut source)

            if _coconut_match_check_1:  #265 (line in Coconut source)

                    if TYPE_CHECKING:  #265 (line in Coconut source)
                        assert origin is Maybe or origin is Just  #265 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(nothing)  #265 (line in Coconut source)

        if not _coconut_match_check_1:  #266 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #266 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #266 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #266 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #266 (line in Coconut source)
                origin = _coconut_sentinel  #266 (line in Coconut source)
                args = _coconut_sentinel  #266 (line in Coconut source)
                v = _coconut_sentinel  #266 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #266 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #266 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #266 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_149  #266 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_150  #266 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_151  #266 (line in Coconut source)
                if not _coconut_match_kwargs:  #266 (line in Coconut source)
                    _coconut_match_check_1 = True  #266 (line in Coconut source)
            if _coconut_match_check_1:  #266 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #266 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #266 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #266 (line in Coconut source)
                    args = _coconut_match_set_name_args  #266 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #266 (line in Coconut source)
                    v = _coconut_match_set_name_v  #266 (line in Coconut source)
            if _coconut_match_check_1 and not (origin is Maybe or origin is Just):  #266 (line in Coconut source)
                _coconut_match_check_1 = False  #266 (line in Coconut source)

            if _coconut_match_check_1:  #266 (line in Coconut source)

                    if TYPE_CHECKING:  #266 (line in Coconut source)
                        assert origin is Maybe or origin is Just  #266 (line in Coconut source)
                    return (fmap)(Just, _parse(args[0] if args else T.Any, v))  #266 (line in Coconut source)

        if not _coconut_match_check_1:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #269 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #269 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_sentinel  #269 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_sentinel  #269 (line in Coconut source)
                args = _coconut_sentinel  #269 (line in Coconut source)
                items = _coconut_sentinel  #269 (line in Coconut source)
            if (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #269 (line in Coconut source)
                    _coconut_match_temp_154 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #269 (line in Coconut source)
                    _coconut_match_temp_152 = _coconut_match_args[3]  #269 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_154  #269 (line in Coconut source)
                    _coconut_match_temp_155 = Object  #269 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_152, _coconut_match_temp_155)):  #269 (line in Coconut source)
                        _coconut_match_temp_153 = _coconut.getattr(_coconut_match_temp_155, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_155, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_155)  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_1 = True  #269 (line in Coconut source)
            if _coconut_match_check_1:  #269 (line in Coconut source)
                _coconut_match_check_1 = False  #269 (line in Coconut source)
                if not _coconut_match_check_1:  #269 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #269 (line in Coconut source)
                    if _coconut_match_temp_153:  #269 (line in Coconut source)
                        if TYPE_CHECKING:  #269 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_152, Object)  #269 (line in Coconut source)
                            _coconut_match_temp_156 = _coconut_match_temp_152  #269 (line in Coconut source)
                        else:  #269 (line in Coconut source)
                            _coconut_match_temp_156 = _coconut_tuple_getitem(_coconut_match_temp_152, _coconut_all_fields)  #269 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_156) >= 1:  #269 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_156[0]  #269 (line in Coconut source)
                            _coconut_match_temp_157 = (_coconut.len(_coconut_match_temp_156) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_152, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_156) <= _coconut.len(_coconut.getattr(_coconut_match_temp_152, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_152, "_coconut_data_defaults", {}) and _coconut_match_temp_156[i] == _coconut.getattr(_coconut_match_temp_152, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_152, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_152, "__match_args__") else _coconut.len(_coconut_match_temp_156) == 1  #269 (line in Coconut source)
                            if _coconut_match_temp_157:  #269 (line in Coconut source)
                                _coconut_match_check_1 = True  #269 (line in Coconut source)
                    if _coconut_match_check_1:  #269 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #269 (line in Coconut source)
                            items = _coconut_match_set_name_items  #269 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #269 (line in Coconut source)
                    if not _coconut_match_temp_153:  #269 (line in Coconut source)
                        _coconut_match_temp_158 = _coconut_self_match(Object, _coconut_match_temp_152)  #269 (line in Coconut source)
                        _coconut_match_check_1 = True  #269 (line in Coconut source)
                    if _coconut_match_check_1:  #269 (line in Coconut source)
                        _coconut_match_check_1 = False  #269 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #269 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_sentinel  #269 (line in Coconut source)
                            if _coconut_match_temp_158:  #269 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_152  #269 (line in Coconut source)
                                _coconut_match_check_1 = True  #269 (line in Coconut source)
                            if _coconut_match_check_1:  #269 (line in Coconut source)
                                if _coconut_match_set_name_items is not _coconut_sentinel:  #269 (line in Coconut source)
                                    items = _coconut_match_set_name_items  #269 (line in Coconut source)

                        if not _coconut_match_check_1:  #269 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_sentinel  #269 (line in Coconut source)
                            if not _coconut_match_temp_158:  #269 (line in Coconut source)
                                _coconut_match_temp_159 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #269 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_159) is not _coconut.tuple:  #269 (line in Coconut source)
                                    raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #269 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_159) < 1:  #269 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_159),))  #269 (line in Coconut source)
                                _coconut_match_temp_160 = _coconut.getattr(_coconut_match_temp_152, _coconut_match_temp_159[0], _coconut_sentinel)  #269 (line in Coconut source)
                                if _coconut_match_temp_160 is not _coconut_sentinel:  #269 (line in Coconut source)
                                    _coconut_match_set_name_items = _coconut_match_temp_160  #269 (line in Coconut source)
                                    _coconut_match_check_1 = True  #269 (line in Coconut source)
                            if _coconut_match_check_1:  #269 (line in Coconut source)
                                if _coconut_match_set_name_items is not _coconut_sentinel:  #269 (line in Coconut source)
                                    items = _coconut_match_set_name_items  #269 (line in Coconut source)




            if _coconut_match_check_1:  #269 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #269 (line in Coconut source)
                    args = _coconut_match_set_name_args  #269 (line in Coconut source)
            if _coconut_match_check_1 and not (len(items) == 1 and ("Left" in items or "Right" in items)):  #269 (line in Coconut source)
                _coconut_match_check_1 = False  #269 (line in Coconut source)

            if _coconut_match_check_1:  #269 (line in Coconut source)

                    if TYPE_CHECKING:  #269 (line in Coconut source)
                        assert len(items) == 1 and ("Left" in items or "Right" in items)  #269 (line in Coconut source)
                    return _coconut_tail_call_of(_parse_either)(args, items)  #269 (line in Coconut source)

        if not _coconut_match_check_1:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
            if _coconut_match_args_len == 4:  #272 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #272 (line in Coconut source)
                    if not _coconut_match_kwargs:  #272 (line in Coconut source)
                        _coconut_match_check_1 = True  #272 (line in Coconut source)

            if _coconut_match_check_1:  #272 (line in Coconut source)

                    return _coconut_tail_call_of(Left)('parsing Either failed, expected an object with a single property "Left" or "Right"')  #272 (line in Coconut source)

        if not _coconut_match_check_1:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #275 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #275 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #275 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #275 (line in Coconut source)
                _coconut_match_temp_161 = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_temp_162 = _coconut_sentinel  #275 (line in Coconut source)
                origin = _coconut_sentinel  #275 (line in Coconut source)
                args = _coconut_sentinel  #275 (line in Coconut source)
                tp = _coconut_sentinel  #275 (line in Coconut source)
                elems = _coconut_sentinel  #275 (line in Coconut source)
            if (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #275 (line in Coconut source)
                _coconut_match_temp_163 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #275 (line in Coconut source)
                _coconut_match_temp_164 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #275 (line in Coconut source)
                _coconut_match_temp_165 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #275 (line in Coconut source)
                _coconut_match_temp_161 = _coconut_match_args[3]  #275 (line in Coconut source)
                if (_is_array_type)(_coconut_match_temp_163):  #275 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_163  #275 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_164  #275 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_165  #275 (line in Coconut source)
                    _coconut_match_temp_166 = Array  #275 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_161, _coconut_match_temp_166)):  #275 (line in Coconut source)
                        _coconut_match_temp_162 = _coconut.getattr(_coconut_match_temp_166, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_166, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_166)  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_match_check_1:  #275 (line in Coconut source)
                _coconut_match_check_1 = False  #275 (line in Coconut source)
                if not _coconut_match_check_1:  #275 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_sentinel  #275 (line in Coconut source)
                    if _coconut_match_temp_162:  #275 (line in Coconut source)
                        if TYPE_CHECKING:  #275 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_161, Array)  #275 (line in Coconut source)
                            _coconut_match_temp_167 = _coconut_match_temp_161  #275 (line in Coconut source)
                        else:  #275 (line in Coconut source)
                            _coconut_match_temp_167 = _coconut_tuple_getitem(_coconut_match_temp_161, _coconut_all_fields)  #275 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_167) >= 1:  #275 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_167[0]  #275 (line in Coconut source)
                            _coconut_match_temp_168 = (_coconut.len(_coconut_match_temp_167) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_161, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_167) <= _coconut.len(_coconut.getattr(_coconut_match_temp_161, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_161, "_coconut_data_defaults", {}) and _coconut_match_temp_167[i] == _coconut.getattr(_coconut_match_temp_161, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_161, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_161, "__match_args__") else _coconut.len(_coconut_match_temp_167) == 1  #275 (line in Coconut source)
                            if _coconut_match_temp_168:  #275 (line in Coconut source)
                                _coconut_match_check_1 = True  #275 (line in Coconut source)
                    if _coconut_match_check_1:  #275 (line in Coconut source)
                        if _coconut_match_set_name_elems is not _coconut_sentinel:  #275 (line in Coconut source)
                            elems = _coconut_match_set_name_elems  #275 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #275 (line in Coconut source)
                    if not _coconut_match_temp_162:  #275 (line in Coconut source)
                        _coconut_match_temp_169 = _coconut_self_match(Array, _coconut_match_temp_161)  #275 (line in Coconut source)
                        _coconut_match_check_1 = True  #275 (line in Coconut source)
                    if _coconut_match_check_1:  #275 (line in Coconut source)
                        _coconut_match_check_1 = False  #275 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #275 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_sentinel  #275 (line in Coconut source)
                            if _coconut_match_temp_169:  #275 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_161  #275 (line in Coconut source)
                                _coconut_match_check_1 = True  #275 (line in Coconut source)
                            if _coconut_match_check_1:  #275 (line in Coconut source)
                                if _coconut_match_set_name_elems is not _coconut_sentinel:  #275 (line in Coconut source)
                                    elems = _coconut_match_set_name_elems  #275 (line in Coconut source)

                        if not _coconut_match_check_1:  #275 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_sentinel  #275 (line in Coconut source)
                            if not _coconut_match_temp_169:  #275 (line in Coconut source)
                                _coconut_match_temp_170 = _coconut.getattr(Array, '__match_args__', ())  # type: _coconut.typing.Any  #275 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_170) is not _coconut.tuple:  #275 (line in Coconut source)
                                    raise _coconut.TypeError("Array.__match_args__ must be a tuple")  #275 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_170) < 1:  #275 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Array' only supports %s)" % (_coconut.len(_coconut_match_temp_170),))  #275 (line in Coconut source)
                                _coconut_match_temp_171 = _coconut.getattr(_coconut_match_temp_161, _coconut_match_temp_170[0], _coconut_sentinel)  #275 (line in Coconut source)
                                if _coconut_match_temp_171 is not _coconut_sentinel:  #275 (line in Coconut source)
                                    _coconut_match_set_name_elems = _coconut_match_temp_171  #275 (line in Coconut source)
                                    _coconut_match_check_1 = True  #275 (line in Coconut source)
                            if _coconut_match_check_1:  #275 (line in Coconut source)
                                if _coconut_match_set_name_elems is not _coconut_sentinel:  #275 (line in Coconut source)
                                    elems = _coconut_match_set_name_elems  #275 (line in Coconut source)




            if _coconut_match_check_1:  #275 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #275 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #275 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #275 (line in Coconut source)
                    args = _coconut_match_set_name_args  #275 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #275 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #275 (line in Coconut source)

            if _coconut_match_check_1:  #275 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #275 (line in Coconut source)

        if not _coconut_match_check_1:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #276 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #276 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #276 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
                origin = _coconut_sentinel  #276 (line in Coconut source)
                tp = _coconut_sentinel  #276 (line in Coconut source)
                v = _coconut_sentinel  #276 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_172 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #276 (line in Coconut source)
                _coconut_match_temp_173 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #276 (line in Coconut source)
                _coconut_match_temp_174 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #276 (line in Coconut source)
                if (_is_array_type)(_coconut_match_temp_172):  #276 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_172  #276 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_173  #276 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_174  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_1 = True  #276 (line in Coconut source)
            if _coconut_match_check_1:  #276 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #276 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #276 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #276 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #276 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #276 (line in Coconut source)
                    v = _coconut_match_set_name_v  #276 (line in Coconut source)

            if _coconut_match_check_1:  #276 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #276 (line in Coconut source)

        if not _coconut_match_check_1:  #277 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs_store) and ("args" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[3], Object)):  #277 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #277 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #277 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #277 (line in Coconut source)
                if TYPE_CHECKING:  #277 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut_sentinel  #277 (line in Coconut source)
                    _coconut_match_temp_176 = _coconut_sentinel  #277 (line in Coconut source)
                    origin = _coconut_sentinel  #277 (line in Coconut source)
                    args = _coconut_sentinel  #277 (line in Coconut source)
                    items = _coconut_sentinel  #277 (line in Coconut source)
                if (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #277 (line in Coconut source)
                    _coconut_match_temp_177 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #277 (line in Coconut source)
                    _coconut_match_temp_178 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #277 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut_match_args[3]  #277 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_177  #277 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_178  #277 (line in Coconut source)
                    _coconut_match_temp_179 = Object  #277 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_175, _coconut_match_temp_179)):  #277 (line in Coconut source)
                        _coconut_match_temp_176 = _coconut.getattr(_coconut_match_temp_179, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_179, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_179)  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_1 = True  #277 (line in Coconut source)
                if _coconut_match_check_1:  #277 (line in Coconut source)
                    _coconut_match_check_1 = False  #277 (line in Coconut source)
                    if not _coconut_match_check_1:  #277 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #277 (line in Coconut source)
                        if _coconut_match_temp_176:  #277 (line in Coconut source)
                            if TYPE_CHECKING:  #277 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_175, Object)  #277 (line in Coconut source)
                                _coconut_match_temp_180 = _coconut_match_temp_175  #277 (line in Coconut source)
                            else:  #277 (line in Coconut source)
                                _coconut_match_temp_180 = _coconut_tuple_getitem(_coconut_match_temp_175, _coconut_all_fields)  #277 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_180) >= 1:  #277 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_180[0]  #277 (line in Coconut source)
                                _coconut_match_temp_181 = (_coconut.len(_coconut_match_temp_180) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_175, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_180) <= _coconut.len(_coconut.getattr(_coconut_match_temp_175, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_175, "_coconut_data_defaults", {}) and _coconut_match_temp_180[i] == _coconut.getattr(_coconut_match_temp_175, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_175, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_175, "__match_args__") else _coconut.len(_coconut_match_temp_180) == 1  #277 (line in Coconut source)
                                if _coconut_match_temp_181:  #277 (line in Coconut source)
                                    _coconut_match_check_1 = True  #277 (line in Coconut source)
                        if _coconut_match_check_1:  #277 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #277 (line in Coconut source)
                                items = _coconut_match_set_name_items  #277 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #277 (line in Coconut source)
                        if not _coconut_match_temp_176:  #277 (line in Coconut source)
                            _coconut_match_temp_182 = _coconut_self_match(Object, _coconut_match_temp_175)  #277 (line in Coconut source)
                            _coconut_match_check_1 = True  #277 (line in Coconut source)
                        if _coconut_match_check_1:  #277 (line in Coconut source)
                            _coconut_match_check_1 = False  #277 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #277 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_sentinel  #277 (line in Coconut source)
                                if _coconut_match_temp_182:  #277 (line in Coconut source)
                                    _coconut_match_set_name_items = _coconut_match_temp_175  #277 (line in Coconut source)
                                    _coconut_match_check_1 = True  #277 (line in Coconut source)
                                if _coconut_match_check_1:  #277 (line in Coconut source)
                                    if _coconut_match_set_name_items is not _coconut_sentinel:  #277 (line in Coconut source)
                                        items = _coconut_match_set_name_items  #277 (line in Coconut source)

                            if not _coconut_match_check_1:  #277 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_sentinel  #277 (line in Coconut source)
                                if not _coconut_match_temp_182:  #277 (line in Coconut source)
                                    _coconut_match_temp_183 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #277 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_183) is not _coconut.tuple:  #277 (line in Coconut source)
                                        raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #277 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_183) < 1:  #277 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_183),))  #277 (line in Coconut source)
                                    _coconut_match_temp_184 = _coconut.getattr(_coconut_match_temp_175, _coconut_match_temp_183[0], _coconut_sentinel)  #277 (line in Coconut source)
                                    if _coconut_match_temp_184 is not _coconut_sentinel:  #277 (line in Coconut source)
                                        _coconut_match_set_name_items = _coconut_match_temp_184  #277 (line in Coconut source)
                                        _coconut_match_check_1 = True  #277 (line in Coconut source)
                                if _coconut_match_check_1:  #277 (line in Coconut source)
                                    if _coconut_match_set_name_items is not _coconut_sentinel:  #277 (line in Coconut source)
                                        items = _coconut_match_set_name_items  #277 (line in Coconut source)




                if _coconut_match_check_1:  #277 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #277 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #277 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #277 (line in Coconut source)
                        args = _coconut_match_set_name_args  #277 (line in Coconut source)
                if _coconut_match_check_1 and not (origin in _MAPPINGS):  #277 (line in Coconut source)
                    _coconut_match_check_1 = False  #277 (line in Coconut source)

            if _coconut_match_check_1:  #277 (line in Coconut source)

                    if TYPE_CHECKING:  #277 (line in Coconut source)
                        assert origin in _MAPPINGS  #277 (line in Coconut source)
                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #277 (line in Coconut source)

        if not _coconut_match_check_1:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #278 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #278 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #278 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
                origin = _coconut_sentinel  #278 (line in Coconut source)
                tp = _coconut_sentinel  #278 (line in Coconut source)
                v = _coconut_sentinel  #278 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_185 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #278 (line in Coconut source)
                _coconut_match_temp_186 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #278 (line in Coconut source)
                _coconut_match_temp_187 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #278 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_185  #278 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_186  #278 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_187  #278 (line in Coconut source)
                if not _coconut_match_kwargs:  #278 (line in Coconut source)
                    _coconut_match_check_1 = True  #278 (line in Coconut source)
            if _coconut_match_check_1:  #278 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #278 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #278 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #278 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #278 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #278 (line in Coconut source)
                    v = _coconut_match_set_name_v  #278 (line in Coconut source)
            if _coconut_match_check_1 and not (origin in _MAPPINGS):  #278 (line in Coconut source)
                _coconut_match_check_1 = False  #278 (line in Coconut source)

            if _coconut_match_check_1:  #278 (line in Coconut source)

                    if TYPE_CHECKING:  #278 (line in Coconut source)
                        assert origin in _MAPPINGS  #278 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #278 (line in Coconut source)

        if not _coconut_match_check_1:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #279 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #279 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                origin = _coconut_sentinel  #279 (line in Coconut source)
                v = _coconut_sentinel  #279 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_188 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #279 (line in Coconut source)
                _coconut_match_temp_189 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #279 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_188  #279 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_189  #279 (line in Coconut source)
                if not _coconut_match_kwargs:  #279 (line in Coconut source)
                    _coconut_match_check_1 = True  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #279 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #279 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #279 (line in Coconut source)
                    v = _coconut_match_set_name_v  #279 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(origin, "_fields")):  #279 (line in Coconut source)
                _coconut_match_check_1 = False  #279 (line in Coconut source)

            if _coconut_match_check_1:  #279 (line in Coconut source)

                    if TYPE_CHECKING:  #279 (line in Coconut source)
                        assert (hasattr)(origin, "_fields")  #279 (line in Coconut source)
                    return _coconut_tail_call_of(_parse_data)(origin, v)  #279 (line in Coconut source)

        if not _coconut_match_check_1:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #280 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #280 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #280 (line in Coconut source)
                origin = _coconut_sentinel  #280 (line in Coconut source)
                v = _coconut_sentinel  #280 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_190 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #280 (line in Coconut source)
                _coconut_match_temp_191 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #280 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_190  #280 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_191  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_1 = True  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #280 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #280 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #280 (line in Coconut source)
                    v = _coconut_match_set_name_v  #280 (line in Coconut source)
            if _coconut_match_check_1 and not ((isinstance)(origin, type) and _cases(origin)):  #280 (line in Coconut source)
                _coconut_match_check_1 = False  #280 (line in Coconut source)

            if _coconut_match_check_1:  #280 (line in Coconut source)

                    if TYPE_CHECKING:  #280 (line in Coconut source)
                        assert (isinstance)(origin, type) and _cases(origin)  #280 (line in Coconut source)
                    return _coconut_tail_call_of(_parse_variant)(origin, v)  #280 (line in Coconut source)

        if not _coconut_match_check_1:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #281 (line in Coconut source)
                tp = _coconut_sentinel  #281 (line in Coconut source)
            if (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #281 (line in Coconut source)
                _coconut_match_temp_192 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #281 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_192  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_1 = True  #281 (line in Coconut source)
            if _coconut_match_check_1:  #281 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #281 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #281 (line in Coconut source)

            if _coconut_match_check_1:  #281 (line in Coconut source)

                    raise TypeError("no FromJSON instance for " + _type_name(tp))  #282 (line in Coconut source)



        if _coconut_match_check_1 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as:', _coconut_match_args)  #245 (line in Coconut source)




@_coconut_tco  #285 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #285 (line in Coconut source)
    if (__coconut_none_coalesce_1__ := next((r for r in (_parse(a, v) for a in args) if (isinstance)(r, Right)), None)) is None:  #286 (line in Coconut source)
        return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, no alternative matched {_coconut_format_1}".format(_coconut_format_0=(_type_name(tp)), _coconut_format_1=(_value_type_name(v))))  #286 (line in Coconut source)
    return __coconut_none_coalesce_1__  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #285 (line in Coconut source)


def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #291 (line in Coconut source)
    return ((fmap)(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"]))) if "Left" in items else (fmap)(Right, _at('.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"]))))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #291 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #298 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #299 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping)  #300 (line in Coconut source)


if TYPE_CHECKING:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #303 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #303 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #303 (line in Coconut source)
else:  #303 (line in Coconut source)
    @_coconut_tco  #303 (line in Coconut source)
    @_coconut_mark_as_match  #304 (line in Coconut source)
    def _parse_array(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #303 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #303 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #303 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #303 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #303 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #303 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #303 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #303 (line in Coconut source)
        if not _coconut_match_check_2:  #307 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #307 (line in Coconut source)
            _coconut_match_temp_193 = False  #307 (line in Coconut source)
            _coconut_match_set_name_elem_tp = _coconut_sentinel  #307 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                elem_tp = _coconut_sentinel  #307 (line in Coconut source)
                elems = _coconut_sentinel  #307 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #307 (line in Coconut source)
                    _coconut_match_temp_194 = _coconut_match_args[2]  #307 (line in Coconut source)
                    _coconut_match_temp_195 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #307 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_194, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_194, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_194) == 2) and (_coconut_match_temp_194[1] == Ellipsis):  #307 (line in Coconut source)
                        _coconut_match_temp_193 = _coconut.isinstance(_coconut_match_temp_194, _coconut.str_like_types)  #307 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_194[0]  #307 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_195  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_2 = True  #307 (line in Coconut source)
            if _coconut_match_check_2:  #307 (line in Coconut source)
                if _coconut_match_set_name_elem_tp is not _coconut_sentinel:  #307 (line in Coconut source)
                    elem_tp = _coconut_match_set_name_elem_tp  #307 (line in Coconut source)
                if _coconut_match_set_name_elems is not _coconut_sentinel:  #307 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #307 (line in Coconut source)
            if _coconut_match_check_2 and (_coconut_match_temp_193):  #307 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_array:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #307 (line in Coconut source)

            if _coconut_match_check_2:  #307 (line in Coconut source)

                    return (fmap)(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #307 (line in Coconut source)

        if not _coconut_match_check_2:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #308 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #308 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #308 (line in Coconut source)
                args = _coconut_sentinel  #308 (line in Coconut source)
                elems = _coconut_sentinel  #308 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #308 (line in Coconut source)
                    _coconut_match_temp_196 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #308 (line in Coconut source)
                    _coconut_match_temp_197 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #308 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_196  #308 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_197  #308 (line in Coconut source)
                    if not _coconut_match_kwargs:  #308 (line in Coconut source)
                        _coconut_match_check_2 = True  #308 (line in Coconut source)
            if _coconut_match_check_2:  #308 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #308 (line in Coconut source)
                    args = _coconut_match_set_name_args  #308 (line in Coconut source)
                if _coconut_match_set_name_elems is not _coconut_sentinel:  #308 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #308 (line in Coconut source)
            if _coconut_match_check_2 and not (args and len(args) != len(elems)):  #308 (line in Coconut source)
                _coconut_match_check_2 = False  #308 (line in Coconut source)

            if _coconut_match_check_2:  #308 (line in Coconut source)

                    if TYPE_CHECKING:  #308 (line in Coconut source)
                        assert args and len(args) != len(elems)  #308 (line in Coconut source)
                    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0}-tuple failed, expected an array of length {_coconut_format_1}, but encountered an array of length {_coconut_format_2}".format(_coconut_format_0=(len(args)), _coconut_format_1=(len(args)), _coconut_format_2=(len(elems))))  #308 (line in Coconut source)

        if not _coconut_match_check_2:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #311 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #311 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #311 (line in Coconut source)
                args = _coconut_sentinel  #311 (line in Coconut source)
                elems = _coconut_sentinel  #311 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #311 (line in Coconut source)
                    _coconut_match_temp_198 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #311 (line in Coconut source)
                    _coconut_match_temp_199 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #311 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_198  #311 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_199  #311 (line in Coconut source)
                    if not _coconut_match_kwargs:  #311 (line in Coconut source)
                        _coconut_match_check_2 = True  #311 (line in Coconut source)
            if _coconut_match_check_2:  #311 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #311 (line in Coconut source)
                    args = _coconut_match_set_name_args  #311 (line in Coconut source)
                if _coconut_match_set_name_elems is not _coconut_sentinel:  #311 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #311 (line in Coconut source)

            if _coconut_match_check_2:  #311 (line in Coconut source)

                    return (fmap)(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #311 (line in Coconut source)

        if not _coconut_match_check_2:  #312 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #312 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #312 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #312 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #312 (line in Coconut source)
            if TYPE_CHECKING:  #312 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #312 (line in Coconut source)
                origin = _coconut_sentinel  #312 (line in Coconut source)
                args = _coconut_sentinel  #312 (line in Coconut source)
                elems = _coconut_sentinel  #312 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #312 (line in Coconut source)
                _coconut_match_temp_200 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #312 (line in Coconut source)
                _coconut_match_temp_201 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #312 (line in Coconut source)
                _coconut_match_temp_202 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #312 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_200  #312 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_201  #312 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_202  #312 (line in Coconut source)
                if not _coconut_match_kwargs:  #312 (line in Coconut source)
                    _coconut_match_check_2 = True  #312 (line in Coconut source)
            if _coconut_match_check_2:  #312 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #312 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #312 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #312 (line in Coconut source)
                    args = _coconut_match_set_name_args  #312 (line in Coconut source)
                if _coconut_match_set_name_elems is not _coconut_sentinel:  #312 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #312 (line in Coconut source)

            if _coconut_match_check_2:  #312 (line in Coconut source)

                    return (fmap)(origin if origin in (list, frozenset, set) else list if origin in _SEQUENCES else frozenset, _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #312 (line in Coconut source)



        if _coconut_match_check_2 is False:  #303 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array:', _coconut_match_args)  #303 (line in Coconut source)




@_coconut_tco  #317 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #317 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at("[{_coconut_format_0}]".format(_coconut_format_0=(i)), _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #317 (line in Coconut source)


if TYPE_CHECKING:  #321 (line in Coconut source)
    @_coconut_tco  #321 (line in Coconut source)
    def _parse_key(tp: T.Any, key: str) -> Either:  #321 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #321 (line in Coconut source)
else:  #321 (line in Coconut source)
    @_coconut_tco  #321 (line in Coconut source)
    @_coconut_mark_as_match  #322 (line in Coconut source)
    def _parse_key(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #321 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #321 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #321 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #321 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #321 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #321 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #321 (line in Coconut source)
        if not _coconut_match_check_3:  #323 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #323 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #323 (line in Coconut source)
            if TYPE_CHECKING:  #323 (line in Coconut source)
                key = _coconut_sentinel  #323 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #323 (line in Coconut source)
                if _coconut_match_args[0] == int:  #323 (line in Coconut source)
                    _coconut_match_temp_203 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #323 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_203  #323 (line in Coconut source)
                    if not _coconut_match_kwargs:  #323 (line in Coconut source)
                        _coconut_match_check_3 = True  #323 (line in Coconut source)
            if _coconut_match_check_3:  #323 (line in Coconut source)
                if _coconut_match_set_name_key is not _coconut_sentinel:  #323 (line in Coconut source)
                    key = _coconut_match_set_name_key  #323 (line in Coconut source)

            if _coconut_match_check_3:  #323 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right, safe_call(int, key))).result_or)(Left("parsing Int failed, could not parse key {_coconut_format_0!r}".format(_coconut_format_0=(key))))  #323 (line in Coconut source)

        if not _coconut_match_check_3:  #328 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #328 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #328 (line in Coconut source)
            if TYPE_CHECKING:  #328 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #328 (line in Coconut source)
                key = _coconut_sentinel  #328 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                _coconut_match_temp_204 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #328 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_204  #328 (line in Coconut source)
                if not _coconut_match_kwargs:  #328 (line in Coconut source)
                    _coconut_match_check_3 = True  #328 (line in Coconut source)
            if _coconut_match_check_3:  #328 (line in Coconut source)
                if _coconut_match_set_name_key is not _coconut_sentinel:  #328 (line in Coconut source)
                    key = _coconut_match_set_name_key  #328 (line in Coconut source)

            if _coconut_match_check_3:  #328 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(key)  #328 (line in Coconut source)



        if _coconut_match_check_3 is False:  #321 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_key:', _coconut_match_args)  #321 (line in Coconut source)




def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #331 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #336 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #337 (line in Coconut source)


    return (fmap)(dict, _sequence(((_both)(_parse_key(_coconut_where_key_tp_0, k), _at(".{_coconut_format_0}".format(_coconut_format_0=(k)), _parse(_coconut_where_value_tp_0, item))) for k, item in items.items())))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #331 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #340 (line in Coconut source)
    if (isinstance)(a, Left):  #341 (line in Coconut source)
        return a  #341 (line in Coconut source)
    if (isinstance)(b, Left):  #341 (line in Coconut source)
        return b  #341 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #340 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def _parse_data(cls: T.Any, v: Value) -> Either:  #344 (line in Coconut source)
    """A data type (or a variant of a union) from an Object of its fields."""  #345 (line in Coconut source)
    if not (isinstance)(v, Object):  #346 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #347 (line in Coconut source)
    hints = _type_hints(cls)  #348 (line in Coconut source)
    fields = (_parse_field(cls, hints.get(name, T.Any), v.items, name) for name in cls._fields)  #349 (line in Coconut source)
    return (fmap)(lambda values: cls(*values), _sequence(fields))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #344 (line in Coconut source)


if TYPE_CHECKING:  #353 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    def _parse_field(cls: T.Any, tp: T.Any, items: T.Mapping[str, Value], name: str) -> Either:  #353 (line in Coconut source)
        """The field name (of type tp) of a cls, from the items of an Object."""  #353 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #353 (line in Coconut source)
else:  #353 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    @_coconut_mark_as_match  #354 (line in Coconut source)
    def _parse_field(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #353 (line in Coconut source)
        """The field name (of type tp) of a cls, from the items of an Object."""  #353 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #353 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #353 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #353 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #353 (line in Coconut source)
        if TYPE_CHECKING:  #353 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #353 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #353 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #353 (line in Coconut source)
        if not _coconut_match_check_4:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #356 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #356 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #356 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #356 (line in Coconut source)
            if TYPE_CHECKING:  #356 (line in Coconut source)
                tp = _coconut_sentinel  #356 (line in Coconut source)
                items = _coconut_sentinel  #356 (line in Coconut source)
                name = _coconut_sentinel  #356 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("items" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_205 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #356 (line in Coconut source)
                _coconut_match_temp_206 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("items")  #356 (line in Coconut source)
                _coconut_match_temp_207 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #356 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_205  #356 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_206  #356 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_207  #356 (line in Coconut source)
                if not _coconut_match_kwargs:  #356 (line in Coconut source)
                    _coconut_match_check_4 = True  #356 (line in Coconut source)
            if _coconut_match_check_4:  #356 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #356 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #356 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #356 (line in Coconut source)
                    items = _coconut_match_set_name_items  #356 (line in Coconut source)
                if _coconut_match_set_name_name is not _coconut_sentinel:  #356 (line in Coconut source)
                    name = _coconut_match_set_name_name  #356 (line in Coconut source)
            if _coconut_match_check_4 and not (name in items):  #356 (line in Coconut source)
                _coconut_match_check_4 = False  #356 (line in Coconut source)

            if _coconut_match_check_4:  #356 (line in Coconut source)

                    if TYPE_CHECKING:  #356 (line in Coconut source)
                        assert name in items  #356 (line in Coconut source)
                    return _coconut_tail_call_of(_at)(".{_coconut_format_0}".format(_coconut_format_0=(name)), _parse(tp, items[name]))  #356 (line in Coconut source)

        if not _coconut_match_check_4:  #357 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #357 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #357 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #357 (line in Coconut source)
            if TYPE_CHECKING:  #357 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #357 (line in Coconut source)
                tp = _coconut_sentinel  #357 (line in Coconut source)
                name = _coconut_sentinel  #357 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #357 (line in Coconut source)
                _coconut_match_temp_208 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #357 (line in Coconut source)
                _coconut_match_temp_209 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #357 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_208  #357 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_209  #357 (line in Coconut source)
                if not _coconut_match_kwargs:  #357 (line in Coconut source)
                    _coconut_match_check_4 = True  #357 (line in Coconut source)
            if _coconut_match_check_4:  #357 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #357 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #357 (line in Coconut source)
                if _coconut_match_set_name_name is not _coconut_sentinel:  #357 (line in Coconut source)
                    name = _coconut_match_set_name_name  #357 (line in Coconut source)
            if _coconut_match_check_4 and not (_is_optional(tp)):  #357 (line in Coconut source)
                _coconut_match_check_4 = False  #357 (line in Coconut source)

            if _coconut_match_check_4:  #357 (line in Coconut source)

                    if TYPE_CHECKING:  #357 (line in Coconut source)
                        assert _is_optional(tp)  #357 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(nothing if type_parts(tp)[0] in (Maybe, Just) else None)  #357 (line in Coconut source)

        if not _coconut_match_check_4:  #358 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #358 (line in Coconut source)
            _coconut_match_set_name_cls = _coconut_sentinel  #358 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #358 (line in Coconut source)
            if TYPE_CHECKING:  #358 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #358 (line in Coconut source)
                cls = _coconut_sentinel  #358 (line in Coconut source)
                name = _coconut_sentinel  #358 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("cls" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #358 (line in Coconut source)
                _coconut_match_temp_210 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cls")  #358 (line in Coconut source)
                _coconut_match_temp_211 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #358 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_match_temp_210  #358 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_211  #358 (line in Coconut source)
                if not _coconut_match_kwargs:  #358 (line in Coconut source)
                    _coconut_match_check_4 = True  #358 (line in Coconut source)
            if _coconut_match_check_4:  #358 (line in Coconut source)
                if _coconut_match_set_name_cls is not _coconut_sentinel:  #358 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #358 (line in Coconut source)
                if _coconut_match_set_name_name is not _coconut_sentinel:  #358 (line in Coconut source)
                    name = _coconut_match_set_name_name  #358 (line in Coconut source)

            if _coconut_match_check_4:  #358 (line in Coconut source)

                    return _coconut_tail_call_of(Left)('parsing {_coconut_format_0} failed, key "{_coconut_format_1}" not found'.format(_coconut_format_0=(cls.__name__), _coconut_format_1=(name)))  #358 (line in Coconut source)



        if _coconut_match_check_4 is False:  #353 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_field:', _coconut_match_args)  #353 (line in Coconut source)




@_coconut_tco  #361 (line in Coconut source)
def _parse_variant(base: T.Any, v: Value) -> Either:  #361 (line in Coconut source)
    """A union: from its variant's name, or an Object with a "tag" naming the variant."""  #362 (line in Coconut source)
    cases = {c.__name__: c for c in _cases(base)}  #363 (line in Coconut source)
    _coconut_case_match_to_2 = v  #364 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #365 (line in Coconut source)
    if TYPE_CHECKING:  #365 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #365 (line in Coconut source)
        text = _coconut_sentinel  #365 (line in Coconut source)
    _coconut_match_temp_212 = String  #365 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_212)):  #365 (line in Coconut source)
        _coconut_match_temp_213 = _coconut.getattr(_coconut_match_temp_212, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_212, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_212)  #365 (line in Coconut source)
        _coconut_case_match_check_2 = True  #365 (line in Coconut source)
    if _coconut_case_match_check_2:  #365 (line in Coconut source)
        _coconut_case_match_check_2 = False  #365 (line in Coconut source)
        if not _coconut_case_match_check_2:  #365 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #365 (line in Coconut source)
            if _coconut_match_temp_213:  #365 (line in Coconut source)
                if TYPE_CHECKING:  #365 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_2, String)  #365 (line in Coconut source)
                    _coconut_match_temp_214 = _coconut_case_match_to_2  #365 (line in Coconut source)
                else:  #365 (line in Coconut source)
                    _coconut_match_temp_214 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #365 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_214) >= 1:  #365 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_214[0]  #365 (line in Coconut source)
                    _coconut_match_temp_215 = (_coconut.len(_coconut_match_temp_214) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_214) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_214[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_214) == 1  #365 (line in Coconut source)
                    if _coconut_match_temp_215:  #365 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #365 (line in Coconut source)
            if _coconut_case_match_check_2:  #365 (line in Coconut source)
                if _coconut_match_set_name_text is not _coconut_sentinel:  #365 (line in Coconut source)
                    text = _coconut_match_set_name_text  #365 (line in Coconut source)

        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #365 (line in Coconut source)
            if not _coconut_match_temp_213:  #365 (line in Coconut source)
                _coconut_match_temp_216 = _coconut_self_match(String, _coconut_case_match_to_2)  #365 (line in Coconut source)
                _coconut_case_match_check_2 = True  #365 (line in Coconut source)
            if _coconut_case_match_check_2:  #365 (line in Coconut source)
                _coconut_case_match_check_2 = False  #365 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #365 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #365 (line in Coconut source)
                    if _coconut_match_temp_216:  #365 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_case_match_to_2  #365 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #365 (line in Coconut source)
                    if _coconut_case_match_check_2:  #365 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #365 (line in Coconut source)
                            text = _coconut_match_set_name_text  #365 (line in Coconut source)

                if not _coconut_case_match_check_2:  #365 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #365 (line in Coconut source)
                    if not _coconut_match_temp_216:  #365 (line in Coconut source)
                        _coconut_match_temp_217 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #365 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_217) is not _coconut.tuple:  #365 (line in Coconut source)
                            raise _coconut.TypeError("String.__match_args__ must be a tuple")  #365 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_217) < 1:  #365 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_217),))  #365 (line in Coconut source)
                        _coconut_match_temp_218 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_217[0], _coconut_sentinel)  #365 (line in Coconut source)
                        if _coconut_match_temp_218 is not _coconut_sentinel:  #365 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_218  #365 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #365 (line in Coconut source)
                    if _coconut_case_match_check_2:  #365 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #365 (line in Coconut source)
                            text = _coconut_match_set_name_text  #365 (line in Coconut source)




    if _coconut_case_match_check_2 and not (_all_nullary(base) and text in cases):  #365 (line in Coconut source)
        _coconut_case_match_check_2 = False  #365 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #365 (line in Coconut source)
        if TYPE_CHECKING:  #365 (line in Coconut source)
            assert _all_nullary(base) and text in cases  #365 (line in Coconut source)
        return _coconut_tail_call_of(Right)(cases[text]())  #366 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #367 (line in Coconut source)
        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #367 (line in Coconut source)
            items = _coconut_sentinel  #367 (line in Coconut source)
        _coconut_match_temp_219 = Object  #367 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_219)):  #367 (line in Coconut source)
            _coconut_match_temp_220 = _coconut.getattr(_coconut_match_temp_219, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_219, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_219)  #367 (line in Coconut source)
            _coconut_case_match_check_2 = True  #367 (line in Coconut source)
        if _coconut_case_match_check_2:  #367 (line in Coconut source)
            _coconut_case_match_check_2 = False  #367 (line in Coconut source)
            if not _coconut_case_match_check_2:  #367 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #367 (line in Coconut source)
                if _coconut_match_temp_220:  #367 (line in Coconut source)
                    if TYPE_CHECKING:  #367 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, Object)  #367 (line in Coconut source)
                        _coconut_match_temp_221 = _coconut_case_match_to_2  #367 (line in Coconut source)
                    else:  #367 (line in Coconut source)
                        _coconut_match_temp_221 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #367 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_221) >= 1:  #367 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_221[0]  #367 (line in Coconut source)
                        _coconut_match_temp_222 = (_coconut.len(_coconut_match_temp_221) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_221) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_221[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_221) == 1  #367 (line in Coconut source)
                        if _coconut_match_temp_222:  #367 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #367 (line in Coconut source)
                if _coconut_case_match_check_2:  #367 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #367 (line in Coconut source)
                        items = _coconut_match_set_name_items  #367 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #367 (line in Coconut source)
                if not _coconut_match_temp_220:  #367 (line in Coconut source)
                    _coconut_match_temp_223 = _coconut_self_match(Object, _coconut_case_match_to_2)  #367 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #367 (line in Coconut source)
                if _coconut_case_match_check_2:  #367 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #367 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #367 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #367 (line in Coconut source)
                        if _coconut_match_temp_223:  #367 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_case_match_to_2  #367 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #367 (line in Coconut source)
                        if _coconut_case_match_check_2:  #367 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #367 (line in Coconut source)
                                items = _coconut_match_set_name_items  #367 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #367 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #367 (line in Coconut source)
                        if not _coconut_match_temp_223:  #367 (line in Coconut source)
                            _coconut_match_temp_224 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #367 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_224) is not _coconut.tuple:  #367 (line in Coconut source)
                                raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #367 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_224) < 1:  #367 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_224),))  #367 (line in Coconut source)
                            _coconut_match_temp_225 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_224[0], _coconut_sentinel)  #367 (line in Coconut source)
                            if _coconut_match_temp_225 is not _coconut_sentinel:  #367 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_225  #367 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #367 (line in Coconut source)
                        if _coconut_case_match_check_2:  #367 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #367 (line in Coconut source)
                                items = _coconut_match_set_name_items  #367 (line in Coconut source)




        if _coconut_case_match_check_2 and not ("tag" in items and (isinstance)(items["tag"], String) and items["tag"].text in cases):  #367 (line in Coconut source)
            _coconut_case_match_check_2 = False  #367 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #367 (line in Coconut source)
            if TYPE_CHECKING:  #367 (line in Coconut source)
                assert "tag" in items and (isinstance)(items["tag"], String) and items["tag"].text in cases  #367 (line in Coconut source)
            return _coconut_tail_call_of(_parse_data)(cases[items["tag"].text], v)  #368 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #369 (line in Coconut source)
        pass  #370 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected one of the tags {_coconut_format_1!r}".format(_coconut_format_0=(base.__name__), _coconut_format_1=(sorted(cases))))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #361 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def fromJSON(tp: T.Any, v: Value) -> Result:  #374 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #374 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def parseJSON(tp: T.Any, v: Value) -> Either:  #381 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #381 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def eitherDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Either:  #389 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #392 (line in Coconut source)
    try:  #393 (line in Coconut source)
        plain = _json.loads(s)  #394 (line in Coconut source)
    except ValueError as err:  #395 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $: {_coconut_format_0}".format(_coconut_format_0=(err)))  #396 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_parse(tp, _from_plain(plain)))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #389 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #400 (line in Coconut source)
# aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #402 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #402 (line in Coconut source)
    return result  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #400 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def decode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Maybe:  #405 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #405 (line in Coconut source)


decodeStrict = decode  #412 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #413 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #419 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #419 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #419 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #426 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #426 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #433 (line in Coconut source)
    if (isinstance)(v, kind):  #434 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #434 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(name), _coconut_format_1=(kind.__name__), _coconut_format_2=(_value_type_name(v))))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #433 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #439 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #439 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #446 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #449 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #446 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #453 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #453 (line in Coconut source)


@_coconut_tco  #460 (line in Coconut source)
def withScientific(name: str, func: _coconut.typing.Callable[[_coconut.typing.Union[int, float]], Either], v: Value) -> Either:  #460 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #460 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #467 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def field(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #474 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #478 (line in Coconut source)
    if key in obj:  #479 (line in Coconut source)
        return _coconut_tail_call_of(_at)(".{_coconut_format_0}".format(_coconut_format_0=(key)), _parse(tp, obj[key]))  #479 (line in Coconut source)
    return _coconut_tail_call_of(Left)('key "{_coconut_format_0}" not found'.format(_coconut_format_0=(key)))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #474 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def fieldMaybe(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #482 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #486 (line in Coconut source)
    if key not in obj or (isinstance)(obj[key], Null):  #487 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #487 (line in Coconut source)
    return (fmap)(Just, field(obj, key, tp))  #487 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #482 (line in Coconut source)


def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #493 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #497 (line in Coconut source)
    return (fmap)(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #493 (line in Coconut source)


__all__ = ["Value", "Object", "Array", "String", "Number", "Bool", "Null", "object", "pair", "emptyObject", "emptyArray", "toJSON", "encode", "encodePretty", "Result", "Error", "Success", "fromJSON", "parseJSON", "eitherDecode", "eitherDecodeStrict", "decode", "decodeStrict", "parseEither", "parseMaybe", "withObject", "withArray", "withText", "withScientific", "withBool", "field", "fieldMaybe", "_coconut_op_U2e_U21_U3d"]  #501 (line in Coconut source)
