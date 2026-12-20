#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8ac3c1d

# Compiled with Coconut version 3.3.1-post_dev14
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
_coconut_header_info = ('3.3.1-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

from prelude.base.types import Maybe  #38 (line in Coconut source)
from prelude.base.types import Just  #38 (line in Coconut source)
from prelude.base.types import Nothing  #38 (line in Coconut source)
from prelude.base.types import nothing  #38 (line in Coconut source)
from prelude.base.types import Either  #38 (line in Coconut source)
from prelude.base.types import Left  #38 (line in Coconut source)
from prelude.base.types import Right  #38 (line in Coconut source)
from prelude.util import _union_of as _variant_base  #39 (line in Coconut source)
from prelude.util import _union_variants as _cases  #39 (line in Coconut source)
from prelude.util import type_parts  #39 (line in Coconut source)


# Values:


class _coconut_union_Value(_coconut.union_base):  #45 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int
    --  or a float
    """  #50 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Object], _coconut.typing.Type[Array], _coconut.typing.Type[String], _coconut.typing.Type[Number], _coconut.typing.Type[Bool], _coconut.typing.Type[Null]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'String', 'Number', 'Bool', 'Null')  #45 (line in Coconut source)
_coconut_union_Value.__name__ = _coconut_union_Value.__qualname__ = _coconut_py_str('Value')  #45 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.typing.NamedTuple("Object", [("items", 'T.Mapping[str, T.Any]')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('items',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class Array(_coconut_union_Value, _coconut.typing.NamedTuple("Array", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('elems',)  #52 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class String(_coconut_union_Value, _coconut.typing.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('text',)  #53 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class Number(_coconut_union_Value, _coconut.typing.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float]')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('n',)  #54 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class Bool(_coconut_union_Value, _coconut.typing.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('b',)  #55 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (b,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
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
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)



if TYPE_CHECKING:  #45 (line in Coconut source)
    Value = Object | Array | String | Number | Bool | Null  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, String, Number, Bool, Null)  #45 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #45 (line in Coconut source)
    Value = _coconut_union_Value  #45 (line in Coconut source)

def _value_type_name(v: T.Any) -> str:  #59 (line in Coconut source)
    return type(v).__name__ if (isinstance)(v, Value) else "a non-Value"  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #59 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #62 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #67 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(kwargs.items())  #69 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #62 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #72 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #75 (line in Coconut source)
    return (key, toJSON(value))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #72 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
emptyArray: Value = Array(())  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


# Encoding:


def _all_nullary(base: type) -> bool:  #86 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #86 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def toJSON(x: T.Any) -> Value:  #90 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #90 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_mark_as_match  #93 (line in Coconut source)
    def toJSON(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #90 (line in Coconut source)
        def _coconut_mock_0(_coconut_match_first_arg=_coconut_sentinel, *_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #90 (line in Coconut source)
            if _coconut_match_first_arg is _coconut_sentinel: _coconut_match_first_arg = _coconut_recursive_func_0._coconut_tco_func.__defaults__[0]  # type: ignore  #90 (line in Coconut source)
            return (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,)  #90 (line in Coconut source)
        while True:  #90 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #90 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #90 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #90 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #90 (line in Coconut source)
            if not _coconut_match_check_0:  #95 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #95 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #95 (line in Coconut source)
                if TYPE_CHECKING:  #95 (line in Coconut source)
                    x = _coconut_sentinel  #95 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Value):  #95 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #95 (line in Coconut source)
                        x = _coconut_match_set_name_x  #95 (line in Coconut source)

                if _coconut_match_check_0:  #95 (line in Coconut source)

                        return x  #95 (line in Coconut source)

            if not _coconut_match_check_0:  #96 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #96 (line in Coconut source)
                if TYPE_CHECKING:  #96 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
                    x = _coconut_sentinel  #96 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #96 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #96 (line in Coconut source)
                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                        _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #96 (line in Coconut source)
                        x = _coconut_match_set_name_x  #96 (line in Coconut source)
                if _coconut_match_check_0 and not ((hasattr)(x, "__toJSON__")):  #96 (line in Coconut source)
                    _coconut_match_check_0 = False  #96 (line in Coconut source)

                if _coconut_match_check_0:  #96 (line in Coconut source)

                        if TYPE_CHECKING:  #96 (line in Coconut source)
                            assert (hasattr)(x, "__toJSON__")  #96 (line in Coconut source)
                        return _coconut_tail_call_of(x.__toJSON__)()  #96 (line in Coconut source)

            if not _coconut_match_check_0:  #97 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #97 (line in Coconut source)
                if TYPE_CHECKING:  #97 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #97 (line in Coconut source)
                if _coconut_match_args_len == 1:  #97 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_0 = True  #97 (line in Coconut source)

                if _coconut_match_check_0:  #97 (line in Coconut source)

                        return _coconut_tail_call_of(Null)()  #97 (line in Coconut source)

            if not _coconut_match_check_0:  #98 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #98 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                if TYPE_CHECKING:  #98 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #98 (line in Coconut source)
                    x = _coconut_sentinel  #98 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #98 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, bool):  #98 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #98 (line in Coconut source)
                        x = _coconut_match_set_name_x  #98 (line in Coconut source)

                if _coconut_match_check_0:  #98 (line in Coconut source)

                        return _coconut_tail_call_of(Bool)(x)  #98 (line in Coconut source)

            if not _coconut_match_check_0:  #99 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #99 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #99 (line in Coconut source)
                if TYPE_CHECKING:  #99 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #99 (line in Coconut source)
                    x = _coconut_sentinel  #99 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, (int, float)):  #99 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
                if _coconut_match_check_0:  #99 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #99 (line in Coconut source)
                        x = _coconut_match_set_name_x  #99 (line in Coconut source)

                if _coconut_match_check_0:  #99 (line in Coconut source)

                        return _coconut_tail_call_of(Number)(x)  #99 (line in Coconut source)

            if not _coconut_match_check_0:  #100 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #100 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #100 (line in Coconut source)
                if TYPE_CHECKING:  #100 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #100 (line in Coconut source)
                    x = _coconut_sentinel  #100 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #100 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, str):  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
                if _coconut_match_check_0:  #100 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #100 (line in Coconut source)
                        x = _coconut_match_set_name_x  #100 (line in Coconut source)

                if _coconut_match_check_0:  #100 (line in Coconut source)

                        return _coconut_tail_call_of(String)(x)  #100 (line in Coconut source)

            if not _coconut_match_check_0:  #101 (line in Coconut source)
                if not TYPE_CHECKING:  #101 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #101 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Just)):  #101 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
                    if TYPE_CHECKING:  #101 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #101 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_sentinel  #101 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_sentinel  #101 (line in Coconut source)
                        _coconut_match_temp_7 = False  # type: _coconut.bool  #101 (line in Coconut source)
                        y = _coconut_sentinel  #101 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #101 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #101 (line in Coconut source)
                        _coconut_match_temp_8 = Just  #101 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, _coconut_match_temp_8)):  #101 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #101 (line in Coconut source)
                            if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                _coconut_match_check_0 = True  #101 (line in Coconut source)
                    if _coconut_match_check_0:  #101 (line in Coconut source)
                        _coconut_match_check_0 = False  #101 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #101 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #101 (line in Coconut source)
                            if _coconut_match_temp_6:  #101 (line in Coconut source)
                                if TYPE_CHECKING:  #101 (line in Coconut source)
                                    _coconut_match_temp_9 = _coconut_match_temp_5  #101 (line in Coconut source)
                                else:  #101 (line in Coconut source)
                                    _coconut_match_temp_9 = _coconut_tuple_getitem(_coconut_match_temp_5, _coconut_all_fields)  #101 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_9) >= 1:  #101 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_9[0]  #101 (line in Coconut source)
                                    _coconut_match_temp_10 = (_coconut.len(_coconut_match_temp_9) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_9) <= _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_5, "_coconut_data_defaults", {}) and _coconut_match_temp_9[i] == _coconut.getattr(_coconut_match_temp_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_5, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_5, "__match_args__") else _coconut.len(_coconut_match_temp_9) == 1  #101 (line in Coconut source)
                                    if _coconut_match_temp_10:  #101 (line in Coconut source)
                                        _coconut_match_check_0 = True  #101 (line in Coconut source)
                            if _coconut_match_check_0:  #101 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #101 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #101 (line in Coconut source)

                        if not _coconut_match_check_0:  #101 (line in Coconut source)
                            if not _coconut_match_temp_6:  #101 (line in Coconut source)
                                if TYPE_CHECKING:  #101 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_5, Just)  #101 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut_self_match(Just, _coconut_match_temp_5)  #101 (line in Coconut source)
                                else:  #101 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut_self_match(Just, _coconut_match_temp_5)  #101 (line in Coconut source)
                                _coconut_match_check_0 = True  #101 (line in Coconut source)
                            if _coconut_match_check_0:  #101 (line in Coconut source)
                                _coconut_match_check_0 = False  #101 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #101 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_sentinel  #101 (line in Coconut source)
                                    if _coconut_match_temp_7:  #101 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_5  #101 (line in Coconut source)
                                        _coconut_match_check_0 = True  #101 (line in Coconut source)
                                    if _coconut_match_check_0:  #101 (line in Coconut source)
                                        if _coconut_match_set_name_y is not _coconut_sentinel:  #101 (line in Coconut source)
                                            y = _coconut_match_set_name_y  #101 (line in Coconut source)

                                if not _coconut_match_check_0:  #101 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_sentinel  #101 (line in Coconut source)
                                    if not _coconut_match_temp_7:  #101 (line in Coconut source)
                                        _coconut_match_temp_11 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #101 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_11) is not _coconut.tuple:  #101 (line in Coconut source)
                                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #101 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_11) < 1:  #101 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_11),))  #101 (line in Coconut source)
                                        _coconut_match_temp_12 = _coconut.getattr(_coconut_match_temp_5, _coconut_match_temp_11[0], _coconut_sentinel)  #101 (line in Coconut source)
                                        if _coconut_match_temp_12 is not _coconut_sentinel:  #101 (line in Coconut source)
                                            _coconut_match_set_name_y = _coconut_match_temp_12  #101 (line in Coconut source)
                                            _coconut_match_check_0 = True  #101 (line in Coconut source)
                                    if _coconut_match_check_0:  #101 (line in Coconut source)
                                        if _coconut_match_set_name_y is not _coconut_sentinel:  #101 (line in Coconut source)
                                            y = _coconut_match_set_name_y  #101 (line in Coconut source)





                if _coconut_match_check_0:  #101 (line in Coconut source)

                        try:  #101 (line in Coconut source)
                            _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #101 (line in Coconut source)
                        except _coconut.NameError:  #101 (line in Coconut source)
                            _coconut_tre_check_0 = False  #101 (line in Coconut source)
                        if _coconut_tre_check_0:  #101 (line in Coconut source)
                            (_coconut_match_first_arg, _coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #101 (line in Coconut source)
                            continue  #101 (line in Coconut source)
                        else:  #101 (line in Coconut source)
                            return _coconut_tail_call_of(toJSON)(y)  #101 (line in Coconut source)


            if not _coconut_match_check_0:  #102 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Nothing)):  #102 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #102 (line in Coconut source)
                    if TYPE_CHECKING:  #102 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #102 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_sentinel  #102 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_sentinel  #102 (line in Coconut source)
                        _coconut_match_temp_15 = False  # type: _coconut.bool  #102 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0]  #102 (line in Coconut source)
                        _coconut_match_temp_16 = Nothing  #102 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, _coconut_match_temp_16)):  #102 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut.getattr(_coconut_match_temp_16, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_16)  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_0 = True  #102 (line in Coconut source)
                    if _coconut_match_check_0:  #102 (line in Coconut source)
                        _coconut_match_check_0 = False  #102 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #102 (line in Coconut source)
                            if _coconut_match_temp_14:  #102 (line in Coconut source)
                                _coconut_match_temp_17 = (_coconut_tuple_len(_coconut_match_temp_13) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_13) <= _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_13, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_13, i) == _coconut.getattr(_coconut_match_temp_13, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_13, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_13, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_13) == 0  #102 (line in Coconut source)
                                if _coconut_match_temp_17:  #102 (line in Coconut source)
                                    _coconut_match_check_0 = True  #102 (line in Coconut source)

                        if not _coconut_match_check_0:  #102 (line in Coconut source)
                            if not _coconut_match_temp_14:  #102 (line in Coconut source)
                                if TYPE_CHECKING:  #102 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_13, Nothing)  #102 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut_self_match(Nothing, _coconut_match_temp_13)  #102 (line in Coconut source)
                                else:  #102 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut_self_match(Nothing, _coconut_match_temp_13)  #102 (line in Coconut source)
                                _coconut_match_check_0 = True  #102 (line in Coconut source)
                            if _coconut_match_check_0:  #102 (line in Coconut source)
                                _coconut_match_check_0 = False  #102 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #102 (line in Coconut source)
                                    if _coconut_match_temp_15:  #102 (line in Coconut source)
                                        _coconut_match_check_0 = True  #102 (line in Coconut source)

                                if not _coconut_match_check_0:  #102 (line in Coconut source)
                                    if not _coconut_match_temp_15:  #102 (line in Coconut source)
                                        _coconut_match_check_0 = True  #102 (line in Coconut source)





                if _coconut_match_check_0:  #102 (line in Coconut source)

                        return _coconut_tail_call_of(Null)()  #102 (line in Coconut source)

            if not _coconut_match_check_0:  #103 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Left)):  #103 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #103 (line in Coconut source)
                    if TYPE_CHECKING:  #103 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #103 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_sentinel  #103 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_sentinel  #103 (line in Coconut source)
                        _coconut_match_temp_20 = False  # type: _coconut.bool  #103 (line in Coconut source)
                        l = _coconut_sentinel  #103 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0]  #103 (line in Coconut source)
                        _coconut_match_temp_21 = Left  #103 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, _coconut_match_temp_21)):  #103 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut.getattr(_coconut_match_temp_21, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_21)  #103 (line in Coconut source)
                            if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                _coconut_match_check_0 = True  #103 (line in Coconut source)
                    if _coconut_match_check_0:  #103 (line in Coconut source)
                        _coconut_match_check_0 = False  #103 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #103 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_sentinel  #103 (line in Coconut source)
                            if _coconut_match_temp_19:  #103 (line in Coconut source)
                                if TYPE_CHECKING:  #103 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut_match_temp_18  #103 (line in Coconut source)
                                else:  #103 (line in Coconut source)
                                    _coconut_match_temp_22 = _coconut_tuple_getitem(_coconut_match_temp_18, _coconut_all_fields)  #103 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_22) >= 1:  #103 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_match_temp_22[0]  #103 (line in Coconut source)
                                    _coconut_match_temp_23 = (_coconut.len(_coconut_match_temp_22) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_22) <= _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {}) and _coconut_match_temp_22[i] == _coconut.getattr(_coconut_match_temp_18, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_18, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_18, "__match_args__") else _coconut.len(_coconut_match_temp_22) == 1  #103 (line in Coconut source)
                                    if _coconut_match_temp_23:  #103 (line in Coconut source)
                                        _coconut_match_check_0 = True  #103 (line in Coconut source)
                            if _coconut_match_check_0:  #103 (line in Coconut source)
                                if _coconut_match_set_name_l is not _coconut_sentinel:  #103 (line in Coconut source)
                                    l = _coconut_match_set_name_l  #103 (line in Coconut source)

                        if not _coconut_match_check_0:  #103 (line in Coconut source)
                            if not _coconut_match_temp_19:  #103 (line in Coconut source)
                                if TYPE_CHECKING:  #103 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_18, Left)  #103 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut_self_match(Left, _coconut_match_temp_18)  #103 (line in Coconut source)
                                else:  #103 (line in Coconut source)
                                    _coconut_match_temp_20 = _coconut_self_match(Left, _coconut_match_temp_18)  #103 (line in Coconut source)
                                _coconut_match_check_0 = True  #103 (line in Coconut source)
                            if _coconut_match_check_0:  #103 (line in Coconut source)
                                _coconut_match_check_0 = False  #103 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #103 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_sentinel  #103 (line in Coconut source)
                                    if _coconut_match_temp_20:  #103 (line in Coconut source)
                                        _coconut_match_set_name_l = _coconut_match_temp_18  #103 (line in Coconut source)
                                        _coconut_match_check_0 = True  #103 (line in Coconut source)
                                    if _coconut_match_check_0:  #103 (line in Coconut source)
                                        if _coconut_match_set_name_l is not _coconut_sentinel:  #103 (line in Coconut source)
                                            l = _coconut_match_set_name_l  #103 (line in Coconut source)

                                if not _coconut_match_check_0:  #103 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_sentinel  #103 (line in Coconut source)
                                    if not _coconut_match_temp_20:  #103 (line in Coconut source)
                                        _coconut_match_temp_24 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #103 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_24) is not _coconut.tuple:  #103 (line in Coconut source)
                                            raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #103 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_24) < 1:  #103 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_24),))  #103 (line in Coconut source)
                                        _coconut_match_temp_25 = _coconut.getattr(_coconut_match_temp_18, _coconut_match_temp_24[0], _coconut_sentinel)  #103 (line in Coconut source)
                                        if _coconut_match_temp_25 is not _coconut_sentinel:  #103 (line in Coconut source)
                                            _coconut_match_set_name_l = _coconut_match_temp_25  #103 (line in Coconut source)
                                            _coconut_match_check_0 = True  #103 (line in Coconut source)
                                    if _coconut_match_check_0:  #103 (line in Coconut source)
                                        if _coconut_match_set_name_l is not _coconut_sentinel:  #103 (line in Coconut source)
                                            l = _coconut_match_set_name_l  #103 (line in Coconut source)





                if _coconut_match_check_0:  #103 (line in Coconut source)

                        return _coconut_tail_call_of(Object)(_coconut_frozendict({"Left": toJSON(l)}))  #103 (line in Coconut source)

            if not _coconut_match_check_0:  #104 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Right)):  #104 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
                    if TYPE_CHECKING:  #104 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #104 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_sentinel  #104 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_sentinel  #104 (line in Coconut source)
                        _coconut_match_temp_28 = False  # type: _coconut.bool  #104 (line in Coconut source)
                        r = _coconut_sentinel  #104 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #104 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[0]  #104 (line in Coconut source)
                        _coconut_match_temp_29 = Right  #104 (line in Coconut source)
                        if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, _coconut_match_temp_29)):  #104 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.getattr(_coconut_match_temp_29, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_29)  #104 (line in Coconut source)
                            if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                _coconut_match_check_0 = True  #104 (line in Coconut source)
                    if _coconut_match_check_0:  #104 (line in Coconut source)
                        _coconut_match_check_0 = False  #104 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #104 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #104 (line in Coconut source)
                            if _coconut_match_temp_27:  #104 (line in Coconut source)
                                if TYPE_CHECKING:  #104 (line in Coconut source)
                                    _coconut_match_temp_30 = _coconut_match_temp_26  #104 (line in Coconut source)
                                else:  #104 (line in Coconut source)
                                    _coconut_match_temp_30 = _coconut_tuple_getitem(_coconut_match_temp_26, _coconut_all_fields)  #104 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_30) >= 1:  #104 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_30[0]  #104 (line in Coconut source)
                                    _coconut_match_temp_31 = (_coconut.len(_coconut_match_temp_30) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_30) <= _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_26, "_coconut_data_defaults", {}) and _coconut_match_temp_30[i] == _coconut.getattr(_coconut_match_temp_26, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_26, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_26, "__match_args__") else _coconut.len(_coconut_match_temp_30) == 1  #104 (line in Coconut source)
                                    if _coconut_match_temp_31:  #104 (line in Coconut source)
                                        _coconut_match_check_0 = True  #104 (line in Coconut source)
                            if _coconut_match_check_0:  #104 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #104 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #104 (line in Coconut source)

                        if not _coconut_match_check_0:  #104 (line in Coconut source)
                            if not _coconut_match_temp_27:  #104 (line in Coconut source)
                                if TYPE_CHECKING:  #104 (line in Coconut source)
                                    assert _coconut.isinstance(_coconut_match_temp_26, Right)  #104 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut_self_match(Right, _coconut_match_temp_26)  #104 (line in Coconut source)
                                else:  #104 (line in Coconut source)
                                    _coconut_match_temp_28 = _coconut_self_match(Right, _coconut_match_temp_26)  #104 (line in Coconut source)
                                _coconut_match_check_0 = True  #104 (line in Coconut source)
                            if _coconut_match_check_0:  #104 (line in Coconut source)
                                _coconut_match_check_0 = False  #104 (line in Coconut source)
                                if not _coconut_match_check_0 and not TYPE_CHECKING:  #104 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_sentinel  #104 (line in Coconut source)
                                    if _coconut_match_temp_28:  #104 (line in Coconut source)
                                        _coconut_match_set_name_r = _coconut_match_temp_26  #104 (line in Coconut source)
                                        _coconut_match_check_0 = True  #104 (line in Coconut source)
                                    if _coconut_match_check_0:  #104 (line in Coconut source)
                                        if _coconut_match_set_name_r is not _coconut_sentinel:  #104 (line in Coconut source)
                                            r = _coconut_match_set_name_r  #104 (line in Coconut source)

                                if not _coconut_match_check_0:  #104 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_sentinel  #104 (line in Coconut source)
                                    if not _coconut_match_temp_28:  #104 (line in Coconut source)
                                        _coconut_match_temp_32 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #104 (line in Coconut source)
                                        if _coconut_type(_coconut_match_temp_32) is not _coconut.tuple:  #104 (line in Coconut source)
                                            raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #104 (line in Coconut source)
                                        if _coconut.len(_coconut_match_temp_32) < 1:  #104 (line in Coconut source)
                                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_32),))  #104 (line in Coconut source)
                                        _coconut_match_temp_33 = _coconut.getattr(_coconut_match_temp_26, _coconut_match_temp_32[0], _coconut_sentinel)  #104 (line in Coconut source)
                                        if _coconut_match_temp_33 is not _coconut_sentinel:  #104 (line in Coconut source)
                                            _coconut_match_set_name_r = _coconut_match_temp_33  #104 (line in Coconut source)
                                            _coconut_match_check_0 = True  #104 (line in Coconut source)
                                    if _coconut_match_check_0:  #104 (line in Coconut source)
                                        if _coconut_match_set_name_r is not _coconut_sentinel:  #104 (line in Coconut source)
                                            r = _coconut_match_set_name_r  #104 (line in Coconut source)





                if _coconut_match_check_0:  #104 (line in Coconut source)

                        return _coconut_tail_call_of(Object)(_coconut_frozendict({"Right": toJSON(r)}))  #104 (line in Coconut source)

            if not _coconut_match_check_0:  #105 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #105 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #105 (line in Coconut source)
                if TYPE_CHECKING:  #105 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #105 (line in Coconut source)
                    x = _coconut_sentinel  #105 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #105 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #105 (line in Coconut source)
                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                        _coconut_match_check_0 = True  #105 (line in Coconut source)
                if _coconut_match_check_0:  #105 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #105 (line in Coconut source)
                        x = _coconut_match_set_name_x  #105 (line in Coconut source)
                if _coconut_match_check_0 and not ((hasattr)(x, "_fields")):  #105 (line in Coconut source)
                    _coconut_match_check_0 = False  #105 (line in Coconut source)

                if _coconut_match_check_0:  #105 (line in Coconut source)

                        if TYPE_CHECKING:  #105 (line in Coconut source)
                            assert (hasattr)(x, "_fields")  #105 (line in Coconut source)
                        return _coconut_tail_call_of(_data_to_json)(x)  #105 (line in Coconut source)

            if not _coconut_match_check_0:  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #106 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #106 (line in Coconut source)
                if TYPE_CHECKING:  #106 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #106 (line in Coconut source)
                    x = _coconut_sentinel  #106 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #106 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_35, _abc.Mapping):  #106 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #106 (line in Coconut source)
                        x = _coconut_match_set_name_x  #106 (line in Coconut source)

                if _coconut_match_check_0:  #106 (line in Coconut source)

                        return _coconut_tail_call_of(_mapping_to_json)(x)  #106 (line in Coconut source)

            if not _coconut_match_check_0:  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #107 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #107 (line in Coconut source)
                if TYPE_CHECKING:  #107 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                    x = _coconut_sentinel  #107 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #107 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_36, (frozenset, set)):  #107 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
                if _coconut_match_check_0:  #107 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #107 (line in Coconut source)
                        x = _coconut_match_set_name_x  #107 (line in Coconut source)

                if _coconut_match_check_0:  #107 (line in Coconut source)

                        return _coconut_tail_call_of(Array)(tuple(map(toJSON, _sorted_if_possible(x))))  #107 (line in Coconut source)

            if not _coconut_match_check_0:  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #108 (line in Coconut source)
                if TYPE_CHECKING:  #108 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                    x = _coconut_sentinel  #108 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_37, _abc.Iterable):  #108 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #108 (line in Coconut source)
                        x = _coconut_match_set_name_x  #108 (line in Coconut source)
                if _coconut_match_check_0 and not (not (isinstance)(x, (bytes, bytearray))):  #108 (line in Coconut source)
                    _coconut_match_check_0 = False  #108 (line in Coconut source)

                if _coconut_match_check_0:  #108 (line in Coconut source)

                        if TYPE_CHECKING:  #108 (line in Coconut source)
                            assert not (isinstance)(x, (bytes, bytearray))  #108 (line in Coconut source)
                        return _coconut_tail_call_of(Array)(tuple(map(toJSON, x)))  #108 (line in Coconut source)

            if not _coconut_match_check_0:  #109 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                    x = _coconut_sentinel  #109 (line in Coconut source)
                if (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_0 = True  #109 (line in Coconut source)
                if _coconut_match_check_0:  #109 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #109 (line in Coconut source)
                        x = _coconut_match_set_name_x  #109 (line in Coconut source)

                if _coconut_match_check_0:  #109 (line in Coconut source)

                        raise TypeError("no ToJSON instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #110 (line in Coconut source)



            if _coconut_match_check_0 is False:  #90 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON:', _coconut_match_args)  #90 (line in Coconut source)
            return None  #90 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #90 (line in Coconut source)



def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #113 (line in Coconut source)
    return sorted(xs) if all(((isinstance)(x, (int, float, str)) for x in xs)) else list(xs)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #113 (line in Coconut source)


def _data_to_json(x: T.Any) -> Value:  #117 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #125 (line in Coconut source)
    _coconut_where_fields_0 = _coconut_frozendict({name: toJSON(getattr(x, name)) for name in x._fields})  #126 (line in Coconut source)


    return (String(type(x).__name__) if _coconut_where_base_0 is not None and _all_nullary(_coconut_where_base_0) else Object(_coconut_frozendict({"tag": String(type(x).__name__)}) | _coconut_where_fields_0) if _coconut_where_base_0 is not None else Object(_coconut_where_fields_0))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_to_json)  #117 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #118 (line in Coconut source)
    if all(((isinstance)(k, (str, int)) and not (isinstance)(k, bool) for k in m)):  #129 (line in Coconut source)
        return _coconut_tail_call_of(Object)(_coconut_frozendict({str(k): toJSON(v) for k, v in m.items()}))  #129 (line in Coconut source)
    return _coconut_tail_call_of(Array)(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items())))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #129 (line in Coconut source)


def _plain(v: Value) -> T.Any:  #136 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #137 (line in Coconut source)
    _coconut_case_match_to_0 = v  #138 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #139 (line in Coconut source)
        items = _coconut_sentinel  #139 (line in Coconut source)
    _coconut_match_temp_39 = Object  #139 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_39)):  #139 (line in Coconut source)
        _coconut_match_temp_40 = _coconut.getattr(_coconut_match_temp_39, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_39)  #139 (line in Coconut source)
        _coconut_case_match_check_0 = True  #139 (line in Coconut source)
    if _coconut_case_match_check_0:  #139 (line in Coconut source)
        _coconut_case_match_check_0 = False  #139 (line in Coconut source)
        if not _coconut_case_match_check_0:  #139 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut_match_temp_40:  #139 (line in Coconut source)
                if TYPE_CHECKING:  #139 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_0, Object)  #139 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_case_match_to_0  #139 (line in Coconut source)
                else:  #139 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #139 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_41) >= 1:  #139 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_41[0]  #139 (line in Coconut source)
                    _coconut_match_temp_42 = (_coconut.len(_coconut_match_temp_41) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_41) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_41[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_41) == 1  #139 (line in Coconut source)
                    if _coconut_match_temp_42:  #139 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_case_match_check_0:  #139 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #139 (line in Coconut source)
                    items = _coconut_match_set_name_items  #139 (line in Coconut source)

        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #139 (line in Coconut source)
            if not _coconut_match_temp_40:  #139 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_self_match(Object, _coconut_case_match_to_0)  #139 (line in Coconut source)
                _coconut_case_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_case_match_check_0:  #139 (line in Coconut source)
                _coconut_case_match_check_0 = False  #139 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #139 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #139 (line in Coconut source)
                    if _coconut_match_temp_43:  #139 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_case_match_to_0  #139 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #139 (line in Coconut source)
                    if _coconut_case_match_check_0:  #139 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #139 (line in Coconut source)
                            items = _coconut_match_set_name_items  #139 (line in Coconut source)

                if not _coconut_case_match_check_0:  #139 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #139 (line in Coconut source)
                    if not _coconut_match_temp_43:  #139 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #139 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_44) is not _coconut.tuple:  #139 (line in Coconut source)
                            raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #139 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_44) < 1:  #139 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_44),))  #139 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_44[0], _coconut_sentinel)  #139 (line in Coconut source)
                        if _coconut_match_temp_45 is not _coconut_sentinel:  #139 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_45  #139 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #139 (line in Coconut source)
                    if _coconut_case_match_check_0:  #139 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #139 (line in Coconut source)
                            items = _coconut_match_set_name_items  #139 (line in Coconut source)




    if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
        return {k: _plain(item) for k, item in items.items()}  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
            elems = _coconut_sentinel  #141 (line in Coconut source)
        _coconut_match_temp_46 = Array  #141 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_46)):  #141 (line in Coconut source)
            _coconut_match_temp_47 = _coconut.getattr(_coconut_match_temp_46, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_46)  #141 (line in Coconut source)
            _coconut_case_match_check_0 = True  #141 (line in Coconut source)
        if _coconut_case_match_check_0:  #141 (line in Coconut source)
            _coconut_case_match_check_0 = False  #141 (line in Coconut source)
            if not _coconut_case_match_check_0:  #141 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #141 (line in Coconut source)
                if _coconut_match_temp_47:  #141 (line in Coconut source)
                    if TYPE_CHECKING:  #141 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, Array)  #141 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_case_match_to_0  #141 (line in Coconut source)
                    else:  #141 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #141 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_48) >= 1:  #141 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_48[0]  #141 (line in Coconut source)
                        _coconut_match_temp_49 = (_coconut.len(_coconut_match_temp_48) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_48) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_48[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_48) == 1  #141 (line in Coconut source)
                        if _coconut_match_temp_49:  #141 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_case_match_check_0:  #141 (line in Coconut source)
                    if _coconut_match_set_name_elems is not _coconut_sentinel:  #141 (line in Coconut source)
                        elems = _coconut_match_set_name_elems  #141 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #141 (line in Coconut source)
                if not _coconut_match_temp_47:  #141 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_self_match(Array, _coconut_case_match_to_0)  #141 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_case_match_check_0:  #141 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #141 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #141 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_sentinel  #141 (line in Coconut source)
                        if _coconut_match_temp_50:  #141 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_case_match_to_0  #141 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                        if _coconut_case_match_check_0:  #141 (line in Coconut source)
                            if _coconut_match_set_name_elems is not _coconut_sentinel:  #141 (line in Coconut source)
                                elems = _coconut_match_set_name_elems  #141 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #141 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_sentinel  #141 (line in Coconut source)
                        if not _coconut_match_temp_50:  #141 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut.getattr(Array, '__match_args__', ())  # type: _coconut.typing.Any  #141 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_51) is not _coconut.tuple:  #141 (line in Coconut source)
                                raise _coconut.TypeError("Array.__match_args__ must be a tuple")  #141 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_51) < 1:  #141 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Array' only supports %s)" % (_coconut.len(_coconut_match_temp_51),))  #141 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_51[0], _coconut_sentinel)  #141 (line in Coconut source)
                            if _coconut_match_temp_52 is not _coconut_sentinel:  #141 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_52  #141 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #141 (line in Coconut source)
                        if _coconut_case_match_check_0:  #141 (line in Coconut source)
                            if _coconut_match_set_name_elems is not _coconut_sentinel:  #141 (line in Coconut source)
                                elems = _coconut_match_set_name_elems  #141 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
            return [_plain(e) for e in elems]  #142 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #143 (line in Coconut source)
        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #143 (line in Coconut source)
            text = _coconut_sentinel  #143 (line in Coconut source)
        _coconut_match_temp_53 = String  #143 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_53)):  #143 (line in Coconut source)
            _coconut_match_temp_54 = _coconut.getattr(_coconut_match_temp_53, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_53)  #143 (line in Coconut source)
            _coconut_case_match_check_0 = True  #143 (line in Coconut source)
        if _coconut_case_match_check_0:  #143 (line in Coconut source)
            _coconut_case_match_check_0 = False  #143 (line in Coconut source)
            if not _coconut_case_match_check_0:  #143 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #143 (line in Coconut source)
                if _coconut_match_temp_54:  #143 (line in Coconut source)
                    if TYPE_CHECKING:  #143 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, String)  #143 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_case_match_to_0  #143 (line in Coconut source)
                    else:  #143 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #143 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_55) >= 1:  #143 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_55[0]  #143 (line in Coconut source)
                        _coconut_match_temp_56 = (_coconut.len(_coconut_match_temp_55) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_55) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_55[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_55) == 1  #143 (line in Coconut source)
                        if _coconut_match_temp_56:  #143 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_case_match_check_0:  #143 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #143 (line in Coconut source)
                        text = _coconut_match_set_name_text  #143 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #143 (line in Coconut source)
                if not _coconut_match_temp_54:  #143 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_self_match(String, _coconut_case_match_to_0)  #143 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_case_match_check_0:  #143 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #143 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #143 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #143 (line in Coconut source)
                        if _coconut_match_temp_57:  #143 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_case_match_to_0  #143 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #143 (line in Coconut source)
                        if _coconut_case_match_check_0:  #143 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #143 (line in Coconut source)
                                text = _coconut_match_set_name_text  #143 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #143 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #143 (line in Coconut source)
                        if not _coconut_match_temp_57:  #143 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #143 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_58) is not _coconut.tuple:  #143 (line in Coconut source)
                                raise _coconut.TypeError("String.__match_args__ must be a tuple")  #143 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_58) < 1:  #143 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_58),))  #143 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_58[0], _coconut_sentinel)  #143 (line in Coconut source)
                            if _coconut_match_temp_59 is not _coconut_sentinel:  #143 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_59  #143 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #143 (line in Coconut source)
                        if _coconut_case_match_check_0:  #143 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #143 (line in Coconut source)
                                text = _coconut_match_set_name_text  #143 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #143 (line in Coconut source)
            return text  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #145 (line in Coconut source)
            n = _coconut_sentinel  #145 (line in Coconut source)
        _coconut_match_temp_60 = Number  #145 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_60)):  #145 (line in Coconut source)
            _coconut_match_temp_61 = _coconut.getattr(_coconut_match_temp_60, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_60)  #145 (line in Coconut source)
            _coconut_case_match_check_0 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_0:  #145 (line in Coconut source)
            _coconut_case_match_check_0 = False  #145 (line in Coconut source)
            if not _coconut_case_match_check_0:  #145 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #145 (line in Coconut source)
                if _coconut_match_temp_61:  #145 (line in Coconut source)
                    if TYPE_CHECKING:  #145 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, Number)  #145 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_case_match_to_0  #145 (line in Coconut source)
                    else:  #145 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #145 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_62) >= 1:  #145 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_62[0]  #145 (line in Coconut source)
                        _coconut_match_temp_63 = (_coconut.len(_coconut_match_temp_62) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_62) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_62[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_62) == 1  #145 (line in Coconut source)
                        if _coconut_match_temp_63:  #145 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_case_match_check_0:  #145 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #145 (line in Coconut source)
                        n = _coconut_match_set_name_n  #145 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #145 (line in Coconut source)
                if not _coconut_match_temp_61:  #145 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_self_match(Number, _coconut_case_match_to_0)  #145 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_case_match_check_0:  #145 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #145 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #145 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #145 (line in Coconut source)
                        if _coconut_match_temp_64:  #145 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_case_match_to_0  #145 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #145 (line in Coconut source)
                        if _coconut_case_match_check_0:  #145 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #145 (line in Coconut source)
                                n = _coconut_match_set_name_n  #145 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #145 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #145 (line in Coconut source)
                        if not _coconut_match_temp_64:  #145 (line in Coconut source)
                            _coconut_match_temp_65 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #145 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_65) is not _coconut.tuple:  #145 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #145 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_65) < 1:  #145 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_65),))  #145 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_65[0], _coconut_sentinel)  #145 (line in Coconut source)
                            if _coconut_match_temp_66 is not _coconut_sentinel:  #145 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_66  #145 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #145 (line in Coconut source)
                        if _coconut_case_match_check_0:  #145 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #145 (line in Coconut source)
                                n = _coconut_match_set_name_n  #145 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
            return n  #146 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #147 (line in Coconut source)
            b = _coconut_sentinel  #147 (line in Coconut source)
        _coconut_match_temp_67 = Bool  #147 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _coconut_match_temp_67)):  #147 (line in Coconut source)
            _coconut_match_temp_68 = _coconut.getattr(_coconut_match_temp_67, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_67)  #147 (line in Coconut source)
            _coconut_case_match_check_0 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_0:  #147 (line in Coconut source)
            _coconut_case_match_check_0 = False  #147 (line in Coconut source)
            if not _coconut_case_match_check_0:  #147 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #147 (line in Coconut source)
                if _coconut_match_temp_68:  #147 (line in Coconut source)
                    if TYPE_CHECKING:  #147 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_0, Bool)  #147 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_case_match_to_0  #147 (line in Coconut source)
                    else:  #147 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #147 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_69) >= 1:  #147 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_69[0]  #147 (line in Coconut source)
                        _coconut_match_temp_70 = (_coconut.len(_coconut_match_temp_69) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_69) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_69[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_69) == 1  #147 (line in Coconut source)
                        if _coconut_match_temp_70:  #147 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_case_match_check_0:  #147 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #147 (line in Coconut source)
                        b = _coconut_match_set_name_b  #147 (line in Coconut source)

            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #147 (line in Coconut source)
                if not _coconut_match_temp_68:  #147 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_self_match(Bool, _coconut_case_match_to_0)  #147 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_case_match_check_0:  #147 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #147 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #147 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #147 (line in Coconut source)
                        if _coconut_match_temp_71:  #147 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_case_match_to_0  #147 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                        if _coconut_case_match_check_0:  #147 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #147 (line in Coconut source)
                                b = _coconut_match_set_name_b  #147 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #147 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #147 (line in Coconut source)
                        if not _coconut_match_temp_71:  #147 (line in Coconut source)
                            _coconut_match_temp_72 = _coconut.getattr(Bool, '__match_args__', ())  # type: _coconut.typing.Any  #147 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_72) is not _coconut.tuple:  #147 (line in Coconut source)
                                raise _coconut.TypeError("Bool.__match_args__ must be a tuple")  #147 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_72) < 1:  #147 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Bool' only supports %s)" % (_coconut.len(_coconut_match_temp_72),))  #147 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_72[0], _coconut_sentinel)  #147 (line in Coconut source)
                            if _coconut_match_temp_73 is not _coconut_sentinel:  #147 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_73  #147 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #147 (line in Coconut source)
                        if _coconut_case_match_check_0:  #147 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #147 (line in Coconut source)
                                b = _coconut_match_set_name_b  #147 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
            return b  #148 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
        return None  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #136 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _from_plain(x: T.Any) -> Value:  #153 (line in Coconut source)
    """The Value for json.loads's result."""  #154 (line in Coconut source)
    _coconut_case_match_to_1 = x  #155 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #156 (line in Coconut source)
    if TYPE_CHECKING:  #156 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #156 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #156 (line in Coconut source)
        _coconut_case_match_check_1 = True  #156 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #156 (line in Coconut source)
        return _coconut_tail_call_of(Null)()  #157 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #158 (line in Coconut source)
        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #158 (line in Coconut source)
            _coconut_match_temp_74 = False  # type: _coconut.bool  #158 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, bool):  #158 (line in Coconut source)
            _coconut_match_temp_74 = _coconut_self_match(bool, _coconut_case_match_to_1)  #158 (line in Coconut source)
            _coconut_case_match_check_1 = True  #158 (line in Coconut source)
        if _coconut_case_match_check_1:  #158 (line in Coconut source)
            _coconut_case_match_check_1 = False  #158 (line in Coconut source)
            if not _coconut_case_match_check_1:  #158 (line in Coconut source)
                if _coconut_match_temp_74:  #158 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #158 (line in Coconut source)

            if not _coconut_case_match_check_1:  #158 (line in Coconut source)
                if not _coconut_match_temp_74:  #158 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #158 (line in Coconut source)


        if _coconut_case_match_check_1 is True:  #158 (line in Coconut source)
            return _coconut_tail_call_of(Bool)(x)  #159 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #160 (line in Coconut source)
            _coconut_match_temp_75 = False  # type: _coconut.bool  #160 (line in Coconut source)
            _coconut_match_temp_76 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_case_match_check_1 = True  #160 (line in Coconut source)
        if _coconut_case_match_check_1:  #160 (line in Coconut source)
            _coconut_case_match_check_1 = False  #160 (line in Coconut source)
            if not _coconut_case_match_check_1:  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, int):  #160 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_self_match(int, _coconut_case_match_to_1)  #160 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #160 (line in Coconut source)
                if _coconut_case_match_check_1:  #160 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #160 (line in Coconut source)
                    if not _coconut_case_match_check_1:  #160 (line in Coconut source)
                        if _coconut_match_temp_75:  #160 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #160 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #160 (line in Coconut source)
                        if not _coconut_match_temp_75:  #160 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #160 (line in Coconut source)



            if not _coconut_case_match_check_1:  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, float):  #160 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_self_match(float, _coconut_case_match_to_1)  #160 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #160 (line in Coconut source)
                if _coconut_case_match_check_1:  #160 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #160 (line in Coconut source)
                    if not _coconut_case_match_check_1:  #160 (line in Coconut source)
                        if _coconut_match_temp_76:  #160 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #160 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #160 (line in Coconut source)
                        if not _coconut_match_temp_76:  #160 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #160 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #160 (line in Coconut source)
            return _coconut_tail_call_of(Number)(x)  #161 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #162 (line in Coconut source)
            _coconut_match_temp_77 = False  # type: _coconut.bool  #162 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, str):  #162 (line in Coconut source)
            _coconut_match_temp_77 = _coconut_self_match(str, _coconut_case_match_to_1)  #162 (line in Coconut source)
            _coconut_case_match_check_1 = True  #162 (line in Coconut source)
        if _coconut_case_match_check_1:  #162 (line in Coconut source)
            _coconut_case_match_check_1 = False  #162 (line in Coconut source)
            if not _coconut_case_match_check_1:  #162 (line in Coconut source)
                if _coconut_match_temp_77:  #162 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #162 (line in Coconut source)

            if not _coconut_case_match_check_1:  #162 (line in Coconut source)
                if not _coconut_match_temp_77:  #162 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #162 (line in Coconut source)


        if _coconut_case_match_check_1 is True:  #162 (line in Coconut source)
            return _coconut_tail_call_of(String)(x)  #163 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #164 (line in Coconut source)
            _coconut_match_temp_78 = False  # type: _coconut.bool  #164 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, list):  #164 (line in Coconut source)
            _coconut_match_temp_78 = _coconut_self_match(list, _coconut_case_match_to_1)  #164 (line in Coconut source)
            _coconut_case_match_check_1 = True  #164 (line in Coconut source)
        if _coconut_case_match_check_1:  #164 (line in Coconut source)
            _coconut_case_match_check_1 = False  #164 (line in Coconut source)
            if not _coconut_case_match_check_1:  #164 (line in Coconut source)
                if _coconut_match_temp_78:  #164 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #164 (line in Coconut source)

            if not _coconut_case_match_check_1:  #164 (line in Coconut source)
                if not _coconut_match_temp_78:  #164 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #164 (line in Coconut source)


        if _coconut_case_match_check_1 is True:  #164 (line in Coconut source)
            return _coconut_tail_call_of(Array)(tuple(map(_from_plain, x)))  #165 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #166 (line in Coconut source)
        return _coconut_tail_call_of(Object)(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #153 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #170 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(_json.dumps(_plain(toJSON(x)), separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode)("utf-8")  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #170 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #179 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(_json.dumps(_plain(toJSON(x)), indent=indent, ensure_ascii=False, allow_nan=False).encode)("utf-8")  #184 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #179 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #190 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #193 (line in Coconut source)
    __slots__ = ()  #190 (line in Coconut source)
    if TYPE_CHECKING:  #190 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Error], _coconut.typing.Type[Success]], ...]]'  #190 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #190 (line in Coconut source)
    else:  #190 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #190 (line in Coconut source)
_coconut_union_Result.__name__ = _coconut_union_Result.__qualname__ = _coconut_py_str('Result')  #190 (line in Coconut source)
class Error(_coconut_union_Result, _coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.union_variant):  #194 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ('msg',)  #194 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #194 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)

class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("x", 'T.Any')]), _coconut.union_variant):  #195 (line in Coconut source)
    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('x',)  #195 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)



if TYPE_CHECKING:  #190 (line in Coconut source)
    Result = Error | Success  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #190 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #190 (line in Coconut source)
    Result = _coconut_union_Result  #190 (line in Coconut source)

def _type_name(tp: T.Any) -> str:  #198 (line in Coconut source)
    return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #198 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #202 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(tp_name), _coconut_format_1=(expected), _coconut_format_2=(_value_type_name(v))))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #202 (line in Coconut source)


def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #206 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #207 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #209 (line in Coconut source)


    return (Right([r.x for r in _coconut_where_items_1]) if (__coconut_none_coalesce_0__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None else __coconut_none_coalesce_0__)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #206 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #212 (line in Coconut source)
# prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #214 (line in Coconut source)
        return _coconut_tail_call_of(Left)(path + _path_sep(result.x))  #214 (line in Coconut source)
    return result  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #212 (line in Coconut source)


def _path_sep(msg: str) -> str:  #217 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #217 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _type_hints(cls: T.Any) -> T.Dict[str, T.Any]:  #221 (line in Coconut source)
    if hasattr(cls, "__annotations__"):  #222 (line in Coconut source)
        return _coconut_tail_call_of(T.get_type_hints)(cls)  #222 (line in Coconut source)
    return {}  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_hints)  #221 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #225 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #227 (line in Coconut source)


    return _coconut_where_origin_0 is Maybe or _coconut_where_origin_0 is Just or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #225 (line in Coconut source)


def _is_value_type(origin: T.Any) -> bool:  #230 (line in Coconut source)
    return origin is Value or (isinstance)(origin, type) and (issubclass)(origin, Value)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_value_type)  #230 (line in Coconut source)


def _is_array_type(origin: T.Any) -> bool:  #234 (line in Coconut source)
    return origin is tuple or origin in _SEQUENCES or origin in _SETS  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array_type)  #234 (line in Coconut source)


def _parse(tp: T.Any, v: Value) -> Either:  #238 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #239 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_0 = type_parts(tp)  #241 (line in Coconut source)


    return _parse_as(_coconut_where_origin_1, _coconut_where_args_0, tp, v)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #238 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def _parse_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, v: Value) -> Either:  #244 (line in Coconut source)
        """_parse, given tp's origin and args."""  #244 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_mark_as_match  #245 (line in Coconut source)
    def _parse_as(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
        """_parse, given tp's origin and args."""  #244 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #244 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #244 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #244 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #244 (line in Coconut source)
        if not _coconut_match_check_1:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #247 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #247 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                origin = _coconut_sentinel  #247 (line in Coconut source)
                v = _coconut_sentinel  #247 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #247 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #247 (line in Coconut source)
                if (_is_value_type)(_coconut_match_temp_79):  #247 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_79  #247 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_80  #247 (line in Coconut source)
                    if not _coconut_match_kwargs:  #247 (line in Coconut source)
                        _coconut_match_check_1 = True  #247 (line in Coconut source)
            if _coconut_match_check_1:  #247 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #247 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #247 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #247 (line in Coconut source)
                    v = _coconut_match_set_name_v  #247 (line in Coconut source)

            if _coconut_match_check_1:  #247 (line in Coconut source)

                    if (isinstance)(v, origin):  #247 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(v)  #247 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(_type_name(origin), origin.__name__, v)  #247 (line in Coconut source)

        if not _coconut_match_check_1:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #250 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #250 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #250 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #250 (line in Coconut source)
                origin = _coconut_sentinel  #250 (line in Coconut source)
                args = _coconut_sentinel  #250 (line in Coconut source)
                v = _coconut_sentinel  #250 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #250 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #250 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #250 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_81  #250 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_82  #250 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_83  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_1 = True  #250 (line in Coconut source)
            if _coconut_match_check_1:  #250 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #250 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #250 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #250 (line in Coconut source)
                    args = _coconut_match_set_name_args  #250 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #250 (line in Coconut source)
                    v = _coconut_match_set_name_v  #250 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(origin, "__parseJSON__")):  #250 (line in Coconut source)
                _coconut_match_check_1 = False  #250 (line in Coconut source)

            if _coconut_match_check_1:  #250 (line in Coconut source)

                    if TYPE_CHECKING:  #250 (line in Coconut source)
                        assert (hasattr)(origin, "__parseJSON__")  #250 (line in Coconut source)
                    return _coconut_tail_call_of(origin.__parseJSON__)(v, *args)  #250 (line in Coconut source)

        if not _coconut_match_check_1:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #251 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #251 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #251 (line in Coconut source)
                origin = _coconut_sentinel  #251 (line in Coconut source)
                v = _coconut_sentinel  #251 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #251 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #251 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_84  #251 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_85  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_1 = True  #251 (line in Coconut source)
            if _coconut_match_check_1:  #251 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #251 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #251 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #251 (line in Coconut source)
                    v = _coconut_match_set_name_v  #251 (line in Coconut source)
            if _coconut_match_check_1 and not (origin is T.Any or origin is object):  #251 (line in Coconut source)
                _coconut_match_check_1 = False  #251 (line in Coconut source)

            if _coconut_match_check_1:  #251 (line in Coconut source)

                    if TYPE_CHECKING:  #251 (line in Coconut source)
                        assert origin is T.Any or origin is object  #251 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(_plain(v))  #251 (line in Coconut source)

        if not _coconut_match_check_1:  #252 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs_store) and ("tp" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[3], Null)):  #252 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #252 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #252 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #252 (line in Coconut source)
                if TYPE_CHECKING:  #252 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #252 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_sentinel  #252 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_sentinel  #252 (line in Coconut source)
                    origin = _coconut_sentinel  #252 (line in Coconut source)
                    tp = _coconut_sentinel  #252 (line in Coconut source)
                if (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #252 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #252 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #252 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[3]  #252 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_88  #252 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_89  #252 (line in Coconut source)
                    _coconut_match_temp_90 = Null  #252 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_86, _coconut_match_temp_90)):  #252 (line in Coconut source)
                        _coconut_match_temp_87 = _coconut.getattr(_coconut_match_temp_90, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_90)  #252 (line in Coconut source)
                        if not _coconut_match_kwargs:  #252 (line in Coconut source)
                            _coconut_match_check_1 = True  #252 (line in Coconut source)
                if _coconut_match_check_1:  #252 (line in Coconut source)
                    _coconut_match_check_1 = False  #252 (line in Coconut source)
                    if not _coconut_match_check_1:  #252 (line in Coconut source)
                        if _coconut_match_temp_87:  #252 (line in Coconut source)
                            if TYPE_CHECKING:  #252 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_86, Null)  #252 (line in Coconut source)
                            _coconut_match_temp_91 = (_coconut_tuple_len(_coconut_match_temp_86) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_86, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_86) <= _coconut.len(_coconut.getattr(_coconut_match_temp_86, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_86, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_86, i) == _coconut.getattr(_coconut_match_temp_86, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_86, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_86, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_86) == 0  #252 (line in Coconut source)
                            if _coconut_match_temp_91:  #252 (line in Coconut source)
                                _coconut_match_check_1 = True  #252 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #252 (line in Coconut source)
                        if not _coconut_match_temp_87:  #252 (line in Coconut source)
                            _coconut_match_temp_92 = _coconut_self_match(Null, _coconut_match_temp_86)  #252 (line in Coconut source)
                            _coconut_match_check_1 = True  #252 (line in Coconut source)
                        if _coconut_match_check_1:  #252 (line in Coconut source)
                            _coconut_match_check_1 = False  #252 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #252 (line in Coconut source)
                                if _coconut_match_temp_92:  #252 (line in Coconut source)
                                    _coconut_match_check_1 = True  #252 (line in Coconut source)

                            if not _coconut_match_check_1:  #252 (line in Coconut source)
                                if not _coconut_match_temp_92:  #252 (line in Coconut source)
                                    _coconut_match_check_1 = True  #252 (line in Coconut source)




                if _coconut_match_check_1:  #252 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #252 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #252 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #252 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #252 (line in Coconut source)
                if _coconut_match_check_1 and not (origin is type(None) or tp is None):  #252 (line in Coconut source)
                    _coconut_match_check_1 = False  #252 (line in Coconut source)

            if _coconut_match_check_1:  #252 (line in Coconut source)

                    if TYPE_CHECKING:  #252 (line in Coconut source)
                        assert origin is type(None) or tp is None  #252 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(None)  #252 (line in Coconut source)

        if not _coconut_match_check_1:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #253 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #253 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #253 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #253 (line in Coconut source)
                origin = _coconut_sentinel  #253 (line in Coconut source)
                tp = _coconut_sentinel  #253 (line in Coconut source)
                v = _coconut_sentinel  #253 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #253 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #253 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #253 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_93  #253 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_94  #253 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_95  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_1 = True  #253 (line in Coconut source)
            if _coconut_match_check_1:  #253 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #253 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #253 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #253 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #253 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #253 (line in Coconut source)
                    v = _coconut_match_set_name_v  #253 (line in Coconut source)
            if _coconut_match_check_1 and not (origin is type(None) or tp is None):  #253 (line in Coconut source)
                _coconut_match_check_1 = False  #253 (line in Coconut source)

            if _coconut_match_check_1:  #253 (line in Coconut source)

                    if TYPE_CHECKING:  #253 (line in Coconut source)
                        assert origin is type(None) or tp is None  #253 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)("()", "Null", v)  #253 (line in Coconut source)

        if not _coconut_match_check_1:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #254 (line in Coconut source)
            if TYPE_CHECKING:  #254 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #254 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_sentinel  #254 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_sentinel  #254 (line in Coconut source)
                b = _coconut_sentinel  #254 (line in Coconut source)
            if _coconut_match_args_len == 4:  #254 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #254 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_args[3]  #254 (line in Coconut source)
                    _coconut_match_temp_98 = Bool  #254 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_96, _coconut_match_temp_98)):  #254 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut.getattr(_coconut_match_temp_98, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_98)  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_1 = True  #254 (line in Coconut source)
            if _coconut_match_check_1:  #254 (line in Coconut source)
                _coconut_match_check_1 = False  #254 (line in Coconut source)
                if not _coconut_match_check_1:  #254 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #254 (line in Coconut source)
                    if _coconut_match_temp_97:  #254 (line in Coconut source)
                        if TYPE_CHECKING:  #254 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_96, Bool)  #254 (line in Coconut source)
                            _coconut_match_temp_99 = _coconut_match_temp_96  #254 (line in Coconut source)
                        else:  #254 (line in Coconut source)
                            _coconut_match_temp_99 = _coconut_tuple_getitem(_coconut_match_temp_96, _coconut_all_fields)  #254 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_99) >= 1:  #254 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_99[0]  #254 (line in Coconut source)
                            _coconut_match_temp_100 = (_coconut.len(_coconut_match_temp_99) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_96, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_99) <= _coconut.len(_coconut.getattr(_coconut_match_temp_96, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_96, "_coconut_data_defaults", {}) and _coconut_match_temp_99[i] == _coconut.getattr(_coconut_match_temp_96, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_96, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_96, "__match_args__") else _coconut.len(_coconut_match_temp_99) == 1  #254 (line in Coconut source)
                            if _coconut_match_temp_100:  #254 (line in Coconut source)
                                _coconut_match_check_1 = True  #254 (line in Coconut source)
                    if _coconut_match_check_1:  #254 (line in Coconut source)
                        if _coconut_match_set_name_b is not _coconut_sentinel:  #254 (line in Coconut source)
                            b = _coconut_match_set_name_b  #254 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #254 (line in Coconut source)
                    if not _coconut_match_temp_97:  #254 (line in Coconut source)
                        _coconut_match_temp_101 = _coconut_self_match(Bool, _coconut_match_temp_96)  #254 (line in Coconut source)
                        _coconut_match_check_1 = True  #254 (line in Coconut source)
                    if _coconut_match_check_1:  #254 (line in Coconut source)
                        _coconut_match_check_1 = False  #254 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #254 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_sentinel  #254 (line in Coconut source)
                            if _coconut_match_temp_101:  #254 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_96  #254 (line in Coconut source)
                                _coconut_match_check_1 = True  #254 (line in Coconut source)
                            if _coconut_match_check_1:  #254 (line in Coconut source)
                                if _coconut_match_set_name_b is not _coconut_sentinel:  #254 (line in Coconut source)
                                    b = _coconut_match_set_name_b  #254 (line in Coconut source)

                        if not _coconut_match_check_1:  #254 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_sentinel  #254 (line in Coconut source)
                            if not _coconut_match_temp_101:  #254 (line in Coconut source)
                                _coconut_match_temp_102 = _coconut.getattr(Bool, '__match_args__', ())  # type: _coconut.typing.Any  #254 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_102) is not _coconut.tuple:  #254 (line in Coconut source)
                                    raise _coconut.TypeError("Bool.__match_args__ must be a tuple")  #254 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_102) < 1:  #254 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Bool' only supports %s)" % (_coconut.len(_coconut_match_temp_102),))  #254 (line in Coconut source)
                                _coconut_match_temp_103 = _coconut.getattr(_coconut_match_temp_96, _coconut_match_temp_102[0], _coconut_sentinel)  #254 (line in Coconut source)
                                if _coconut_match_temp_103 is not _coconut_sentinel:  #254 (line in Coconut source)
                                    _coconut_match_set_name_b = _coconut_match_temp_103  #254 (line in Coconut source)
                                    _coconut_match_check_1 = True  #254 (line in Coconut source)
                            if _coconut_match_check_1:  #254 (line in Coconut source)
                                if _coconut_match_set_name_b is not _coconut_sentinel:  #254 (line in Coconut source)
                                    b = _coconut_match_set_name_b  #254 (line in Coconut source)





            if _coconut_match_check_1:  #254 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(b)  #254 (line in Coconut source)

        if not _coconut_match_check_1:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #255 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #255 (line in Coconut source)
            if TYPE_CHECKING:  #255 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #255 (line in Coconut source)
                v = _coconut_sentinel  #255 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #255 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #255 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_104  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_1 = True  #255 (line in Coconut source)
            if _coconut_match_check_1:  #255 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #255 (line in Coconut source)
                    v = _coconut_match_set_name_v  #255 (line in Coconut source)

            if _coconut_match_check_1:  #255 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("Bool", "Bool", v)  #255 (line in Coconut source)

        if not _coconut_match_check_1:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #256 (line in Coconut source)
            if TYPE_CHECKING:  #256 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #256 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_sentinel  #256 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_sentinel  #256 (line in Coconut source)
                n = _coconut_sentinel  #256 (line in Coconut source)
            if _coconut_match_args_len == 4:  #256 (line in Coconut source)
                if _coconut_match_args[0] == int:  #256 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[3]  #256 (line in Coconut source)
                    _coconut_match_temp_107 = Number  #256 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_105, _coconut_match_temp_107)):  #256 (line in Coconut source)
                        _coconut_match_temp_106 = _coconut.getattr(_coconut_match_temp_107, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_107)  #256 (line in Coconut source)
                        if not _coconut_match_kwargs:  #256 (line in Coconut source)
                            _coconut_match_check_1 = True  #256 (line in Coconut source)
            if _coconut_match_check_1:  #256 (line in Coconut source)
                _coconut_match_check_1 = False  #256 (line in Coconut source)
                if not _coconut_match_check_1:  #256 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_sentinel  #256 (line in Coconut source)
                    if _coconut_match_temp_106:  #256 (line in Coconut source)
                        if TYPE_CHECKING:  #256 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_105, Number)  #256 (line in Coconut source)
                            _coconut_match_temp_108 = _coconut_match_temp_105  #256 (line in Coconut source)
                        else:  #256 (line in Coconut source)
                            _coconut_match_temp_108 = _coconut_tuple_getitem(_coconut_match_temp_105, _coconut_all_fields)  #256 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_108) >= 1:  #256 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_108[0]  #256 (line in Coconut source)
                            _coconut_match_temp_109 = (_coconut.len(_coconut_match_temp_108) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_108) <= _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_105, "_coconut_data_defaults", {}) and _coconut_match_temp_108[i] == _coconut.getattr(_coconut_match_temp_105, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_105, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_105, "__match_args__") else _coconut.len(_coconut_match_temp_108) == 1  #256 (line in Coconut source)
                            if _coconut_match_temp_109:  #256 (line in Coconut source)
                                _coconut_match_check_1 = True  #256 (line in Coconut source)
                    if _coconut_match_check_1:  #256 (line in Coconut source)
                        if _coconut_match_set_name_n is not _coconut_sentinel:  #256 (line in Coconut source)
                            n = _coconut_match_set_name_n  #256 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #256 (line in Coconut source)
                    if not _coconut_match_temp_106:  #256 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_self_match(Number, _coconut_match_temp_105)  #256 (line in Coconut source)
                        _coconut_match_check_1 = True  #256 (line in Coconut source)
                    if _coconut_match_check_1:  #256 (line in Coconut source)
                        _coconut_match_check_1 = False  #256 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #256 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_sentinel  #256 (line in Coconut source)
                            if _coconut_match_temp_110:  #256 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_105  #256 (line in Coconut source)
                                _coconut_match_check_1 = True  #256 (line in Coconut source)
                            if _coconut_match_check_1:  #256 (line in Coconut source)
                                if _coconut_match_set_name_n is not _coconut_sentinel:  #256 (line in Coconut source)
                                    n = _coconut_match_set_name_n  #256 (line in Coconut source)

                        if not _coconut_match_check_1:  #256 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_sentinel  #256 (line in Coconut source)
                            if not _coconut_match_temp_110:  #256 (line in Coconut source)
                                _coconut_match_temp_111 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #256 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_111) is not _coconut.tuple:  #256 (line in Coconut source)
                                    raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #256 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_111) < 1:  #256 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_111),))  #256 (line in Coconut source)
                                _coconut_match_temp_112 = _coconut.getattr(_coconut_match_temp_105, _coconut_match_temp_111[0], _coconut_sentinel)  #256 (line in Coconut source)
                                if _coconut_match_temp_112 is not _coconut_sentinel:  #256 (line in Coconut source)
                                    _coconut_match_set_name_n = _coconut_match_temp_112  #256 (line in Coconut source)
                                    _coconut_match_check_1 = True  #256 (line in Coconut source)
                            if _coconut_match_check_1:  #256 (line in Coconut source)
                                if _coconut_match_set_name_n is not _coconut_sentinel:  #256 (line in Coconut source)
                                    n = _coconut_match_set_name_n  #256 (line in Coconut source)




            if _coconut_match_check_1 and not ((isinstance)(n, int) or n == int(n)):  #256 (line in Coconut source)
                _coconut_match_check_1 = False  #256 (line in Coconut source)

            if _coconut_match_check_1:  #256 (line in Coconut source)

                    if TYPE_CHECKING:  #256 (line in Coconut source)
                        assert (isinstance)(n, int) or n == int(n)  #256 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(int(n))  #256 (line in Coconut source)

        if not _coconut_match_check_1:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #257 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_sentinel  #257 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_sentinel  #257 (line in Coconut source)
                m = _coconut_sentinel  #257 (line in Coconut source)
            if _coconut_match_args_len == 4:  #257 (line in Coconut source)
                if _coconut_match_args[0] == int:  #257 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[3]  #257 (line in Coconut source)
                    _coconut_match_temp_115 = Number  #257 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_113, _coconut_match_temp_115)):  #257 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut.getattr(_coconut_match_temp_115, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_115, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_115)  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_1 = True  #257 (line in Coconut source)
            if _coconut_match_check_1:  #257 (line in Coconut source)
                _coconut_match_check_1 = False  #257 (line in Coconut source)
                if not _coconut_match_check_1:  #257 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_sentinel  #257 (line in Coconut source)
                    if _coconut_match_temp_114:  #257 (line in Coconut source)
                        if TYPE_CHECKING:  #257 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_113, Number)  #257 (line in Coconut source)
                            _coconut_match_temp_116 = _coconut_match_temp_113  #257 (line in Coconut source)
                        else:  #257 (line in Coconut source)
                            _coconut_match_temp_116 = _coconut_tuple_getitem(_coconut_match_temp_113, _coconut_all_fields)  #257 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_116) >= 1:  #257 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_116[0]  #257 (line in Coconut source)
                            _coconut_match_temp_117 = (_coconut.len(_coconut_match_temp_116) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_113, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_116) <= _coconut.len(_coconut.getattr(_coconut_match_temp_113, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_113, "_coconut_data_defaults", {}) and _coconut_match_temp_116[i] == _coconut.getattr(_coconut_match_temp_113, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_113, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_113, "__match_args__") else _coconut.len(_coconut_match_temp_116) == 1  #257 (line in Coconut source)
                            if _coconut_match_temp_117:  #257 (line in Coconut source)
                                _coconut_match_check_1 = True  #257 (line in Coconut source)
                    if _coconut_match_check_1:  #257 (line in Coconut source)
                        if _coconut_match_set_name_m is not _coconut_sentinel:  #257 (line in Coconut source)
                            m = _coconut_match_set_name_m  #257 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #257 (line in Coconut source)
                    if not _coconut_match_temp_114:  #257 (line in Coconut source)
                        _coconut_match_temp_118 = _coconut_self_match(Number, _coconut_match_temp_113)  #257 (line in Coconut source)
                        _coconut_match_check_1 = True  #257 (line in Coconut source)
                    if _coconut_match_check_1:  #257 (line in Coconut source)
                        _coconut_match_check_1 = False  #257 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #257 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_sentinel  #257 (line in Coconut source)
                            if _coconut_match_temp_118:  #257 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_113  #257 (line in Coconut source)
                                _coconut_match_check_1 = True  #257 (line in Coconut source)
                            if _coconut_match_check_1:  #257 (line in Coconut source)
                                if _coconut_match_set_name_m is not _coconut_sentinel:  #257 (line in Coconut source)
                                    m = _coconut_match_set_name_m  #257 (line in Coconut source)

                        if not _coconut_match_check_1:  #257 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_sentinel  #257 (line in Coconut source)
                            if not _coconut_match_temp_118:  #257 (line in Coconut source)
                                _coconut_match_temp_119 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #257 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_119) is not _coconut.tuple:  #257 (line in Coconut source)
                                    raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #257 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_119) < 1:  #257 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_119),))  #257 (line in Coconut source)
                                _coconut_match_temp_120 = _coconut.getattr(_coconut_match_temp_113, _coconut_match_temp_119[0], _coconut_sentinel)  #257 (line in Coconut source)
                                if _coconut_match_temp_120 is not _coconut_sentinel:  #257 (line in Coconut source)
                                    _coconut_match_set_name_m = _coconut_match_temp_120  #257 (line in Coconut source)
                                    _coconut_match_check_1 = True  #257 (line in Coconut source)
                            if _coconut_match_check_1:  #257 (line in Coconut source)
                                if _coconut_match_set_name_m is not _coconut_sentinel:  #257 (line in Coconut source)
                                    m = _coconut_match_set_name_m  #257 (line in Coconut source)





            if _coconut_match_check_1:  #257 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("parsing Int failed, unexpected floating number {_coconut_format_0}".format(_coconut_format_0=(m)))  #257 (line in Coconut source)

        if not _coconut_match_check_1:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #258 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #258 (line in Coconut source)
                v = _coconut_sentinel  #258 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                if _coconut_match_args[0] == int:  #258 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #258 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_121  #258 (line in Coconut source)
                    if not _coconut_match_kwargs:  #258 (line in Coconut source)
                        _coconut_match_check_1 = True  #258 (line in Coconut source)
            if _coconut_match_check_1:  #258 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #258 (line in Coconut source)
                    v = _coconut_match_set_name_v  #258 (line in Coconut source)

            if _coconut_match_check_1:  #258 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("Int", "Number", v)  #258 (line in Coconut source)

        if not _coconut_match_check_1:  #259 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #259 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_sentinel  #259 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_sentinel  #259 (line in Coconut source)
                f = _coconut_sentinel  #259 (line in Coconut source)
            if _coconut_match_args_len == 4:  #259 (line in Coconut source)
                if _coconut_match_args[0] == float:  #259 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_args[3]  #259 (line in Coconut source)
                    _coconut_match_temp_124 = Number  #259 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_122, _coconut_match_temp_124)):  #259 (line in Coconut source)
                        _coconut_match_temp_123 = _coconut.getattr(_coconut_match_temp_124, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_124, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_124)  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_1 = True  #259 (line in Coconut source)
            if _coconut_match_check_1:  #259 (line in Coconut source)
                _coconut_match_check_1 = False  #259 (line in Coconut source)
                if not _coconut_match_check_1:  #259 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #259 (line in Coconut source)
                    if _coconut_match_temp_123:  #259 (line in Coconut source)
                        if TYPE_CHECKING:  #259 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_122, Number)  #259 (line in Coconut source)
                            _coconut_match_temp_125 = _coconut_match_temp_122  #259 (line in Coconut source)
                        else:  #259 (line in Coconut source)
                            _coconut_match_temp_125 = _coconut_tuple_getitem(_coconut_match_temp_122, _coconut_all_fields)  #259 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_125) >= 1:  #259 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_125[0]  #259 (line in Coconut source)
                            _coconut_match_temp_126 = (_coconut.len(_coconut_match_temp_125) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_122, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_125) <= _coconut.len(_coconut.getattr(_coconut_match_temp_122, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_122, "_coconut_data_defaults", {}) and _coconut_match_temp_125[i] == _coconut.getattr(_coconut_match_temp_122, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_122, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_122, "__match_args__") else _coconut.len(_coconut_match_temp_125) == 1  #259 (line in Coconut source)
                            if _coconut_match_temp_126:  #259 (line in Coconut source)
                                _coconut_match_check_1 = True  #259 (line in Coconut source)
                    if _coconut_match_check_1:  #259 (line in Coconut source)
                        if _coconut_match_set_name_f is not _coconut_sentinel:  #259 (line in Coconut source)
                            f = _coconut_match_set_name_f  #259 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #259 (line in Coconut source)
                    if not _coconut_match_temp_123:  #259 (line in Coconut source)
                        _coconut_match_temp_127 = _coconut_self_match(Number, _coconut_match_temp_122)  #259 (line in Coconut source)
                        _coconut_match_check_1 = True  #259 (line in Coconut source)
                    if _coconut_match_check_1:  #259 (line in Coconut source)
                        _coconut_match_check_1 = False  #259 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #259 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_sentinel  #259 (line in Coconut source)
                            if _coconut_match_temp_127:  #259 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_122  #259 (line in Coconut source)
                                _coconut_match_check_1 = True  #259 (line in Coconut source)
                            if _coconut_match_check_1:  #259 (line in Coconut source)
                                if _coconut_match_set_name_f is not _coconut_sentinel:  #259 (line in Coconut source)
                                    f = _coconut_match_set_name_f  #259 (line in Coconut source)

                        if not _coconut_match_check_1:  #259 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_sentinel  #259 (line in Coconut source)
                            if not _coconut_match_temp_127:  #259 (line in Coconut source)
                                _coconut_match_temp_128 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #259 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_128) is not _coconut.tuple:  #259 (line in Coconut source)
                                    raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #259 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_128) < 1:  #259 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_128),))  #259 (line in Coconut source)
                                _coconut_match_temp_129 = _coconut.getattr(_coconut_match_temp_122, _coconut_match_temp_128[0], _coconut_sentinel)  #259 (line in Coconut source)
                                if _coconut_match_temp_129 is not _coconut_sentinel:  #259 (line in Coconut source)
                                    _coconut_match_set_name_f = _coconut_match_temp_129  #259 (line in Coconut source)
                                    _coconut_match_check_1 = True  #259 (line in Coconut source)
                            if _coconut_match_check_1:  #259 (line in Coconut source)
                                if _coconut_match_set_name_f is not _coconut_sentinel:  #259 (line in Coconut source)
                                    f = _coconut_match_set_name_f  #259 (line in Coconut source)





            if _coconut_match_check_1:  #259 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(float(f))  #259 (line in Coconut source)

        if not _coconut_match_check_1:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #260 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #260 (line in Coconut source)
                v = _coconut_sentinel  #260 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                if _coconut_match_args[0] == float:  #260 (line in Coconut source)
                    _coconut_match_temp_130 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #260 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_130  #260 (line in Coconut source)
                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                        _coconut_match_check_1 = True  #260 (line in Coconut source)
            if _coconut_match_check_1:  #260 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #260 (line in Coconut source)
                    v = _coconut_match_set_name_v  #260 (line in Coconut source)

            if _coconut_match_check_1:  #260 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #260 (line in Coconut source)

        if not _coconut_match_check_1:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_sentinel  #261 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_sentinel  #261 (line in Coconut source)
                text = _coconut_sentinel  #261 (line in Coconut source)
            if _coconut_match_args_len == 4:  #261 (line in Coconut source)
                if _coconut_match_args[0] == str:  #261 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_args[3]  #261 (line in Coconut source)
                    _coconut_match_temp_133 = String  #261 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_131, _coconut_match_temp_133)):  #261 (line in Coconut source)
                        _coconut_match_temp_132 = _coconut.getattr(_coconut_match_temp_133, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_133, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_133)  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_1 = True  #261 (line in Coconut source)
            if _coconut_match_check_1:  #261 (line in Coconut source)
                _coconut_match_check_1 = False  #261 (line in Coconut source)
                if not _coconut_match_check_1:  #261 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #261 (line in Coconut source)
                    if _coconut_match_temp_132:  #261 (line in Coconut source)
                        if TYPE_CHECKING:  #261 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_131, String)  #261 (line in Coconut source)
                            _coconut_match_temp_134 = _coconut_match_temp_131  #261 (line in Coconut source)
                        else:  #261 (line in Coconut source)
                            _coconut_match_temp_134 = _coconut_tuple_getitem(_coconut_match_temp_131, _coconut_all_fields)  #261 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_134) >= 1:  #261 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_134[0]  #261 (line in Coconut source)
                            _coconut_match_temp_135 = (_coconut.len(_coconut_match_temp_134) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_131, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_134) <= _coconut.len(_coconut.getattr(_coconut_match_temp_131, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_131, "_coconut_data_defaults", {}) and _coconut_match_temp_134[i] == _coconut.getattr(_coconut_match_temp_131, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_131, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_131, "__match_args__") else _coconut.len(_coconut_match_temp_134) == 1  #261 (line in Coconut source)
                            if _coconut_match_temp_135:  #261 (line in Coconut source)
                                _coconut_match_check_1 = True  #261 (line in Coconut source)
                    if _coconut_match_check_1:  #261 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #261 (line in Coconut source)
                            text = _coconut_match_set_name_text  #261 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #261 (line in Coconut source)
                    if not _coconut_match_temp_132:  #261 (line in Coconut source)
                        _coconut_match_temp_136 = _coconut_self_match(String, _coconut_match_temp_131)  #261 (line in Coconut source)
                        _coconut_match_check_1 = True  #261 (line in Coconut source)
                    if _coconut_match_check_1:  #261 (line in Coconut source)
                        _coconut_match_check_1 = False  #261 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #261 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_sentinel  #261 (line in Coconut source)
                            if _coconut_match_temp_136:  #261 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_131  #261 (line in Coconut source)
                                _coconut_match_check_1 = True  #261 (line in Coconut source)
                            if _coconut_match_check_1:  #261 (line in Coconut source)
                                if _coconut_match_set_name_text is not _coconut_sentinel:  #261 (line in Coconut source)
                                    text = _coconut_match_set_name_text  #261 (line in Coconut source)

                        if not _coconut_match_check_1:  #261 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_sentinel  #261 (line in Coconut source)
                            if not _coconut_match_temp_136:  #261 (line in Coconut source)
                                _coconut_match_temp_137 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #261 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_137) is not _coconut.tuple:  #261 (line in Coconut source)
                                    raise _coconut.TypeError("String.__match_args__ must be a tuple")  #261 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_137) < 1:  #261 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_137),))  #261 (line in Coconut source)
                                _coconut_match_temp_138 = _coconut.getattr(_coconut_match_temp_131, _coconut_match_temp_137[0], _coconut_sentinel)  #261 (line in Coconut source)
                                if _coconut_match_temp_138 is not _coconut_sentinel:  #261 (line in Coconut source)
                                    _coconut_match_set_name_text = _coconut_match_temp_138  #261 (line in Coconut source)
                                    _coconut_match_check_1 = True  #261 (line in Coconut source)
                            if _coconut_match_check_1:  #261 (line in Coconut source)
                                if _coconut_match_set_name_text is not _coconut_sentinel:  #261 (line in Coconut source)
                                    text = _coconut_match_set_name_text  #261 (line in Coconut source)





            if _coconut_match_check_1:  #261 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(text)  #261 (line in Coconut source)

        if not _coconut_match_check_1:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #262 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #262 (line in Coconut source)
                v = _coconut_sentinel  #262 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                if _coconut_match_args[0] == str:  #262 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #262 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_139  #262 (line in Coconut source)
                    if not _coconut_match_kwargs:  #262 (line in Coconut source)
                        _coconut_match_check_1 = True  #262 (line in Coconut source)
            if _coconut_match_check_1:  #262 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #262 (line in Coconut source)
                    v = _coconut_match_set_name_v  #262 (line in Coconut source)

            if _coconut_match_check_1:  #262 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #262 (line in Coconut source)

        if not _coconut_match_check_1:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #263 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #263 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #263 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #263 (line in Coconut source)
            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #263 (line in Coconut source)
                args = _coconut_sentinel  #263 (line in Coconut source)
                tp = _coconut_sentinel  #263 (line in Coconut source)
                v = _coconut_sentinel  #263 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #263 (line in Coconut source)
                    _coconut_match_temp_140 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #263 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #263 (line in Coconut source)
                    _coconut_match_temp_142 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #263 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_140  #263 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_141  #263 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_142  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_1 = True  #263 (line in Coconut source)
            if _coconut_match_check_1:  #263 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #263 (line in Coconut source)
                    args = _coconut_match_set_name_args  #263 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #263 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #263 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #263 (line in Coconut source)
                    v = _coconut_match_set_name_v  #263 (line in Coconut source)

            if _coconut_match_check_1:  #263 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_union)(tp, args, v)  #263 (line in Coconut source)

        if not _coconut_match_check_1:  #264 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[3], Null)):  #264 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #264 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #264 (line in Coconut source)
                if TYPE_CHECKING:  #264 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #264 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_sentinel  #264 (line in Coconut source)
                    _coconut_match_temp_144 = _coconut_sentinel  #264 (line in Coconut source)
                    origin = _coconut_sentinel  #264 (line in Coconut source)
                if (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #264 (line in Coconut source)
                    _coconut_match_temp_145 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #264 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_args[3]  #264 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_145  #264 (line in Coconut source)
                    _coconut_match_temp_146 = Null  #264 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_143, _coconut_match_temp_146)):  #264 (line in Coconut source)
                        _coconut_match_temp_144 = _coconut.getattr(_coconut_match_temp_146, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_146, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_146)  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_1 = True  #264 (line in Coconut source)
                if _coconut_match_check_1:  #264 (line in Coconut source)
                    _coconut_match_check_1 = False  #264 (line in Coconut source)
                    if not _coconut_match_check_1:  #264 (line in Coconut source)
                        if _coconut_match_temp_144:  #264 (line in Coconut source)
                            if TYPE_CHECKING:  #264 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_143, Null)  #264 (line in Coconut source)
                            _coconut_match_temp_147 = (_coconut_tuple_len(_coconut_match_temp_143) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_143, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_143) <= _coconut.len(_coconut.getattr(_coconut_match_temp_143, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_143, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_143, i) == _coconut.getattr(_coconut_match_temp_143, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_143, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_143, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_143) == 0  #264 (line in Coconut source)
                            if _coconut_match_temp_147:  #264 (line in Coconut source)
                                _coconut_match_check_1 = True  #264 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #264 (line in Coconut source)
                        if not _coconut_match_temp_144:  #264 (line in Coconut source)
                            _coconut_match_temp_148 = _coconut_self_match(Null, _coconut_match_temp_143)  #264 (line in Coconut source)
                            _coconut_match_check_1 = True  #264 (line in Coconut source)
                        if _coconut_match_check_1:  #264 (line in Coconut source)
                            _coconut_match_check_1 = False  #264 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #264 (line in Coconut source)
                                if _coconut_match_temp_148:  #264 (line in Coconut source)
                                    _coconut_match_check_1 = True  #264 (line in Coconut source)

                            if not _coconut_match_check_1:  #264 (line in Coconut source)
                                if not _coconut_match_temp_148:  #264 (line in Coconut source)
                                    _coconut_match_check_1 = True  #264 (line in Coconut source)




                if _coconut_match_check_1:  #264 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #264 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #264 (line in Coconut source)
                if _coconut_match_check_1 and not (origin is Maybe or origin is Just):  #264 (line in Coconut source)
                    _coconut_match_check_1 = False  #264 (line in Coconut source)

            if _coconut_match_check_1:  #264 (line in Coconut source)

                    if TYPE_CHECKING:  #264 (line in Coconut source)
                        assert origin is Maybe or origin is Just  #264 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(nothing)  #264 (line in Coconut source)

        if not _coconut_match_check_1:  #265 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #265 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #265 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #265 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #265 (line in Coconut source)
            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #265 (line in Coconut source)
                origin = _coconut_sentinel  #265 (line in Coconut source)
                args = _coconut_sentinel  #265 (line in Coconut source)
                v = _coconut_sentinel  #265 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #265 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #265 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #265 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #265 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_149  #265 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_150  #265 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_151  #265 (line in Coconut source)
                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                    _coconut_match_check_1 = True  #265 (line in Coconut source)
            if _coconut_match_check_1:  #265 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #265 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #265 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #265 (line in Coconut source)
                    args = _coconut_match_set_name_args  #265 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #265 (line in Coconut source)
                    v = _coconut_match_set_name_v  #265 (line in Coconut source)
            if _coconut_match_check_1 and not (origin is Maybe or origin is Just):  #265 (line in Coconut source)
                _coconut_match_check_1 = False  #265 (line in Coconut source)

            if _coconut_match_check_1:  #265 (line in Coconut source)

                    if TYPE_CHECKING:  #265 (line in Coconut source)
                        assert origin is Maybe or origin is Just  #265 (line in Coconut source)
                    return (fmap)(Just, _parse(args[0] if args else T.Any, v))  #265 (line in Coconut source)

        if not _coconut_match_check_1:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #268 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #268 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_sentinel  #268 (line in Coconut source)
                args = _coconut_sentinel  #268 (line in Coconut source)
                items = _coconut_sentinel  #268 (line in Coconut source)
            if (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #268 (line in Coconut source)
                    _coconut_match_temp_154 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #268 (line in Coconut source)
                    _coconut_match_temp_152 = _coconut_match_args[3]  #268 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_154  #268 (line in Coconut source)
                    _coconut_match_temp_155 = Object  #268 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_152, _coconut_match_temp_155)):  #268 (line in Coconut source)
                        _coconut_match_temp_153 = _coconut.getattr(_coconut_match_temp_155, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_155, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_155)  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_1 = True  #268 (line in Coconut source)
            if _coconut_match_check_1:  #268 (line in Coconut source)
                _coconut_match_check_1 = False  #268 (line in Coconut source)
                if not _coconut_match_check_1:  #268 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #268 (line in Coconut source)
                    if _coconut_match_temp_153:  #268 (line in Coconut source)
                        if TYPE_CHECKING:  #268 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_152, Object)  #268 (line in Coconut source)
                            _coconut_match_temp_156 = _coconut_match_temp_152  #268 (line in Coconut source)
                        else:  #268 (line in Coconut source)
                            _coconut_match_temp_156 = _coconut_tuple_getitem(_coconut_match_temp_152, _coconut_all_fields)  #268 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_156) >= 1:  #268 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_156[0]  #268 (line in Coconut source)
                            _coconut_match_temp_157 = (_coconut.len(_coconut_match_temp_156) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_152, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_156) <= _coconut.len(_coconut.getattr(_coconut_match_temp_152, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_152, "_coconut_data_defaults", {}) and _coconut_match_temp_156[i] == _coconut.getattr(_coconut_match_temp_152, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_152, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_152, "__match_args__") else _coconut.len(_coconut_match_temp_156) == 1  #268 (line in Coconut source)
                            if _coconut_match_temp_157:  #268 (line in Coconut source)
                                _coconut_match_check_1 = True  #268 (line in Coconut source)
                    if _coconut_match_check_1:  #268 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #268 (line in Coconut source)
                            items = _coconut_match_set_name_items  #268 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #268 (line in Coconut source)
                    if not _coconut_match_temp_153:  #268 (line in Coconut source)
                        _coconut_match_temp_158 = _coconut_self_match(Object, _coconut_match_temp_152)  #268 (line in Coconut source)
                        _coconut_match_check_1 = True  #268 (line in Coconut source)
                    if _coconut_match_check_1:  #268 (line in Coconut source)
                        _coconut_match_check_1 = False  #268 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #268 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_sentinel  #268 (line in Coconut source)
                            if _coconut_match_temp_158:  #268 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_152  #268 (line in Coconut source)
                                _coconut_match_check_1 = True  #268 (line in Coconut source)
                            if _coconut_match_check_1:  #268 (line in Coconut source)
                                if _coconut_match_set_name_items is not _coconut_sentinel:  #268 (line in Coconut source)
                                    items = _coconut_match_set_name_items  #268 (line in Coconut source)

                        if not _coconut_match_check_1:  #268 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_sentinel  #268 (line in Coconut source)
                            if not _coconut_match_temp_158:  #268 (line in Coconut source)
                                _coconut_match_temp_159 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #268 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_159) is not _coconut.tuple:  #268 (line in Coconut source)
                                    raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #268 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_159) < 1:  #268 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_159),))  #268 (line in Coconut source)
                                _coconut_match_temp_160 = _coconut.getattr(_coconut_match_temp_152, _coconut_match_temp_159[0], _coconut_sentinel)  #268 (line in Coconut source)
                                if _coconut_match_temp_160 is not _coconut_sentinel:  #268 (line in Coconut source)
                                    _coconut_match_set_name_items = _coconut_match_temp_160  #268 (line in Coconut source)
                                    _coconut_match_check_1 = True  #268 (line in Coconut source)
                            if _coconut_match_check_1:  #268 (line in Coconut source)
                                if _coconut_match_set_name_items is not _coconut_sentinel:  #268 (line in Coconut source)
                                    items = _coconut_match_set_name_items  #268 (line in Coconut source)




            if _coconut_match_check_1:  #268 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #268 (line in Coconut source)
                    args = _coconut_match_set_name_args  #268 (line in Coconut source)
            if _coconut_match_check_1 and not (len(items) == 1 and ("Left" in items or "Right" in items)):  #268 (line in Coconut source)
                _coconut_match_check_1 = False  #268 (line in Coconut source)

            if _coconut_match_check_1:  #268 (line in Coconut source)

                    if TYPE_CHECKING:  #268 (line in Coconut source)
                        assert len(items) == 1 and ("Left" in items or "Right" in items)  #268 (line in Coconut source)
                    return _coconut_tail_call_of(_parse_either)(args, items)  #268 (line in Coconut source)

        if not _coconut_match_check_1:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
            if _coconut_match_args_len == 4:  #271 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #271 (line in Coconut source)
                    if not _coconut_match_kwargs:  #271 (line in Coconut source)
                        _coconut_match_check_1 = True  #271 (line in Coconut source)

            if _coconut_match_check_1:  #271 (line in Coconut source)

                    return _coconut_tail_call_of(Left)('parsing Either failed, expected an object with a single property "Left" or "Right"')  #271 (line in Coconut source)

        if not _coconut_match_check_1:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #274 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #274 (line in Coconut source)
                _coconut_match_temp_161 = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_temp_162 = _coconut_sentinel  #274 (line in Coconut source)
                origin = _coconut_sentinel  #274 (line in Coconut source)
                args = _coconut_sentinel  #274 (line in Coconut source)
                tp = _coconut_sentinel  #274 (line in Coconut source)
                elems = _coconut_sentinel  #274 (line in Coconut source)
            if (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #274 (line in Coconut source)
                _coconut_match_temp_163 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #274 (line in Coconut source)
                _coconut_match_temp_164 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #274 (line in Coconut source)
                _coconut_match_temp_165 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #274 (line in Coconut source)
                _coconut_match_temp_161 = _coconut_match_args[3]  #274 (line in Coconut source)
                if (_is_array_type)(_coconut_match_temp_163):  #274 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_163  #274 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_164  #274 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_165  #274 (line in Coconut source)
                    _coconut_match_temp_166 = Array  #274 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_161, _coconut_match_temp_166)):  #274 (line in Coconut source)
                        _coconut_match_temp_162 = _coconut.getattr(_coconut_match_temp_166, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_166, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_166)  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_1 = True  #274 (line in Coconut source)
            if _coconut_match_check_1:  #274 (line in Coconut source)
                _coconut_match_check_1 = False  #274 (line in Coconut source)
                if not _coconut_match_check_1:  #274 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_sentinel  #274 (line in Coconut source)
                    if _coconut_match_temp_162:  #274 (line in Coconut source)
                        if TYPE_CHECKING:  #274 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_161, Array)  #274 (line in Coconut source)
                            _coconut_match_temp_167 = _coconut_match_temp_161  #274 (line in Coconut source)
                        else:  #274 (line in Coconut source)
                            _coconut_match_temp_167 = _coconut_tuple_getitem(_coconut_match_temp_161, _coconut_all_fields)  #274 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_167) >= 1:  #274 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_167[0]  #274 (line in Coconut source)
                            _coconut_match_temp_168 = (_coconut.len(_coconut_match_temp_167) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_161, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_167) <= _coconut.len(_coconut.getattr(_coconut_match_temp_161, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_161, "_coconut_data_defaults", {}) and _coconut_match_temp_167[i] == _coconut.getattr(_coconut_match_temp_161, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_161, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_161, "__match_args__") else _coconut.len(_coconut_match_temp_167) == 1  #274 (line in Coconut source)
                            if _coconut_match_temp_168:  #274 (line in Coconut source)
                                _coconut_match_check_1 = True  #274 (line in Coconut source)
                    if _coconut_match_check_1:  #274 (line in Coconut source)
                        if _coconut_match_set_name_elems is not _coconut_sentinel:  #274 (line in Coconut source)
                            elems = _coconut_match_set_name_elems  #274 (line in Coconut source)

                if not _coconut_match_check_1 and not TYPE_CHECKING:  #274 (line in Coconut source)
                    if not _coconut_match_temp_162:  #274 (line in Coconut source)
                        _coconut_match_temp_169 = _coconut_self_match(Array, _coconut_match_temp_161)  #274 (line in Coconut source)
                        _coconut_match_check_1 = True  #274 (line in Coconut source)
                    if _coconut_match_check_1:  #274 (line in Coconut source)
                        _coconut_match_check_1 = False  #274 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #274 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_sentinel  #274 (line in Coconut source)
                            if _coconut_match_temp_169:  #274 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_161  #274 (line in Coconut source)
                                _coconut_match_check_1 = True  #274 (line in Coconut source)
                            if _coconut_match_check_1:  #274 (line in Coconut source)
                                if _coconut_match_set_name_elems is not _coconut_sentinel:  #274 (line in Coconut source)
                                    elems = _coconut_match_set_name_elems  #274 (line in Coconut source)

                        if not _coconut_match_check_1:  #274 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_sentinel  #274 (line in Coconut source)
                            if not _coconut_match_temp_169:  #274 (line in Coconut source)
                                _coconut_match_temp_170 = _coconut.getattr(Array, '__match_args__', ())  # type: _coconut.typing.Any  #274 (line in Coconut source)
                                if _coconut_type(_coconut_match_temp_170) is not _coconut.tuple:  #274 (line in Coconut source)
                                    raise _coconut.TypeError("Array.__match_args__ must be a tuple")  #274 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_170) < 1:  #274 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Array' only supports %s)" % (_coconut.len(_coconut_match_temp_170),))  #274 (line in Coconut source)
                                _coconut_match_temp_171 = _coconut.getattr(_coconut_match_temp_161, _coconut_match_temp_170[0], _coconut_sentinel)  #274 (line in Coconut source)
                                if _coconut_match_temp_171 is not _coconut_sentinel:  #274 (line in Coconut source)
                                    _coconut_match_set_name_elems = _coconut_match_temp_171  #274 (line in Coconut source)
                                    _coconut_match_check_1 = True  #274 (line in Coconut source)
                            if _coconut_match_check_1:  #274 (line in Coconut source)
                                if _coconut_match_set_name_elems is not _coconut_sentinel:  #274 (line in Coconut source)
                                    elems = _coconut_match_set_name_elems  #274 (line in Coconut source)




            if _coconut_match_check_1:  #274 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #274 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #274 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #274 (line in Coconut source)
                    args = _coconut_match_set_name_args  #274 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #274 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #274 (line in Coconut source)

            if _coconut_match_check_1:  #274 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #274 (line in Coconut source)

        if not _coconut_match_check_1:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #275 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #275 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #275 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #275 (line in Coconut source)
                origin = _coconut_sentinel  #275 (line in Coconut source)
                tp = _coconut_sentinel  #275 (line in Coconut source)
                v = _coconut_sentinel  #275 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_172 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #275 (line in Coconut source)
                _coconut_match_temp_173 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #275 (line in Coconut source)
                _coconut_match_temp_174 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #275 (line in Coconut source)
                if (_is_array_type)(_coconut_match_temp_172):  #275 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_172  #275 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_173  #275 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_174  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_match_check_1:  #275 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #275 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #275 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #275 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #275 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #275 (line in Coconut source)
                    v = _coconut_match_set_name_v  #275 (line in Coconut source)

            if _coconut_match_check_1:  #275 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #275 (line in Coconut source)

        if not _coconut_match_check_1:  #276 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs_store) and ("args" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[3], Object)):  #276 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #276 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #276 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #276 (line in Coconut source)
                if TYPE_CHECKING:  #276 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut_sentinel  #276 (line in Coconut source)
                    _coconut_match_temp_176 = _coconut_sentinel  #276 (line in Coconut source)
                    origin = _coconut_sentinel  #276 (line in Coconut source)
                    args = _coconut_sentinel  #276 (line in Coconut source)
                    items = _coconut_sentinel  #276 (line in Coconut source)
                if (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                    _coconut_match_temp_177 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #276 (line in Coconut source)
                    _coconut_match_temp_178 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #276 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut_match_args[3]  #276 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_temp_177  #276 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_178  #276 (line in Coconut source)
                    _coconut_match_temp_179 = Object  #276 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_175, _coconut_match_temp_179)):  #276 (line in Coconut source)
                        _coconut_match_temp_176 = _coconut.getattr(_coconut_match_temp_179, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_179, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_179)  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_1 = True  #276 (line in Coconut source)
                if _coconut_match_check_1:  #276 (line in Coconut source)
                    _coconut_match_check_1 = False  #276 (line in Coconut source)
                    if not _coconut_match_check_1:  #276 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #276 (line in Coconut source)
                        if _coconut_match_temp_176:  #276 (line in Coconut source)
                            if TYPE_CHECKING:  #276 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_175, Object)  #276 (line in Coconut source)
                                _coconut_match_temp_180 = _coconut_match_temp_175  #276 (line in Coconut source)
                            else:  #276 (line in Coconut source)
                                _coconut_match_temp_180 = _coconut_tuple_getitem(_coconut_match_temp_175, _coconut_all_fields)  #276 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_180) >= 1:  #276 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_180[0]  #276 (line in Coconut source)
                                _coconut_match_temp_181 = (_coconut.len(_coconut_match_temp_180) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_175, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_180) <= _coconut.len(_coconut.getattr(_coconut_match_temp_175, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_175, "_coconut_data_defaults", {}) and _coconut_match_temp_180[i] == _coconut.getattr(_coconut_match_temp_175, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_175, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_175, "__match_args__") else _coconut.len(_coconut_match_temp_180) == 1  #276 (line in Coconut source)
                                if _coconut_match_temp_181:  #276 (line in Coconut source)
                                    _coconut_match_check_1 = True  #276 (line in Coconut source)
                        if _coconut_match_check_1:  #276 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #276 (line in Coconut source)
                                items = _coconut_match_set_name_items  #276 (line in Coconut source)

                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #276 (line in Coconut source)
                        if not _coconut_match_temp_176:  #276 (line in Coconut source)
                            _coconut_match_temp_182 = _coconut_self_match(Object, _coconut_match_temp_175)  #276 (line in Coconut source)
                            _coconut_match_check_1 = True  #276 (line in Coconut source)
                        if _coconut_match_check_1:  #276 (line in Coconut source)
                            _coconut_match_check_1 = False  #276 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #276 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_sentinel  #276 (line in Coconut source)
                                if _coconut_match_temp_182:  #276 (line in Coconut source)
                                    _coconut_match_set_name_items = _coconut_match_temp_175  #276 (line in Coconut source)
                                    _coconut_match_check_1 = True  #276 (line in Coconut source)
                                if _coconut_match_check_1:  #276 (line in Coconut source)
                                    if _coconut_match_set_name_items is not _coconut_sentinel:  #276 (line in Coconut source)
                                        items = _coconut_match_set_name_items  #276 (line in Coconut source)

                            if not _coconut_match_check_1:  #276 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_sentinel  #276 (line in Coconut source)
                                if not _coconut_match_temp_182:  #276 (line in Coconut source)
                                    _coconut_match_temp_183 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #276 (line in Coconut source)
                                    if _coconut_type(_coconut_match_temp_183) is not _coconut.tuple:  #276 (line in Coconut source)
                                        raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #276 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_183) < 1:  #276 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_183),))  #276 (line in Coconut source)
                                    _coconut_match_temp_184 = _coconut.getattr(_coconut_match_temp_175, _coconut_match_temp_183[0], _coconut_sentinel)  #276 (line in Coconut source)
                                    if _coconut_match_temp_184 is not _coconut_sentinel:  #276 (line in Coconut source)
                                        _coconut_match_set_name_items = _coconut_match_temp_184  #276 (line in Coconut source)
                                        _coconut_match_check_1 = True  #276 (line in Coconut source)
                                if _coconut_match_check_1:  #276 (line in Coconut source)
                                    if _coconut_match_set_name_items is not _coconut_sentinel:  #276 (line in Coconut source)
                                        items = _coconut_match_set_name_items  #276 (line in Coconut source)




                if _coconut_match_check_1:  #276 (line in Coconut source)
                    if _coconut_match_set_name_origin is not _coconut_sentinel:  #276 (line in Coconut source)
                        origin = _coconut_match_set_name_origin  #276 (line in Coconut source)
                    if _coconut_match_set_name_args is not _coconut_sentinel:  #276 (line in Coconut source)
                        args = _coconut_match_set_name_args  #276 (line in Coconut source)
                if _coconut_match_check_1 and not (origin in _MAPPINGS):  #276 (line in Coconut source)
                    _coconut_match_check_1 = False  #276 (line in Coconut source)

            if _coconut_match_check_1:  #276 (line in Coconut source)

                    if TYPE_CHECKING:  #276 (line in Coconut source)
                        assert origin in _MAPPINGS  #276 (line in Coconut source)
                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #276 (line in Coconut source)

        if not _coconut_match_check_1:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #277 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #277 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #277 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                origin = _coconut_sentinel  #277 (line in Coconut source)
                tp = _coconut_sentinel  #277 (line in Coconut source)
                v = _coconut_sentinel  #277 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_185 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #277 (line in Coconut source)
                _coconut_match_temp_186 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #277 (line in Coconut source)
                _coconut_match_temp_187 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #277 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_185  #277 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_186  #277 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_187  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_1 = True  #277 (line in Coconut source)
            if _coconut_match_check_1:  #277 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #277 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #277 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #277 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #277 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #277 (line in Coconut source)
                    v = _coconut_match_set_name_v  #277 (line in Coconut source)
            if _coconut_match_check_1 and not (origin in _MAPPINGS):  #277 (line in Coconut source)
                _coconut_match_check_1 = False  #277 (line in Coconut source)

            if _coconut_match_check_1:  #277 (line in Coconut source)

                    if TYPE_CHECKING:  #277 (line in Coconut source)
                        assert origin in _MAPPINGS  #277 (line in Coconut source)
                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #277 (line in Coconut source)

        if not _coconut_match_check_1:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #278 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #278 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
                origin = _coconut_sentinel  #278 (line in Coconut source)
                v = _coconut_sentinel  #278 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_188 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #278 (line in Coconut source)
                _coconut_match_temp_189 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #278 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_188  #278 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_189  #278 (line in Coconut source)
                if not _coconut_match_kwargs:  #278 (line in Coconut source)
                    _coconut_match_check_1 = True  #278 (line in Coconut source)
            if _coconut_match_check_1:  #278 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #278 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #278 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #278 (line in Coconut source)
                    v = _coconut_match_set_name_v  #278 (line in Coconut source)
            if _coconut_match_check_1 and not ((hasattr)(origin, "_fields")):  #278 (line in Coconut source)
                _coconut_match_check_1 = False  #278 (line in Coconut source)

            if _coconut_match_check_1:  #278 (line in Coconut source)

                    if TYPE_CHECKING:  #278 (line in Coconut source)
                        assert (hasattr)(origin, "_fields")  #278 (line in Coconut source)
                    return _coconut_tail_call_of(_parse_data)(origin, v)  #278 (line in Coconut source)

        if not _coconut_match_check_1:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #279 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #279 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                origin = _coconut_sentinel  #279 (line in Coconut source)
                v = _coconut_sentinel  #279 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_190 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #279 (line in Coconut source)
                _coconut_match_temp_191 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #279 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_190  #279 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_191  #279 (line in Coconut source)
                if not _coconut_match_kwargs:  #279 (line in Coconut source)
                    _coconut_match_check_1 = True  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #279 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #279 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #279 (line in Coconut source)
                    v = _coconut_match_set_name_v  #279 (line in Coconut source)
            if _coconut_match_check_1 and not ((isinstance)(origin, type) and _cases(origin)):  #279 (line in Coconut source)
                _coconut_match_check_1 = False  #279 (line in Coconut source)

            if _coconut_match_check_1:  #279 (line in Coconut source)

                    if TYPE_CHECKING:  #279 (line in Coconut source)
                        assert (isinstance)(origin, type) and _cases(origin)  #279 (line in Coconut source)
                    return _coconut_tail_call_of(_parse_variant)(origin, v)  #279 (line in Coconut source)

        if not _coconut_match_check_1:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #280 (line in Coconut source)
                tp = _coconut_sentinel  #280 (line in Coconut source)
            if (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                _coconut_match_temp_192 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #280 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_192  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_1 = True  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #280 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #280 (line in Coconut source)

            if _coconut_match_check_1:  #280 (line in Coconut source)

                    raise TypeError("no FromJSON instance for " + _type_name(tp))  #281 (line in Coconut source)



        if _coconut_match_check_1 is False:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as:', _coconut_match_args)  #244 (line in Coconut source)




@_coconut_tco  #284 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #284 (line in Coconut source)
    if (__coconut_none_coalesce_1__ := next((r for r in (_parse(a, v) for a in args) if (isinstance)(r, Right)), None)) is None:  #285 (line in Coconut source)
        return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, no alternative matched {_coconut_format_1}".format(_coconut_format_0=(_type_name(tp)), _coconut_format_1=(_value_type_name(v))))  #285 (line in Coconut source)
    return __coconut_none_coalesce_1__  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #284 (line in Coconut source)


def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #290 (line in Coconut source)
    return ((fmap)(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"]))) if "Left" in items else (fmap)(Right, _at('.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"]))))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #290 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #297 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #298 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping)  #299 (line in Coconut source)


if TYPE_CHECKING:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #302 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #302 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    @_coconut_mark_as_match  #303 (line in Coconut source)
    def _parse_array(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #302 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #302 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #302 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #302 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #302 (line in Coconut source)
        if TYPE_CHECKING:  #302 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #302 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #302 (line in Coconut source)
        if not _coconut_match_check_2:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #306 (line in Coconut source)
            _coconut_match_temp_193 = False  #306 (line in Coconut source)
            _coconut_match_set_name_elem_tp = _coconut_sentinel  #306 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #306 (line in Coconut source)
            if TYPE_CHECKING:  #306 (line in Coconut source)
                elem_tp = _coconut_sentinel  #306 (line in Coconut source)
                elems = _coconut_sentinel  #306 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #306 (line in Coconut source)
                    _coconut_match_temp_194 = _coconut_match_args[2]  #306 (line in Coconut source)
                    _coconut_match_temp_195 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #306 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_194, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_194, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_194) == 2) and (_coconut_match_temp_194[1] == Ellipsis):  #306 (line in Coconut source)
                        _coconut_match_temp_193 = _coconut.isinstance(_coconut_match_temp_194, _coconut.str_like_types)  #306 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_194[0]  #306 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_195  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_2 = True  #306 (line in Coconut source)
            if _coconut_match_check_2:  #306 (line in Coconut source)
                if _coconut_match_set_name_elem_tp is not _coconut_sentinel:  #306 (line in Coconut source)
                    elem_tp = _coconut_match_set_name_elem_tp  #306 (line in Coconut source)
                if _coconut_match_set_name_elems is not _coconut_sentinel:  #306 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #306 (line in Coconut source)
            if _coconut_match_check_2 and (_coconut_match_temp_193):  #306 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_array:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #306 (line in Coconut source)

            if _coconut_match_check_2:  #306 (line in Coconut source)

                    return (fmap)(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #306 (line in Coconut source)

        if not _coconut_match_check_2:  #307 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #307 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #307 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #307 (line in Coconut source)
                args = _coconut_sentinel  #307 (line in Coconut source)
                elems = _coconut_sentinel  #307 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #307 (line in Coconut source)
                    _coconut_match_temp_196 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #307 (line in Coconut source)
                    _coconut_match_temp_197 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #307 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_196  #307 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_197  #307 (line in Coconut source)
                    if not _coconut_match_kwargs:  #307 (line in Coconut source)
                        _coconut_match_check_2 = True  #307 (line in Coconut source)
            if _coconut_match_check_2:  #307 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #307 (line in Coconut source)
                    args = _coconut_match_set_name_args  #307 (line in Coconut source)
                if _coconut_match_set_name_elems is not _coconut_sentinel:  #307 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #307 (line in Coconut source)
            if _coconut_match_check_2 and not (args and len(args) != len(elems)):  #307 (line in Coconut source)
                _coconut_match_check_2 = False  #307 (line in Coconut source)

            if _coconut_match_check_2:  #307 (line in Coconut source)

                    if TYPE_CHECKING:  #307 (line in Coconut source)
                        assert args and len(args) != len(elems)  #307 (line in Coconut source)
                    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0}-tuple failed, expected an array of length {_coconut_format_1}, but encountered an array of length {_coconut_format_2}".format(_coconut_format_0=(len(args)), _coconut_format_1=(len(args)), _coconut_format_2=(len(elems))))  #307 (line in Coconut source)

        if not _coconut_match_check_2:  #310 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #310 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #310 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #310 (line in Coconut source)
            if TYPE_CHECKING:  #310 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #310 (line in Coconut source)
                args = _coconut_sentinel  #310 (line in Coconut source)
                elems = _coconut_sentinel  #310 (line in Coconut source)
            if (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #310 (line in Coconut source)
                    _coconut_match_temp_198 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #310 (line in Coconut source)
                    _coconut_match_temp_199 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #310 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_198  #310 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_199  #310 (line in Coconut source)
                    if not _coconut_match_kwargs:  #310 (line in Coconut source)
                        _coconut_match_check_2 = True  #310 (line in Coconut source)
            if _coconut_match_check_2:  #310 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #310 (line in Coconut source)
                    args = _coconut_match_set_name_args  #310 (line in Coconut source)
                if _coconut_match_set_name_elems is not _coconut_sentinel:  #310 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #310 (line in Coconut source)

            if _coconut_match_check_2:  #310 (line in Coconut source)

                    return (fmap)(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #310 (line in Coconut source)

        if not _coconut_match_check_2:  #311 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
            _coconut_match_set_name_origin = _coconut_sentinel  #311 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #311 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #311 (line in Coconut source)
                origin = _coconut_sentinel  #311 (line in Coconut source)
                args = _coconut_sentinel  #311 (line in Coconut source)
                elems = _coconut_sentinel  #311 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_temp_200 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #311 (line in Coconut source)
                _coconut_match_temp_201 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #311 (line in Coconut source)
                _coconut_match_temp_202 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #311 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_200  #311 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_201  #311 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_202  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_2 = True  #311 (line in Coconut source)
            if _coconut_match_check_2:  #311 (line in Coconut source)
                if _coconut_match_set_name_origin is not _coconut_sentinel:  #311 (line in Coconut source)
                    origin = _coconut_match_set_name_origin  #311 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #311 (line in Coconut source)
                    args = _coconut_match_set_name_args  #311 (line in Coconut source)
                if _coconut_match_set_name_elems is not _coconut_sentinel:  #311 (line in Coconut source)
                    elems = _coconut_match_set_name_elems  #311 (line in Coconut source)

            if _coconut_match_check_2:  #311 (line in Coconut source)

                    return (fmap)(origin if origin in (list, frozenset, set) else list if origin in _SEQUENCES else frozenset, _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #311 (line in Coconut source)



        if _coconut_match_check_2 is False:  #302 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array:', _coconut_match_args)  #302 (line in Coconut source)




@_coconut_tco  #316 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #316 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at("[{_coconut_format_0}]".format(_coconut_format_0=(i)), _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #316 (line in Coconut source)


if TYPE_CHECKING:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    def _parse_key(tp: T.Any, key: str) -> Either:  #320 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #320 (line in Coconut source)
else:  #320 (line in Coconut source)
    @_coconut_tco  #320 (line in Coconut source)
    @_coconut_mark_as_match  #321 (line in Coconut source)
    def _parse_key(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #320 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #320 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #320 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #320 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #320 (line in Coconut source)
        if TYPE_CHECKING:  #320 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #320 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #320 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #320 (line in Coconut source)
        if not _coconut_match_check_3:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #322 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #322 (line in Coconut source)
            if TYPE_CHECKING:  #322 (line in Coconut source)
                key = _coconut_sentinel  #322 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                if _coconut_match_args[0] == int:  #322 (line in Coconut source)
                    _coconut_match_temp_203 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #322 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_203  #322 (line in Coconut source)
                    if not _coconut_match_kwargs:  #322 (line in Coconut source)
                        _coconut_match_check_3 = True  #322 (line in Coconut source)
            if _coconut_match_check_3:  #322 (line in Coconut source)
                if _coconut_match_set_name_key is not _coconut_sentinel:  #322 (line in Coconut source)
                    key = _coconut_match_set_name_key  #322 (line in Coconut source)

            if _coconut_match_check_3:  #322 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right, safe_call(int, key))).result_or)(Left("parsing Int failed, could not parse key {_coconut_format_0!r}".format(_coconut_format_0=(key))))  #322 (line in Coconut source)

        if not _coconut_match_check_3:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #327 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #327 (line in Coconut source)
            if TYPE_CHECKING:  #327 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #327 (line in Coconut source)
                key = _coconut_sentinel  #327 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                _coconut_match_temp_204 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #327 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_204  #327 (line in Coconut source)
                if not _coconut_match_kwargs:  #327 (line in Coconut source)
                    _coconut_match_check_3 = True  #327 (line in Coconut source)
            if _coconut_match_check_3:  #327 (line in Coconut source)
                if _coconut_match_set_name_key is not _coconut_sentinel:  #327 (line in Coconut source)
                    key = _coconut_match_set_name_key  #327 (line in Coconut source)

            if _coconut_match_check_3:  #327 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(key)  #327 (line in Coconut source)



        if _coconut_match_check_3 is False:  #320 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_key:', _coconut_match_args)  #320 (line in Coconut source)




def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #330 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #335 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #336 (line in Coconut source)


    return (fmap)(dict, _sequence(((_both)(_parse_key(_coconut_where_key_tp_0, k), _at(".{_coconut_format_0}".format(_coconut_format_0=(k)), _parse(_coconut_where_value_tp_0, item))) for k, item in items.items())))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #330 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #339 (line in Coconut source)
    if (isinstance)(a, Left):  #340 (line in Coconut source)
        return a  #340 (line in Coconut source)
    if (isinstance)(b, Left):  #340 (line in Coconut source)
        return b  #340 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #339 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def _parse_data(cls: T.Any, v: Value) -> Either:  #343 (line in Coconut source)
    """A data type (or a variant of a union) from an Object of its fields."""  #344 (line in Coconut source)
    if not (isinstance)(v, Object):  #345 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #346 (line in Coconut source)
    hints = _type_hints(cls)  #347 (line in Coconut source)
    fields = (_parse_field(cls, hints.get(name, T.Any), v.items, name) for name in cls._fields)  #348 (line in Coconut source)
    return (fmap)(lambda values: cls(*values), _sequence(fields))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #343 (line in Coconut source)


if TYPE_CHECKING:  #352 (line in Coconut source)
    @_coconut_tco  #352 (line in Coconut source)
    def _parse_field(cls: T.Any, tp: T.Any, items: T.Mapping[str, Value], name: str) -> Either:  #352 (line in Coconut source)
        """The field name (of type tp) of a cls, from the items of an Object."""  #352 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #352 (line in Coconut source)
else:  #352 (line in Coconut source)
    @_coconut_tco  #352 (line in Coconut source)
    @_coconut_mark_as_match  #353 (line in Coconut source)
    def _parse_field(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #352 (line in Coconut source)
        """The field name (of type tp) of a cls, from the items of an Object."""  #352 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #352 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #352 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #352 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #352 (line in Coconut source)
        if TYPE_CHECKING:  #352 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #352 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #352 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #352 (line in Coconut source)
        if not _coconut_match_check_4:  #355 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #355 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #355 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #355 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #355 (line in Coconut source)
            if TYPE_CHECKING:  #355 (line in Coconut source)
                tp = _coconut_sentinel  #355 (line in Coconut source)
                items = _coconut_sentinel  #355 (line in Coconut source)
                name = _coconut_sentinel  #355 (line in Coconut source)
            if (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("items" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #355 (line in Coconut source)
                _coconut_match_temp_205 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #355 (line in Coconut source)
                _coconut_match_temp_206 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("items")  #355 (line in Coconut source)
                _coconut_match_temp_207 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #355 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_205  #355 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_206  #355 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_207  #355 (line in Coconut source)
                if not _coconut_match_kwargs:  #355 (line in Coconut source)
                    _coconut_match_check_4 = True  #355 (line in Coconut source)
            if _coconut_match_check_4:  #355 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #355 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #355 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #355 (line in Coconut source)
                    items = _coconut_match_set_name_items  #355 (line in Coconut source)
                if _coconut_match_set_name_name is not _coconut_sentinel:  #355 (line in Coconut source)
                    name = _coconut_match_set_name_name  #355 (line in Coconut source)
            if _coconut_match_check_4 and not (name in items):  #355 (line in Coconut source)
                _coconut_match_check_4 = False  #355 (line in Coconut source)

            if _coconut_match_check_4:  #355 (line in Coconut source)

                    if TYPE_CHECKING:  #355 (line in Coconut source)
                        assert name in items  #355 (line in Coconut source)
                    return _coconut_tail_call_of(_at)(".{_coconut_format_0}".format(_coconut_format_0=(name)), _parse(tp, items[name]))  #355 (line in Coconut source)

        if not _coconut_match_check_4:  #356 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #356 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #356 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #356 (line in Coconut source)
            if TYPE_CHECKING:  #356 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #356 (line in Coconut source)
                tp = _coconut_sentinel  #356 (line in Coconut source)
                name = _coconut_sentinel  #356 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #356 (line in Coconut source)
                _coconut_match_temp_208 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tp")  #356 (line in Coconut source)
                _coconut_match_temp_209 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #356 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_208  #356 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_209  #356 (line in Coconut source)
                if not _coconut_match_kwargs:  #356 (line in Coconut source)
                    _coconut_match_check_4 = True  #356 (line in Coconut source)
            if _coconut_match_check_4:  #356 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #356 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #356 (line in Coconut source)
                if _coconut_match_set_name_name is not _coconut_sentinel:  #356 (line in Coconut source)
                    name = _coconut_match_set_name_name  #356 (line in Coconut source)
            if _coconut_match_check_4 and not (_is_optional(tp)):  #356 (line in Coconut source)
                _coconut_match_check_4 = False  #356 (line in Coconut source)

            if _coconut_match_check_4:  #356 (line in Coconut source)

                    if TYPE_CHECKING:  #356 (line in Coconut source)
                        assert _is_optional(tp)  #356 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(nothing if type_parts(tp)[0] in (Maybe, Just) else None)  #356 (line in Coconut source)

        if not _coconut_match_check_4:  #357 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #357 (line in Coconut source)
            _coconut_match_set_name_cls = _coconut_sentinel  #357 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #357 (line in Coconut source)
            if TYPE_CHECKING:  #357 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #357 (line in Coconut source)
                cls = _coconut_sentinel  #357 (line in Coconut source)
                name = _coconut_sentinel  #357 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("cls" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("name" in _coconut_match_kwargs)):  #357 (line in Coconut source)
                _coconut_match_temp_210 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cls")  #357 (line in Coconut source)
                _coconut_match_temp_211 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("name")  #357 (line in Coconut source)
                _coconut_match_set_name_cls = _coconut_match_temp_210  #357 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_211  #357 (line in Coconut source)
                if not _coconut_match_kwargs:  #357 (line in Coconut source)
                    _coconut_match_check_4 = True  #357 (line in Coconut source)
            if _coconut_match_check_4:  #357 (line in Coconut source)
                if _coconut_match_set_name_cls is not _coconut_sentinel:  #357 (line in Coconut source)
                    cls = _coconut_match_set_name_cls  #357 (line in Coconut source)
                if _coconut_match_set_name_name is not _coconut_sentinel:  #357 (line in Coconut source)
                    name = _coconut_match_set_name_name  #357 (line in Coconut source)

            if _coconut_match_check_4:  #357 (line in Coconut source)

                    return _coconut_tail_call_of(Left)('parsing {_coconut_format_0} failed, key "{_coconut_format_1}" not found'.format(_coconut_format_0=(cls.__name__), _coconut_format_1=(name)))  #357 (line in Coconut source)



        if _coconut_match_check_4 is False:  #352 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_field:', _coconut_match_args)  #352 (line in Coconut source)




@_coconut_tco  #360 (line in Coconut source)
def _parse_variant(base: T.Any, v: Value) -> Either:  #360 (line in Coconut source)
    """A union: from its variant's name, or an Object with a "tag" naming the variant."""  #361 (line in Coconut source)
    cases = {c.__name__: c for c in _cases(base)}  #362 (line in Coconut source)
    _coconut_case_match_to_2 = v  #363 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #364 (line in Coconut source)
    if TYPE_CHECKING:  #364 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #364 (line in Coconut source)
        text = _coconut_sentinel  #364 (line in Coconut source)
    _coconut_match_temp_212 = String  #364 (line in Coconut source)
    if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_212)):  #364 (line in Coconut source)
        _coconut_match_temp_213 = _coconut.getattr(_coconut_match_temp_212, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_212, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_212)  #364 (line in Coconut source)
        _coconut_case_match_check_2 = True  #364 (line in Coconut source)
    if _coconut_case_match_check_2:  #364 (line in Coconut source)
        _coconut_case_match_check_2 = False  #364 (line in Coconut source)
        if not _coconut_case_match_check_2:  #364 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #364 (line in Coconut source)
            if _coconut_match_temp_213:  #364 (line in Coconut source)
                if TYPE_CHECKING:  #364 (line in Coconut source)
                    assert _coconut.isinstance(_coconut_case_match_to_2, String)  #364 (line in Coconut source)
                    _coconut_match_temp_214 = _coconut_case_match_to_2  #364 (line in Coconut source)
                else:  #364 (line in Coconut source)
                    _coconut_match_temp_214 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #364 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_214) >= 1:  #364 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_214[0]  #364 (line in Coconut source)
                    _coconut_match_temp_215 = (_coconut.len(_coconut_match_temp_214) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_214) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_214[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_214) == 1  #364 (line in Coconut source)
                    if _coconut_match_temp_215:  #364 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #364 (line in Coconut source)
            if _coconut_case_match_check_2:  #364 (line in Coconut source)
                if _coconut_match_set_name_text is not _coconut_sentinel:  #364 (line in Coconut source)
                    text = _coconut_match_set_name_text  #364 (line in Coconut source)

        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #364 (line in Coconut source)
            if not _coconut_match_temp_213:  #364 (line in Coconut source)
                _coconut_match_temp_216 = _coconut_self_match(String, _coconut_case_match_to_2)  #364 (line in Coconut source)
                _coconut_case_match_check_2 = True  #364 (line in Coconut source)
            if _coconut_case_match_check_2:  #364 (line in Coconut source)
                _coconut_case_match_check_2 = False  #364 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #364 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #364 (line in Coconut source)
                    if _coconut_match_temp_216:  #364 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_case_match_to_2  #364 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #364 (line in Coconut source)
                    if _coconut_case_match_check_2:  #364 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #364 (line in Coconut source)
                            text = _coconut_match_set_name_text  #364 (line in Coconut source)

                if not _coconut_case_match_check_2:  #364 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #364 (line in Coconut source)
                    if not _coconut_match_temp_216:  #364 (line in Coconut source)
                        _coconut_match_temp_217 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #364 (line in Coconut source)
                        if _coconut_type(_coconut_match_temp_217) is not _coconut.tuple:  #364 (line in Coconut source)
                            raise _coconut.TypeError("String.__match_args__ must be a tuple")  #364 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_217) < 1:  #364 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_217),))  #364 (line in Coconut source)
                        _coconut_match_temp_218 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_217[0], _coconut_sentinel)  #364 (line in Coconut source)
                        if _coconut_match_temp_218 is not _coconut_sentinel:  #364 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_218  #364 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #364 (line in Coconut source)
                    if _coconut_case_match_check_2:  #364 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #364 (line in Coconut source)
                            text = _coconut_match_set_name_text  #364 (line in Coconut source)




    if _coconut_case_match_check_2 and not (_all_nullary(base) and text in cases):  #364 (line in Coconut source)
        _coconut_case_match_check_2 = False  #364 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #364 (line in Coconut source)
        if TYPE_CHECKING:  #364 (line in Coconut source)
            assert _all_nullary(base) and text in cases  #364 (line in Coconut source)
        return _coconut_tail_call_of(Right)(cases[text]())  #365 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #366 (line in Coconut source)
            items = _coconut_sentinel  #366 (line in Coconut source)
        _coconut_match_temp_219 = Object  #366 (line in Coconut source)
        if (TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_2, _coconut_match_temp_219)):  #366 (line in Coconut source)
            _coconut_match_temp_220 = _coconut.getattr(_coconut_match_temp_219, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_219, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_219)  #366 (line in Coconut source)
            _coconut_case_match_check_2 = True  #366 (line in Coconut source)
        if _coconut_case_match_check_2:  #366 (line in Coconut source)
            _coconut_case_match_check_2 = False  #366 (line in Coconut source)
            if not _coconut_case_match_check_2:  #366 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #366 (line in Coconut source)
                if _coconut_match_temp_220:  #366 (line in Coconut source)
                    if TYPE_CHECKING:  #366 (line in Coconut source)
                        assert _coconut.isinstance(_coconut_case_match_to_2, Object)  #366 (line in Coconut source)
                        _coconut_match_temp_221 = _coconut_case_match_to_2  #366 (line in Coconut source)
                    else:  #366 (line in Coconut source)
                        _coconut_match_temp_221 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #366 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_221) >= 1:  #366 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_221[0]  #366 (line in Coconut source)
                        _coconut_match_temp_222 = (_coconut.len(_coconut_match_temp_221) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_221) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_221[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_221) == 1  #366 (line in Coconut source)
                        if _coconut_match_temp_222:  #366 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #366 (line in Coconut source)
                if _coconut_case_match_check_2:  #366 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #366 (line in Coconut source)
                        items = _coconut_match_set_name_items  #366 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #366 (line in Coconut source)
                if not _coconut_match_temp_220:  #366 (line in Coconut source)
                    _coconut_match_temp_223 = _coconut_self_match(Object, _coconut_case_match_to_2)  #366 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #366 (line in Coconut source)
                if _coconut_case_match_check_2:  #366 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #366 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #366 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #366 (line in Coconut source)
                        if _coconut_match_temp_223:  #366 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_case_match_to_2  #366 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #366 (line in Coconut source)
                        if _coconut_case_match_check_2:  #366 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #366 (line in Coconut source)
                                items = _coconut_match_set_name_items  #366 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #366 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #366 (line in Coconut source)
                        if not _coconut_match_temp_223:  #366 (line in Coconut source)
                            _coconut_match_temp_224 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #366 (line in Coconut source)
                            if _coconut_type(_coconut_match_temp_224) is not _coconut.tuple:  #366 (line in Coconut source)
                                raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #366 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_224) < 1:  #366 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_224),))  #366 (line in Coconut source)
                            _coconut_match_temp_225 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_224[0], _coconut_sentinel)  #366 (line in Coconut source)
                            if _coconut_match_temp_225 is not _coconut_sentinel:  #366 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_225  #366 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #366 (line in Coconut source)
                        if _coconut_case_match_check_2:  #366 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #366 (line in Coconut source)
                                items = _coconut_match_set_name_items  #366 (line in Coconut source)




        if _coconut_case_match_check_2 and not ("tag" in items and (isinstance)(items["tag"], String) and items["tag"].text in cases):  #366 (line in Coconut source)
            _coconut_case_match_check_2 = False  #366 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #366 (line in Coconut source)
            if TYPE_CHECKING:  #366 (line in Coconut source)
                assert "tag" in items and (isinstance)(items["tag"], String) and items["tag"].text in cases  #366 (line in Coconut source)
            return _coconut_tail_call_of(_parse_data)(cases[items["tag"].text], v)  #367 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #368 (line in Coconut source)
        pass  #369 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected one of the tags {_coconut_format_1!r}".format(_coconut_format_0=(base.__name__), _coconut_format_1=(sorted(cases))))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #360 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def fromJSON(tp: T.Any, v: Value) -> Result:  #373 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #373 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def parseJSON(tp: T.Any, v: Value) -> Either:  #380 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #380 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def eitherDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Either:  #388 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #391 (line in Coconut source)
    try:  #392 (line in Coconut source)
        plain = _json.loads(s)  #393 (line in Coconut source)
    except ValueError as err:  #394 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $: {_coconut_format_0}".format(_coconut_format_0=(err)))  #395 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_parse(tp, _from_plain(plain)))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #388 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #399 (line in Coconut source)
# aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #401 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #401 (line in Coconut source)
    return result  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #399 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def decode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Maybe:  #404 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #404 (line in Coconut source)


decodeStrict = decode  #411 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #412 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #418 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #418 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #418 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #425 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #425 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #432 (line in Coconut source)
    if (isinstance)(v, kind):  #433 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #433 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(name), _coconut_format_1=(kind.__name__), _coconut_format_2=(_value_type_name(v))))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #432 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #438 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #438 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #445 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #445 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #452 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #455 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #452 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def withScientific(name: str, func: _coconut.typing.Callable[[_coconut.typing.Union[int, float]], Either], v: Value) -> Either:  #459 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #459 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #466 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #466 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def field(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #473 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #477 (line in Coconut source)
    if key in obj:  #478 (line in Coconut source)
        return _coconut_tail_call_of(_at)(".{_coconut_format_0}".format(_coconut_format_0=(key)), _parse(tp, obj[key]))  #478 (line in Coconut source)
    return _coconut_tail_call_of(Left)('key "{_coconut_format_0}" not found'.format(_coconut_format_0=(key)))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #473 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def fieldMaybe(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #481 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #485 (line in Coconut source)
    if key not in obj or (isinstance)(obj[key], Null):  #486 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #486 (line in Coconut source)
    return (fmap)(Just, field(obj, key, tp))  #486 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #481 (line in Coconut source)


def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #492 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #496 (line in Coconut source)
    return (fmap)(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #492 (line in Coconut source)


__all__ = ["Value", "Object", "Array", "String", "Number", "Bool", "Null", "object", "pair", "emptyObject", "emptyArray", "toJSON", "encode", "encodePretty", "Result", "Error", "Success", "fromJSON", "parseJSON", "eitherDecode", "eitherDecodeStrict", "decode", "decodeStrict", "parseEither", "parseMaybe", "withObject", "withArray", "withText", "withScientific", "withBool", "field", "fieldMaybe", "_coconut_op_U2e_U21_U3d"]  #500 (line in Coconut source)
