#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x53cf4d89

# Compiled with Coconut version 3.3.1-post_dev10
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
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.types import nothing  #38 (line in Coconut source)
from prelude.base.types import Either  #38 (line in Coconut source)
from prelude.base.types import Left  #38 (line in Coconut source)
from prelude.base.types import Right  #38 (line in Coconut source)


# Values:


class _coconut_union_Value(_coconut.union_base):  #44 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int
    --  or a float
    """  #49 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'String', 'Number', 'Bool', 'Null')  #44 (line in Coconut source)
_coconut_union_Value.__name__ = _coconut_union_Value.__qualname__ = _coconut_py_str('Value')  #44 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.typing.NamedTuple("Object", [("items", 'T.Mapping[str, T.Any]')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('items',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class Array(_coconut_union_Value, _coconut.typing.NamedTuple("Array", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('elems',)  #51 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class String(_coconut_union_Value, _coconut.typing.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('text',)  #52 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class Number(_coconut_union_Value, _coconut.typing.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float]')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('n',)  #53 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class Bool(_coconut_union_Value, _coconut.typing.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('b',)  #54 (line in Coconut source)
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
        if _coconut.namedtuple_fields_use_overrides: (b,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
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
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)



if TYPE_CHECKING:  #44 (line in Coconut source)
    Value = Object | Array | String | Number | Bool | Null  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    Value = _coconut_union_Value  #44 (line in Coconut source)

def _value_type_name(v: T.Any) -> str:  #58 (line in Coconut source)
    return type(v).__name__ if (isinstance)(v, Value) else "a non-Value"  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #58 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #61 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #66 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(kwargs.items())  #68 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #61 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #71 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #74 (line in Coconut source)
    return (key, toJSON(value))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #71 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
emptyArray: Value = Array(())  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)


# Encoding:


def _variant_base(cls: type) -> _coconut.typing.Optional[type]:  #85 (line in Coconut source)
    """The union that cls is a variant of, if any (the class that lists its variants)."""  #86 (line in Coconut source)
    return next((c for c in cls.__mro__ if "_coconut_union_variants" in c.__dict__), None)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variant_base)  #85 (line in Coconut source)


def _cases(base: type) -> T.List[type]:  #90 (line in Coconut source)
    return [c for c in base.__subclasses__() if hasattr(c, "_fields")]  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cases)  #90 (line in Coconut source)


def _all_nullary(base: type) -> bool:  #94 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #94 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def toJSON(x: T.Any) -> Value:  #98 (line in Coconut source)
    """
    toJSON :: ToJSON a => a -> Value
    """  #101 (line in Coconut source)
    while True:  #98 (line in Coconut source)
        if (isinstance)(x, Value):  #102 (line in Coconut source)
            return x  #103 (line in Coconut source)
        if hasattr(x, "__toJSON__"):  #104 (line in Coconut source)
            return _coconut_tail_call(x.__toJSON__)  #105 (line in Coconut source)
        _coconut_case_match_to_0 = x  #106 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #107 (line in Coconut source)
            _coconut_case_match_check_0 = True  #107 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #107 (line in Coconut source)
            return _coconut_tail_call(Null)  #108 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, bool):  #109 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_self_match(bool, _coconut_case_match_to_0)  # type: _coconut.bool  #109 (line in Coconut source)
                _coconut_case_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_case_match_check_0:  #109 (line in Coconut source)
                _coconut_case_match_check_0 = False  #109 (line in Coconut source)
                if not _coconut_case_match_check_0:  #109 (line in Coconut source)
                    if _coconut_match_temp_0:  #109 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #109 (line in Coconut source)

                if not _coconut_case_match_check_0:  #109 (line in Coconut source)
                    if not _coconut_match_temp_0:  #109 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #109 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple):  #109 (line in Coconut source)
                            raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #109 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_1) < 0:  #109 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_1),))  #109 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #109 (line in Coconut source)


            if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
                return _coconut_tail_call(Bool, x)  #110 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
            _coconut_case_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_case_match_check_0:  #111 (line in Coconut source)
                _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, int):  #111 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_self_match(int, _coconut_case_match_to_0)  # type: _coconut.bool  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                    if _coconut_case_match_check_0:  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                            if _coconut_match_temp_2:  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                            if not _coconut_match_temp_2:  #111 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut.getattr(int, '__match_args__', ())  # type: _coconut.typing.Any  #111 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #111 (line in Coconut source)
                                    raise _coconut.TypeError("int.__match_args__ must be a tuple")  #111 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_3) < 0:  #111 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'int' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)



                if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, float):  #111 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_self_match(float, _coconut_case_match_to_0)  # type: _coconut.bool  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                    if _coconut_case_match_check_0:  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                            if _coconut_match_temp_4:  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                            if not _coconut_match_temp_4:  #111 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut.getattr(float, '__match_args__', ())  # type: _coconut.typing.Any  #111 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #111 (line in Coconut source)
                                    raise _coconut.TypeError("float.__match_args__ must be a tuple")  #111 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_5) < 0:  #111 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'float' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
                return _coconut_tail_call(Number, x)  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, str):  #113 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_self_match(str, _coconut_case_match_to_0)  # type: _coconut.bool  #113 (line in Coconut source)
                _coconut_case_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_case_match_check_0:  #113 (line in Coconut source)
                _coconut_case_match_check_0 = False  #113 (line in Coconut source)
                if not _coconut_case_match_check_0:  #113 (line in Coconut source)
                    if _coconut_match_temp_6:  #113 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #113 (line in Coconut source)

                if not _coconut_case_match_check_0:  #113 (line in Coconut source)
                    if not _coconut_match_temp_6:  #113 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut.getattr(str, '__match_args__', ())  # type: _coconut.typing.Any  #113 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple):  #113 (line in Coconut source)
                            raise _coconut.TypeError("str.__match_args__ must be a tuple")  #113 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_7) < 0:  #113 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'str' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #113 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #113 (line in Coconut source)


            if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
                return _coconut_tail_call(String, x)  #114 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                y = _coconut_sentinel  #115 (line in Coconut source)
            _coconut_match_temp_8 = Just  #115 (line in Coconut source)
            _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #115 (line in Coconut source)
            _coconut_case_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_case_match_check_0:  #115 (line in Coconut source)
                _coconut_case_match_check_0 = False  #115 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #115 (line in Coconut source)
                    if (_coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, Just)):  #115 (line in Coconut source)
                        if TYPE_CHECKING:  #115 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_case_match_to_0  #115 (line in Coconut source)
                        else:  #115 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #115 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_10) >= 1:  #115 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_10[0]  #115 (line in Coconut source)
                            _coconut_match_temp_11 = (_coconut.len(_coconut_match_temp_10) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_10[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_10) == 1  #115 (line in Coconut source)
                            if _coconut_match_temp_11:  #115 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                    if _coconut_case_match_check_0:  #115 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #115 (line in Coconut source)
                            y = _coconut_match_set_name_y  #115 (line in Coconut source)

                if not _coconut_case_match_check_0:  #115 (line in Coconut source)
                    if (not _coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, Just)):  #115 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_self_match(Just, _coconut_case_match_to_0)  # type: _coconut.bool  #115 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                    if _coconut_case_match_check_0:  #115 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #115 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #115 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #115 (line in Coconut source)
                            if _coconut_match_temp_12:  #115 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_case_match_to_0  #115 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                            if _coconut_case_match_check_0:  #115 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #115 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #115 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #115 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #115 (line in Coconut source)
                            if not _coconut_match_temp_12:  #115 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #115 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #115 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #115 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_13) < 1:  #115 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #115 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_13[0], _coconut_sentinel)  #115 (line in Coconut source)
                                if _coconut_match_temp_14 is not _coconut_sentinel:  #115 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_14  #115 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                            if _coconut_case_match_check_0:  #115 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #115 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #115 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #115 (line in Coconut source)
                try:  #116 (line in Coconut source)
                    _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #116 (line in Coconut source)
                except _coconut.NameError:  #116 (line in Coconut source)
                    _coconut_tre_check_0 = False  #116 (line in Coconut source)
                if _coconut_tre_check_0:  #116 (line in Coconut source)
                    (x,) = (y,)  #116 (line in Coconut source)
                    continue  #116 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    return _coconut_tail_call(toJSON, y)  #116 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
            _coconut_case_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_case_match_check_0 and not (x == nothing):  #117 (line in Coconut source)
                _coconut_case_match_check_0 = False  #117 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    assert x == nothing  #117 (line in Coconut source)
                return _coconut_tail_call(Null)  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                l = _coconut_sentinel  #119 (line in Coconut source)
            _coconut_match_temp_15 = Left  #119 (line in Coconut source)
            _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #119 (line in Coconut source)
            _coconut_case_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_case_match_check_0:  #119 (line in Coconut source)
                _coconut_case_match_check_0 = False  #119 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #119 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #119 (line in Coconut source)
                    if (_coconut_match_temp_16) and (_coconut.isinstance(_coconut_case_match_to_0, Left)):  #119 (line in Coconut source)
                        if TYPE_CHECKING:  #119 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_case_match_to_0  #119 (line in Coconut source)
                        else:  #119 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #119 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_17) >= 1:  #119 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_17[0]  #119 (line in Coconut source)
                            _coconut_match_temp_18 = (_coconut.len(_coconut_match_temp_17) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 1  #119 (line in Coconut source)
                            if _coconut_match_temp_18:  #119 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #119 (line in Coconut source)
                    if _coconut_case_match_check_0:  #119 (line in Coconut source)
                        if _coconut_match_set_name_l is not _coconut_sentinel:  #119 (line in Coconut source)
                            l = _coconut_match_set_name_l  #119 (line in Coconut source)

                if not _coconut_case_match_check_0:  #119 (line in Coconut source)
                    if (not _coconut_match_temp_16) and (_coconut.isinstance(_coconut_case_match_to_0, Left)):  #119 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_self_match(Left, _coconut_case_match_to_0)  # type: _coconut.bool  #119 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #119 (line in Coconut source)
                    if _coconut_case_match_check_0:  #119 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #119 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #119 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_sentinel  #119 (line in Coconut source)
                            if _coconut_match_temp_19:  #119 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_case_match_to_0  #119 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #119 (line in Coconut source)
                            if _coconut_case_match_check_0:  #119 (line in Coconut source)
                                if _coconut_match_set_name_l is not _coconut_sentinel:  #119 (line in Coconut source)
                                    l = _coconut_match_set_name_l  #119 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #119 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_sentinel  #119 (line in Coconut source)
                            if not _coconut_match_temp_19:  #119 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #119 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple):  #119 (line in Coconut source)
                                    raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #119 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_20) < 1:  #119 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_20),))  #119 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_20[0], _coconut_sentinel)  #119 (line in Coconut source)
                                if _coconut_match_temp_21 is not _coconut_sentinel:  #119 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_match_temp_21  #119 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #119 (line in Coconut source)
                            if _coconut_case_match_check_0:  #119 (line in Coconut source)
                                if _coconut_match_set_name_l is not _coconut_sentinel:  #119 (line in Coconut source)
                                    l = _coconut_match_set_name_l  #119 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
                return _coconut_tail_call(Object, _coconut_frozendict({"Left": toJSON(l)}))  #120 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                r = _coconut_sentinel  #121 (line in Coconut source)
            _coconut_match_temp_22 = Right  #121 (line in Coconut source)
            _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_22, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_22)  #121 (line in Coconut source)
            _coconut_case_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_case_match_check_0:  #121 (line in Coconut source)
                _coconut_case_match_check_0 = False  #121 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #121 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #121 (line in Coconut source)
                    if (_coconut_match_temp_23) and (_coconut.isinstance(_coconut_case_match_to_0, Right)):  #121 (line in Coconut source)
                        if TYPE_CHECKING:  #121 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_case_match_to_0  #121 (line in Coconut source)
                        else:  #121 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #121 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_24) >= 1:  #121 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_24[0]  #121 (line in Coconut source)
                            _coconut_match_temp_25 = (_coconut.len(_coconut_match_temp_24) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_24) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_24[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_24) == 1  #121 (line in Coconut source)
                            if _coconut_match_temp_25:  #121 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #121 (line in Coconut source)
                    if _coconut_case_match_check_0:  #121 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #121 (line in Coconut source)
                            r = _coconut_match_set_name_r  #121 (line in Coconut source)

                if not _coconut_case_match_check_0:  #121 (line in Coconut source)
                    if (not _coconut_match_temp_23) and (_coconut.isinstance(_coconut_case_match_to_0, Right)):  #121 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_self_match(Right, _coconut_case_match_to_0)  # type: _coconut.bool  #121 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #121 (line in Coconut source)
                    if _coconut_case_match_check_0:  #121 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #121 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #121 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #121 (line in Coconut source)
                            if _coconut_match_temp_26:  #121 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_case_match_to_0  #121 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #121 (line in Coconut source)
                            if _coconut_case_match_check_0:  #121 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #121 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #121 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #121 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #121 (line in Coconut source)
                            if not _coconut_match_temp_26:  #121 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #121 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_27, _coconut.tuple):  #121 (line in Coconut source)
                                    raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #121 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_27) < 1:  #121 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_27),))  #121 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_27[0], _coconut_sentinel)  #121 (line in Coconut source)
                                if _coconut_match_temp_28 is not _coconut_sentinel:  #121 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_28  #121 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #121 (line in Coconut source)
                            if _coconut_case_match_check_0:  #121 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #121 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #121 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
                return _coconut_tail_call(Object, _coconut_frozendict({"Right": toJSON(r)}))  #122 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #123 (line in Coconut source)
            _coconut_case_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_case_match_check_0 and not (hasattr(x, "_fields")):  #123 (line in Coconut source)
                _coconut_case_match_check_0 = False  #123 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #123 (line in Coconut source)
                if TYPE_CHECKING:  #123 (line in Coconut source)
                    assert hasattr(x, "_fields")  #123 (line in Coconut source)
                return _coconut_tail_call(_data_to_json, x)  #124 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
            _coconut_case_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_case_match_check_0 and not ((isinstance)(x, _abc.Mapping)):  #125 (line in Coconut source)
                _coconut_case_match_check_0 = False  #125 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
                if TYPE_CHECKING:  #125 (line in Coconut source)
                    assert (isinstance)(x, _abc.Mapping)  #125 (line in Coconut source)
                return _coconut_tail_call(_mapping_to_json, x)  #126 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #127 (line in Coconut source)
            _coconut_case_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_case_match_check_0 and not ((isinstance)(x, (frozenset, set))):  #127 (line in Coconut source)
                _coconut_case_match_check_0 = False  #127 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #127 (line in Coconut source)
                if TYPE_CHECKING:  #127 (line in Coconut source)
                    assert (isinstance)(x, (frozenset, set))  #127 (line in Coconut source)
                return _coconut_tail_call(Array, tuple(map(toJSON, _sorted_if_possible(x))))  #128 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #129 (line in Coconut source)
            _coconut_case_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_case_match_check_0 and not ((isinstance)(x, _abc.Iterable) and not (isinstance)(x, (bytes, bytearray))):  #129 (line in Coconut source)
                _coconut_case_match_check_0 = False  #129 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #129 (line in Coconut source)
                if TYPE_CHECKING:  #129 (line in Coconut source)
                    assert (isinstance)(x, _abc.Iterable) and not (isinstance)(x, (bytes, bytearray))  #129 (line in Coconut source)
                return _coconut_tail_call(Array, tuple(map(toJSON, x)))  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
            raise TypeError("no ToJSON instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #132 (line in Coconut source)
        return None  #98 (line in Coconut source)

_coconut_recursive_func_0 = toJSON  #98 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toJSON)  #98 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #135 (line in Coconut source)
    return sorted(xs) if all(((isinstance)(x, (int, float, str)) for x in xs)) else list(xs)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #135 (line in Coconut source)


def _data_to_json(x: T.Any) -> Value:  #139 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #147 (line in Coconut source)
    _coconut_where_fields_0 = _coconut_frozendict({name: toJSON(getattr(x, name)) for name in x._fields})  #148 (line in Coconut source)


    return (String(type(x).__name__) if _coconut_where_base_0 is not None and _all_nullary(_coconut_where_base_0) else Object(_coconut_frozendict({"tag": String(type(x).__name__)}) | _coconut_where_fields_0) if _coconut_where_base_0 is not None else Object(_coconut_where_fields_0))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_to_json)  #139 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #140 (line in Coconut source)
    if all(((isinstance)(k, (str, int)) and not (isinstance)(k, bool) for k in m)):  #151 (line in Coconut source)
        return _coconut_tail_call(Object, _coconut_frozendict({str(k): toJSON(v) for k, v in m.items()}))  #151 (line in Coconut source)
    return _coconut_tail_call(Array, tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items())))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #151 (line in Coconut source)


def _plain(v: Value) -> T.Any:  #158 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #159 (line in Coconut source)
    _coconut_case_match_to_1 = v  #160 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #161 (line in Coconut source)
    if TYPE_CHECKING:  #161 (line in Coconut source)
        items = _coconut_sentinel  #161 (line in Coconut source)
    _coconut_match_temp_29 = Object  #161 (line in Coconut source)
    _coconut_match_temp_30 = _coconut.getattr(_coconut_match_temp_29, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_29)  #161 (line in Coconut source)
    _coconut_case_match_check_1 = True  #161 (line in Coconut source)
    if _coconut_case_match_check_1:  #161 (line in Coconut source)
        _coconut_case_match_check_1 = False  #161 (line in Coconut source)
        if not _coconut_case_match_check_1:  #161 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #161 (line in Coconut source)
            if (_coconut_match_temp_30) and (_coconut.isinstance(_coconut_case_match_to_1, Object)):  #161 (line in Coconut source)
                if TYPE_CHECKING:  #161 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_case_match_to_1  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #161 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_31) >= 1:  #161 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_31[0]  #161 (line in Coconut source)
                    _coconut_match_temp_32 = (_coconut.len(_coconut_match_temp_31) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_31) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_31[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_31) == 1  #161 (line in Coconut source)
                    if _coconut_match_temp_32:  #161 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_case_match_check_1:  #161 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #161 (line in Coconut source)
                    items = _coconut_match_set_name_items  #161 (line in Coconut source)

        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #161 (line in Coconut source)
            if (not _coconut_match_temp_30) and (_coconut.isinstance(_coconut_case_match_to_1, Object)):  #161 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_self_match(Object, _coconut_case_match_to_1)  # type: _coconut.bool  #161 (line in Coconut source)
                _coconut_case_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_case_match_check_1:  #161 (line in Coconut source)
                _coconut_case_match_check_1 = False  #161 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #161 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #161 (line in Coconut source)
                    if _coconut_match_temp_33:  #161 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_case_match_to_1  #161 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #161 (line in Coconut source)
                    if _coconut_case_match_check_1:  #161 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #161 (line in Coconut source)
                            items = _coconut_match_set_name_items  #161 (line in Coconut source)

                if not _coconut_case_match_check_1:  #161 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #161 (line in Coconut source)
                    if not _coconut_match_temp_33:  #161 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #161 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_34, _coconut.tuple):  #161 (line in Coconut source)
                            raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #161 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_34) < 1:  #161 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_34),))  #161 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_34[0], _coconut_sentinel)  #161 (line in Coconut source)
                        if _coconut_match_temp_35 is not _coconut_sentinel:  #161 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_35  #161 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #161 (line in Coconut source)
                    if _coconut_case_match_check_1:  #161 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #161 (line in Coconut source)
                            items = _coconut_match_set_name_items  #161 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #161 (line in Coconut source)
        return {k: _plain(item) for k, item in items.items()}  #162 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #163 (line in Coconut source)
        if TYPE_CHECKING:  #163 (line in Coconut source)
            elems = _coconut_sentinel  #163 (line in Coconut source)
        _coconut_match_temp_36 = Array  #163 (line in Coconut source)
        _coconut_match_temp_37 = _coconut.getattr(_coconut_match_temp_36, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_36)  #163 (line in Coconut source)
        _coconut_case_match_check_1 = True  #163 (line in Coconut source)
        if _coconut_case_match_check_1:  #163 (line in Coconut source)
            _coconut_case_match_check_1 = False  #163 (line in Coconut source)
            if not _coconut_case_match_check_1:  #163 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #163 (line in Coconut source)
                if (_coconut_match_temp_37) and (_coconut.isinstance(_coconut_case_match_to_1, Array)):  #163 (line in Coconut source)
                    if TYPE_CHECKING:  #163 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_case_match_to_1  #163 (line in Coconut source)
                    else:  #163 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #163 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_38) >= 1:  #163 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_38[0]  #163 (line in Coconut source)
                        _coconut_match_temp_39 = (_coconut.len(_coconut_match_temp_38) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_38) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_38[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_38) == 1  #163 (line in Coconut source)
                        if _coconut_match_temp_39:  #163 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #163 (line in Coconut source)
                if _coconut_case_match_check_1:  #163 (line in Coconut source)
                    if _coconut_match_set_name_elems is not _coconut_sentinel:  #163 (line in Coconut source)
                        elems = _coconut_match_set_name_elems  #163 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #163 (line in Coconut source)
                if (not _coconut_match_temp_37) and (_coconut.isinstance(_coconut_case_match_to_1, Array)):  #163 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_self_match(Array, _coconut_case_match_to_1)  # type: _coconut.bool  #163 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #163 (line in Coconut source)
                if _coconut_case_match_check_1:  #163 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #163 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #163 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_sentinel  #163 (line in Coconut source)
                        if _coconut_match_temp_40:  #163 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_case_match_to_1  #163 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #163 (line in Coconut source)
                        if _coconut_case_match_check_1:  #163 (line in Coconut source)
                            if _coconut_match_set_name_elems is not _coconut_sentinel:  #163 (line in Coconut source)
                                elems = _coconut_match_set_name_elems  #163 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #163 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_sentinel  #163 (line in Coconut source)
                        if not _coconut_match_temp_40:  #163 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut.getattr(Array, '__match_args__', ())  # type: _coconut.typing.Any  #163 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_41, _coconut.tuple):  #163 (line in Coconut source)
                                raise _coconut.TypeError("Array.__match_args__ must be a tuple")  #163 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_41) < 1:  #163 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Array' only supports %s)" % (_coconut.len(_coconut_match_temp_41),))  #163 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_41[0], _coconut_sentinel)  #163 (line in Coconut source)
                            if _coconut_match_temp_42 is not _coconut_sentinel:  #163 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_42  #163 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #163 (line in Coconut source)
                        if _coconut_case_match_check_1:  #163 (line in Coconut source)
                            if _coconut_match_set_name_elems is not _coconut_sentinel:  #163 (line in Coconut source)
                                elems = _coconut_match_set_name_elems  #163 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #163 (line in Coconut source)
            return [_plain(e) for e in elems]  #164 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #165 (line in Coconut source)
        if TYPE_CHECKING:  #165 (line in Coconut source)
            text = _coconut_sentinel  #165 (line in Coconut source)
        _coconut_match_temp_43 = String  #165 (line in Coconut source)
        _coconut_match_temp_44 = _coconut.getattr(_coconut_match_temp_43, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_43)  #165 (line in Coconut source)
        _coconut_case_match_check_1 = True  #165 (line in Coconut source)
        if _coconut_case_match_check_1:  #165 (line in Coconut source)
            _coconut_case_match_check_1 = False  #165 (line in Coconut source)
            if not _coconut_case_match_check_1:  #165 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #165 (line in Coconut source)
                if (_coconut_match_temp_44) and (_coconut.isinstance(_coconut_case_match_to_1, String)):  #165 (line in Coconut source)
                    if TYPE_CHECKING:  #165 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_case_match_to_1  #165 (line in Coconut source)
                    else:  #165 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #165 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_45) >= 1:  #165 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_45[0]  #165 (line in Coconut source)
                        _coconut_match_temp_46 = (_coconut.len(_coconut_match_temp_45) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_45) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_45[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_45) == 1  #165 (line in Coconut source)
                        if _coconut_match_temp_46:  #165 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #165 (line in Coconut source)
                if _coconut_case_match_check_1:  #165 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #165 (line in Coconut source)
                        text = _coconut_match_set_name_text  #165 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #165 (line in Coconut source)
                if (not _coconut_match_temp_44) and (_coconut.isinstance(_coconut_case_match_to_1, String)):  #165 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_self_match(String, _coconut_case_match_to_1)  # type: _coconut.bool  #165 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #165 (line in Coconut source)
                if _coconut_case_match_check_1:  #165 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #165 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #165 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #165 (line in Coconut source)
                        if _coconut_match_temp_47:  #165 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_case_match_to_1  #165 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #165 (line in Coconut source)
                        if _coconut_case_match_check_1:  #165 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #165 (line in Coconut source)
                                text = _coconut_match_set_name_text  #165 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #165 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #165 (line in Coconut source)
                        if not _coconut_match_temp_47:  #165 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #165 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_48, _coconut.tuple):  #165 (line in Coconut source)
                                raise _coconut.TypeError("String.__match_args__ must be a tuple")  #165 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_48) < 1:  #165 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_48),))  #165 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_48[0], _coconut_sentinel)  #165 (line in Coconut source)
                            if _coconut_match_temp_49 is not _coconut_sentinel:  #165 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_49  #165 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #165 (line in Coconut source)
                        if _coconut_case_match_check_1:  #165 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #165 (line in Coconut source)
                                text = _coconut_match_set_name_text  #165 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #165 (line in Coconut source)
            return text  #166 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #167 (line in Coconut source)
        if TYPE_CHECKING:  #167 (line in Coconut source)
            n = _coconut_sentinel  #167 (line in Coconut source)
        _coconut_match_temp_50 = Number  #167 (line in Coconut source)
        _coconut_match_temp_51 = _coconut.getattr(_coconut_match_temp_50, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_50)  #167 (line in Coconut source)
        _coconut_case_match_check_1 = True  #167 (line in Coconut source)
        if _coconut_case_match_check_1:  #167 (line in Coconut source)
            _coconut_case_match_check_1 = False  #167 (line in Coconut source)
            if not _coconut_case_match_check_1:  #167 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #167 (line in Coconut source)
                if (_coconut_match_temp_51) and (_coconut.isinstance(_coconut_case_match_to_1, Number)):  #167 (line in Coconut source)
                    if TYPE_CHECKING:  #167 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_case_match_to_1  #167 (line in Coconut source)
                    else:  #167 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #167 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_52) >= 1:  #167 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_52[0]  #167 (line in Coconut source)
                        _coconut_match_temp_53 = (_coconut.len(_coconut_match_temp_52) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_52) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_52[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_52) == 1  #167 (line in Coconut source)
                        if _coconut_match_temp_53:  #167 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #167 (line in Coconut source)
                if _coconut_case_match_check_1:  #167 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #167 (line in Coconut source)
                        n = _coconut_match_set_name_n  #167 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #167 (line in Coconut source)
                if (not _coconut_match_temp_51) and (_coconut.isinstance(_coconut_case_match_to_1, Number)):  #167 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_self_match(Number, _coconut_case_match_to_1)  # type: _coconut.bool  #167 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #167 (line in Coconut source)
                if _coconut_case_match_check_1:  #167 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #167 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #167 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #167 (line in Coconut source)
                        if _coconut_match_temp_54:  #167 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_case_match_to_1  #167 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #167 (line in Coconut source)
                        if _coconut_case_match_check_1:  #167 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #167 (line in Coconut source)
                                n = _coconut_match_set_name_n  #167 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #167 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #167 (line in Coconut source)
                        if not _coconut_match_temp_54:  #167 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #167 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_55, _coconut.tuple):  #167 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #167 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_55) < 1:  #167 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_55),))  #167 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_55[0], _coconut_sentinel)  #167 (line in Coconut source)
                            if _coconut_match_temp_56 is not _coconut_sentinel:  #167 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_56  #167 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #167 (line in Coconut source)
                        if _coconut_case_match_check_1:  #167 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #167 (line in Coconut source)
                                n = _coconut_match_set_name_n  #167 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #167 (line in Coconut source)
            return n  #168 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #169 (line in Coconut source)
        if TYPE_CHECKING:  #169 (line in Coconut source)
            b = _coconut_sentinel  #169 (line in Coconut source)
        _coconut_match_temp_57 = Bool  #169 (line in Coconut source)
        _coconut_match_temp_58 = _coconut.getattr(_coconut_match_temp_57, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_57)  #169 (line in Coconut source)
        _coconut_case_match_check_1 = True  #169 (line in Coconut source)
        if _coconut_case_match_check_1:  #169 (line in Coconut source)
            _coconut_case_match_check_1 = False  #169 (line in Coconut source)
            if not _coconut_case_match_check_1:  #169 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #169 (line in Coconut source)
                if (_coconut_match_temp_58) and (_coconut.isinstance(_coconut_case_match_to_1, Bool)):  #169 (line in Coconut source)
                    if TYPE_CHECKING:  #169 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_case_match_to_1  #169 (line in Coconut source)
                    else:  #169 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #169 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_59) >= 1:  #169 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_59[0]  #169 (line in Coconut source)
                        _coconut_match_temp_60 = (_coconut.len(_coconut_match_temp_59) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_59) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_59[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_59) == 1  #169 (line in Coconut source)
                        if _coconut_match_temp_60:  #169 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #169 (line in Coconut source)
                if _coconut_case_match_check_1:  #169 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #169 (line in Coconut source)
                        b = _coconut_match_set_name_b  #169 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #169 (line in Coconut source)
                if (not _coconut_match_temp_58) and (_coconut.isinstance(_coconut_case_match_to_1, Bool)):  #169 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_self_match(Bool, _coconut_case_match_to_1)  # type: _coconut.bool  #169 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #169 (line in Coconut source)
                if _coconut_case_match_check_1:  #169 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #169 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #169 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #169 (line in Coconut source)
                        if _coconut_match_temp_61:  #169 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_case_match_to_1  #169 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #169 (line in Coconut source)
                        if _coconut_case_match_check_1:  #169 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #169 (line in Coconut source)
                                b = _coconut_match_set_name_b  #169 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #169 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #169 (line in Coconut source)
                        if not _coconut_match_temp_61:  #169 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut.getattr(Bool, '__match_args__', ())  # type: _coconut.typing.Any  #169 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_62, _coconut.tuple):  #169 (line in Coconut source)
                                raise _coconut.TypeError("Bool.__match_args__ must be a tuple")  #169 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_62) < 1:  #169 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Bool' only supports %s)" % (_coconut.len(_coconut_match_temp_62),))  #169 (line in Coconut source)
                            _coconut_match_temp_63 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_62[0], _coconut_sentinel)  #169 (line in Coconut source)
                            if _coconut_match_temp_63 is not _coconut_sentinel:  #169 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_63  #169 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #169 (line in Coconut source)
                        if _coconut_case_match_check_1:  #169 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #169 (line in Coconut source)
                                b = _coconut_match_set_name_b  #169 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #169 (line in Coconut source)
            return b  #170 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #171 (line in Coconut source)
        return None  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #158 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _from_plain(x: T.Any) -> Value:  #175 (line in Coconut source)
    """The Value for json.loads's result."""  #176 (line in Coconut source)
    _coconut_case_match_to_2 = x  #177 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #178 (line in Coconut source)
    if _coconut_case_match_to_2 is None:  #178 (line in Coconut source)
        _coconut_case_match_check_2 = True  #178 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #178 (line in Coconut source)
        return _coconut_tail_call(Null)  #179 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #180 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, bool):  #180 (line in Coconut source)
            _coconut_match_temp_64 = _coconut_self_match(bool, _coconut_case_match_to_2)  # type: _coconut.bool  #180 (line in Coconut source)
            _coconut_case_match_check_2 = True  #180 (line in Coconut source)
        if _coconut_case_match_check_2:  #180 (line in Coconut source)
            _coconut_case_match_check_2 = False  #180 (line in Coconut source)
            if not _coconut_case_match_check_2:  #180 (line in Coconut source)
                if _coconut_match_temp_64:  #180 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #180 (line in Coconut source)

            if not _coconut_case_match_check_2:  #180 (line in Coconut source)
                if not _coconut_match_temp_64:  #180 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #180 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_65, _coconut.tuple):  #180 (line in Coconut source)
                        raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #180 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_65) < 0:  #180 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_65),))  #180 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #180 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #180 (line in Coconut source)
            return _coconut_tail_call(Bool, x)  #181 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #182 (line in Coconut source)
        _coconut_case_match_check_2 = True  #182 (line in Coconut source)
        if _coconut_case_match_check_2:  #182 (line in Coconut source)
            _coconut_case_match_check_2 = False  #182 (line in Coconut source)
            if not _coconut_case_match_check_2:  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, int):  #182 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_self_match(int, _coconut_case_match_to_2)  # type: _coconut.bool  #182 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #182 (line in Coconut source)
                if _coconut_case_match_check_2:  #182 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #182 (line in Coconut source)
                    if not _coconut_case_match_check_2:  #182 (line in Coconut source)
                        if _coconut_match_temp_66:  #182 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #182 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #182 (line in Coconut source)
                        if not _coconut_match_temp_66:  #182 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut.getattr(int, '__match_args__', ())  # type: _coconut.typing.Any  #182 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_67, _coconut.tuple):  #182 (line in Coconut source)
                                raise _coconut.TypeError("int.__match_args__ must be a tuple")  #182 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_67) < 0:  #182 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'int' only supports %s)" % (_coconut.len(_coconut_match_temp_67),))  #182 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #182 (line in Coconut source)



            if not _coconut_case_match_check_2:  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, float):  #182 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_self_match(float, _coconut_case_match_to_2)  # type: _coconut.bool  #182 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #182 (line in Coconut source)
                if _coconut_case_match_check_2:  #182 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #182 (line in Coconut source)
                    if not _coconut_case_match_check_2:  #182 (line in Coconut source)
                        if _coconut_match_temp_68:  #182 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #182 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #182 (line in Coconut source)
                        if not _coconut_match_temp_68:  #182 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut.getattr(float, '__match_args__', ())  # type: _coconut.typing.Any  #182 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_69, _coconut.tuple):  #182 (line in Coconut source)
                                raise _coconut.TypeError("float.__match_args__ must be a tuple")  #182 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_69) < 0:  #182 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'float' only supports %s)" % (_coconut.len(_coconut_match_temp_69),))  #182 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #182 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #182 (line in Coconut source)
            return _coconut_tail_call(Number, x)  #183 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #184 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, str):  #184 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_self_match(str, _coconut_case_match_to_2)  # type: _coconut.bool  #184 (line in Coconut source)
            _coconut_case_match_check_2 = True  #184 (line in Coconut source)
        if _coconut_case_match_check_2:  #184 (line in Coconut source)
            _coconut_case_match_check_2 = False  #184 (line in Coconut source)
            if not _coconut_case_match_check_2:  #184 (line in Coconut source)
                if _coconut_match_temp_70:  #184 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #184 (line in Coconut source)

            if not _coconut_case_match_check_2:  #184 (line in Coconut source)
                if not _coconut_match_temp_70:  #184 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut.getattr(str, '__match_args__', ())  # type: _coconut.typing.Any  #184 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_71, _coconut.tuple):  #184 (line in Coconut source)
                        raise _coconut.TypeError("str.__match_args__ must be a tuple")  #184 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_71) < 0:  #184 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'str' only supports %s)" % (_coconut.len(_coconut_match_temp_71),))  #184 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #184 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #184 (line in Coconut source)
            return _coconut_tail_call(String, x)  #185 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #186 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, list):  #186 (line in Coconut source)
            _coconut_match_temp_72 = _coconut_self_match(list, _coconut_case_match_to_2)  # type: _coconut.bool  #186 (line in Coconut source)
            _coconut_case_match_check_2 = True  #186 (line in Coconut source)
        if _coconut_case_match_check_2:  #186 (line in Coconut source)
            _coconut_case_match_check_2 = False  #186 (line in Coconut source)
            if not _coconut_case_match_check_2:  #186 (line in Coconut source)
                if _coconut_match_temp_72:  #186 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #186 (line in Coconut source)

            if not _coconut_case_match_check_2:  #186 (line in Coconut source)
                if not _coconut_match_temp_72:  #186 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut.getattr(list, '__match_args__', ())  # type: _coconut.typing.Any  #186 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_73, _coconut.tuple):  #186 (line in Coconut source)
                        raise _coconut.TypeError("list.__match_args__ must be a tuple")  #186 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_73) < 0:  #186 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'list' only supports %s)" % (_coconut.len(_coconut_match_temp_73),))  #186 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #186 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #186 (line in Coconut source)
            return _coconut_tail_call(Array, tuple(map(_from_plain, x)))  #187 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #188 (line in Coconut source)
        return _coconut_tail_call(Object, _coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #175 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #192 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #197 (line in Coconut source)
    return _coconut_tail_call(_json.dumps(_plain(toJSON(x)), separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode, "utf-8")  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #192 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #201 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #205 (line in Coconut source)
    return _coconut_tail_call(_json.dumps(_plain(toJSON(x)), indent=indent, ensure_ascii=False, allow_nan=False).encode, "utf-8")  #206 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #201 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #212 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #215 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #212 (line in Coconut source)
_coconut_union_Result.__name__ = _coconut_union_Result.__qualname__ = _coconut_py_str('Result')  #212 (line in Coconut source)
class Error(_coconut_union_Result, _coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.union_variant):  #216 (line in Coconut source)
    __slots__ = ()  #216 (line in Coconut source)
    _coconut_is_data = True  #216 (line in Coconut source)
    __match_args__ = ('msg',)  #216 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #216 (line in Coconut source)
    def __eq__(self, other):  #216 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #216 (line in Coconut source)
    def __hash__(self):  #216 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #216 (line in Coconut source)
    if not TYPE_CHECKING:  #216 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #216 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #216 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #216 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #216 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #216 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #216 (line in Coconut source)

class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("x", 'T.Any')]), _coconut.union_variant):  #217 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ('x',)  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)



if TYPE_CHECKING:  #212 (line in Coconut source)
    Result = Error | Success  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    Result = _coconut_union_Result  #212 (line in Coconut source)

def _type_name(tp: T.Any) -> str:  #220 (line in Coconut source)
    return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #220 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #224 (line in Coconut source)
    return _coconut_tail_call(Left, "parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(tp_name), _coconut_format_1=(expected), _coconut_format_2=(_value_type_name(v))))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #224 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #228 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #229 (line in Coconut source)
    values: T.List[T.Any] = []  #230 (line in Coconut source)
    for r in results:  #231 (line in Coconut source)
        if (isinstance)(r, Left):  #232 (line in Coconut source)
            return r  #233 (line in Coconut source)
        values.append(r.x)  # NOQA (collecting the results)  #234 (line in Coconut source)
    return _coconut_tail_call(Right, values)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #228 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #238 (line in Coconut source)
# prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #240 (line in Coconut source)
        return _coconut_tail_call(Left, path + _path_sep(result.x))  #240 (line in Coconut source)
    return result  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #238 (line in Coconut source)


def _path_sep(msg: str) -> str:  #243 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #243 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def _type_hints(cls: T.Any) -> T.Dict[str, T.Any]:  #247 (line in Coconut source)
    if hasattr(cls, "__annotations__"):  #248 (line in Coconut source)
        return _coconut_tail_call(T.get_type_hints, cls)  #248 (line in Coconut source)
    return {}  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_hints)  #247 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #251 (line in Coconut source)
    _coconut_where_origin_0 = T.get_origin(tp) or tp  #253 (line in Coconut source)


    return _coconut_where_origin_0 is Maybe or _coconut_where_origin_0 is Just or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #251 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def _parse(tp: T.Any, v: Value) -> Either:  #256 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #257 (line in Coconut source)
    origin: T.Any = T.get_origin(tp) or tp  #258 (line in Coconut source)
    args = T.get_args(tp)  #259 (line in Coconut source)
    if origin is Value or (isinstance)(origin, type) and issubclass(origin, Value):  #260 (line in Coconut source)
        if (isinstance)(v, origin):  #261 (line in Coconut source)
            return _coconut_tail_call(Right, v)  #261 (line in Coconut source)
        return _coconut_tail_call(_mismatch, _type_name(origin), origin.__name__, v)  #261 (line in Coconut source)
    if hasattr(origin, "__parseJSON__"):  #262 (line in Coconut source)
        return _coconut_tail_call(origin.__parseJSON__, v, *args)  #263 (line in Coconut source)
    _coconut_case_match_to_3 = v  #264 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #265 (line in Coconut source)
    _coconut_case_match_check_3 = True  #265 (line in Coconut source)
    if _coconut_case_match_check_3 and not (origin is T.Any or origin is object):  #265 (line in Coconut source)
        _coconut_case_match_check_3 = False  #265 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #265 (line in Coconut source)
        if TYPE_CHECKING:  #265 (line in Coconut source)
            assert origin is T.Any or origin is object  #265 (line in Coconut source)
        return _coconut_tail_call(Right, _plain(v))  #266 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #267 (line in Coconut source)
        _coconut_match_temp_74 = Null  #267 (line in Coconut source)
        _coconut_match_temp_75 = _coconut.getattr(_coconut_match_temp_74, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_74)  #267 (line in Coconut source)
        _coconut_case_match_check_3 = True  #267 (line in Coconut source)
        if _coconut_case_match_check_3:  #267 (line in Coconut source)
            _coconut_case_match_check_3 = False  #267 (line in Coconut source)
            if not _coconut_case_match_check_3:  #267 (line in Coconut source)
                if (_coconut_match_temp_75) and (_coconut.isinstance(_coconut_case_match_to_3, Null)):  #267 (line in Coconut source)
                    _coconut_match_temp_76 = (_coconut_tuple_len(_coconut_case_match_to_3) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_3) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_3, i) == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_3) == 0  #267 (line in Coconut source)
                    if _coconut_match_temp_76:  #267 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #267 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #267 (line in Coconut source)
                if (not _coconut_match_temp_75) and (_coconut.isinstance(_coconut_case_match_to_3, Null)):  #267 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_self_match(Null, _coconut_case_match_to_3)  # type: _coconut.bool  #267 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #267 (line in Coconut source)
                if _coconut_case_match_check_3:  #267 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #267 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #267 (line in Coconut source)
                        if _coconut_match_temp_77:  #267 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #267 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #267 (line in Coconut source)
                        if not _coconut_match_temp_77:  #267 (line in Coconut source)
                            _coconut_match_temp_78 = _coconut.getattr(Null, '__match_args__', ())  # type: _coconut.typing.Any  #267 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_78, _coconut.tuple):  #267 (line in Coconut source)
                                raise _coconut.TypeError("Null.__match_args__ must be a tuple")  #267 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_78) < 0:  #267 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Null' only supports %s)" % (_coconut.len(_coconut_match_temp_78),))  #267 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #267 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is type(None) or tp is None):  #267 (line in Coconut source)
            _coconut_case_match_check_3 = False  #267 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                assert origin is type(None) or tp is None  #267 (line in Coconut source)
            return _coconut_tail_call(Right, None)  #268 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #269 (line in Coconut source)
        _coconut_case_match_check_3 = True  #269 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is type(None) or tp is None):  #269 (line in Coconut source)
            _coconut_case_match_check_3 = False  #269 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                assert origin is type(None) or tp is None  #269 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "()", "Null", v)  #270 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #271 (line in Coconut source)
        if TYPE_CHECKING:  #271 (line in Coconut source)
            b = _coconut_sentinel  #271 (line in Coconut source)
        _coconut_match_temp_79 = Bool  #271 (line in Coconut source)
        _coconut_match_temp_80 = _coconut.getattr(_coconut_match_temp_79, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_79)  #271 (line in Coconut source)
        _coconut_case_match_check_3 = True  #271 (line in Coconut source)
        if _coconut_case_match_check_3:  #271 (line in Coconut source)
            _coconut_case_match_check_3 = False  #271 (line in Coconut source)
            if not _coconut_case_match_check_3:  #271 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #271 (line in Coconut source)
                if (_coconut_match_temp_80) and (_coconut.isinstance(_coconut_case_match_to_3, Bool)):  #271 (line in Coconut source)
                    if TYPE_CHECKING:  #271 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_case_match_to_3  #271 (line in Coconut source)
                    else:  #271 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #271 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_81) >= 1:  #271 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_81[0]  #271 (line in Coconut source)
                        _coconut_match_temp_82 = (_coconut.len(_coconut_match_temp_81) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_81) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_81[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_81) == 1  #271 (line in Coconut source)
                        if _coconut_match_temp_82:  #271 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #271 (line in Coconut source)
                if _coconut_case_match_check_3:  #271 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #271 (line in Coconut source)
                        b = _coconut_match_set_name_b  #271 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #271 (line in Coconut source)
                if (not _coconut_match_temp_80) and (_coconut.isinstance(_coconut_case_match_to_3, Bool)):  #271 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_self_match(Bool, _coconut_case_match_to_3)  # type: _coconut.bool  #271 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #271 (line in Coconut source)
                if _coconut_case_match_check_3:  #271 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #271 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #271 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #271 (line in Coconut source)
                        if _coconut_match_temp_83:  #271 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_case_match_to_3  #271 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #271 (line in Coconut source)
                        if _coconut_case_match_check_3:  #271 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #271 (line in Coconut source)
                                b = _coconut_match_set_name_b  #271 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #271 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #271 (line in Coconut source)
                        if not _coconut_match_temp_83:  #271 (line in Coconut source)
                            _coconut_match_temp_84 = _coconut.getattr(Bool, '__match_args__', ())  # type: _coconut.typing.Any  #271 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_84, _coconut.tuple):  #271 (line in Coconut source)
                                raise _coconut.TypeError("Bool.__match_args__ must be a tuple")  #271 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_84) < 1:  #271 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Bool' only supports %s)" % (_coconut.len(_coconut_match_temp_84),))  #271 (line in Coconut source)
                            _coconut_match_temp_85 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_84[0], _coconut_sentinel)  #271 (line in Coconut source)
                            if _coconut_match_temp_85 is not _coconut_sentinel:  #271 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_85  #271 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #271 (line in Coconut source)
                        if _coconut_case_match_check_3:  #271 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #271 (line in Coconut source)
                                b = _coconut_match_set_name_b  #271 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is bool):  #271 (line in Coconut source)
            _coconut_case_match_check_3 = False  #271 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                assert origin is bool  #271 (line in Coconut source)
            return _coconut_tail_call(Right, b)  #272 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #273 (line in Coconut source)
        _coconut_case_match_check_3 = True  #273 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is bool):  #273 (line in Coconut source)
            _coconut_case_match_check_3 = False  #273 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                assert origin is bool  #273 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Bool", "Bool", v)  #274 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #275 (line in Coconut source)
        if TYPE_CHECKING:  #275 (line in Coconut source)
            n = _coconut_sentinel  #275 (line in Coconut source)
        _coconut_match_temp_86 = Number  #275 (line in Coconut source)
        _coconut_match_temp_87 = _coconut.getattr(_coconut_match_temp_86, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_86, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_86)  #275 (line in Coconut source)
        _coconut_case_match_check_3 = True  #275 (line in Coconut source)
        if _coconut_case_match_check_3:  #275 (line in Coconut source)
            _coconut_case_match_check_3 = False  #275 (line in Coconut source)
            if not _coconut_case_match_check_3:  #275 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #275 (line in Coconut source)
                if (_coconut_match_temp_87) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #275 (line in Coconut source)
                    if TYPE_CHECKING:  #275 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_case_match_to_3  #275 (line in Coconut source)
                    else:  #275 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #275 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_88) >= 1:  #275 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_88[0]  #275 (line in Coconut source)
                        _coconut_match_temp_89 = (_coconut.len(_coconut_match_temp_88) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_88) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_88[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_88) == 1  #275 (line in Coconut source)
                        if _coconut_match_temp_89:  #275 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #275 (line in Coconut source)
                if _coconut_case_match_check_3:  #275 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #275 (line in Coconut source)
                        n = _coconut_match_set_name_n  #275 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #275 (line in Coconut source)
                if (not _coconut_match_temp_87) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #275 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_self_match(Number, _coconut_case_match_to_3)  # type: _coconut.bool  #275 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #275 (line in Coconut source)
                if _coconut_case_match_check_3:  #275 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #275 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #275 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #275 (line in Coconut source)
                        if _coconut_match_temp_90:  #275 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_case_match_to_3  #275 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #275 (line in Coconut source)
                        if _coconut_case_match_check_3:  #275 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #275 (line in Coconut source)
                                n = _coconut_match_set_name_n  #275 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #275 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #275 (line in Coconut source)
                        if not _coconut_match_temp_90:  #275 (line in Coconut source)
                            _coconut_match_temp_91 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #275 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_91, _coconut.tuple):  #275 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #275 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_91) < 1:  #275 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_91),))  #275 (line in Coconut source)
                            _coconut_match_temp_92 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_91[0], _coconut_sentinel)  #275 (line in Coconut source)
                            if _coconut_match_temp_92 is not _coconut_sentinel:  #275 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_92  #275 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #275 (line in Coconut source)
                        if _coconut_case_match_check_3:  #275 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #275 (line in Coconut source)
                                n = _coconut_match_set_name_n  #275 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is int and ((isinstance)(n, int) or n == int(n))):  #275 (line in Coconut source)
            _coconut_case_match_check_3 = False  #275 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                assert origin is int and ((isinstance)(n, int) or n == int(n))  #275 (line in Coconut source)
            return _coconut_tail_call(Right, int(n))  #276 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #277 (line in Coconut source)
        if TYPE_CHECKING:  #277 (line in Coconut source)
            m = _coconut_sentinel  #277 (line in Coconut source)
        _coconut_match_temp_93 = Number  #277 (line in Coconut source)
        _coconut_match_temp_94 = _coconut.getattr(_coconut_match_temp_93, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_93, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_93)  #277 (line in Coconut source)
        _coconut_case_match_check_3 = True  #277 (line in Coconut source)
        if _coconut_case_match_check_3:  #277 (line in Coconut source)
            _coconut_case_match_check_3 = False  #277 (line in Coconut source)
            if not _coconut_case_match_check_3:  #277 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #277 (line in Coconut source)
                if (_coconut_match_temp_94) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #277 (line in Coconut source)
                    if TYPE_CHECKING:  #277 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_case_match_to_3  #277 (line in Coconut source)
                    else:  #277 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #277 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_95) >= 1:  #277 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_95[0]  #277 (line in Coconut source)
                        _coconut_match_temp_96 = (_coconut.len(_coconut_match_temp_95) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_95) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_95[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_95) == 1  #277 (line in Coconut source)
                        if _coconut_match_temp_96:  #277 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #277 (line in Coconut source)
                if _coconut_case_match_check_3:  #277 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #277 (line in Coconut source)
                        m = _coconut_match_set_name_m  #277 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #277 (line in Coconut source)
                if (not _coconut_match_temp_94) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #277 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_self_match(Number, _coconut_case_match_to_3)  # type: _coconut.bool  #277 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #277 (line in Coconut source)
                if _coconut_case_match_check_3:  #277 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #277 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #277 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_sentinel  #277 (line in Coconut source)
                        if _coconut_match_temp_97:  #277 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_case_match_to_3  #277 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #277 (line in Coconut source)
                        if _coconut_case_match_check_3:  #277 (line in Coconut source)
                            if _coconut_match_set_name_m is not _coconut_sentinel:  #277 (line in Coconut source)
                                m = _coconut_match_set_name_m  #277 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #277 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_sentinel  #277 (line in Coconut source)
                        if not _coconut_match_temp_97:  #277 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #277 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_98, _coconut.tuple):  #277 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #277 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_98) < 1:  #277 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_98),))  #277 (line in Coconut source)
                            _coconut_match_temp_99 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_98[0], _coconut_sentinel)  #277 (line in Coconut source)
                            if _coconut_match_temp_99 is not _coconut_sentinel:  #277 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_99  #277 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #277 (line in Coconut source)
                        if _coconut_case_match_check_3:  #277 (line in Coconut source)
                            if _coconut_match_set_name_m is not _coconut_sentinel:  #277 (line in Coconut source)
                                m = _coconut_match_set_name_m  #277 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is int):  #277 (line in Coconut source)
            _coconut_case_match_check_3 = False  #277 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                assert origin is int  #277 (line in Coconut source)
            return _coconut_tail_call(Left, "parsing Int failed, unexpected floating number {_coconut_format_0}".format(_coconut_format_0=(m)))  #278 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #279 (line in Coconut source)
        _coconut_case_match_check_3 = True  #279 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is int):  #279 (line in Coconut source)
            _coconut_case_match_check_3 = False  #279 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                assert origin is int  #279 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Int", "Number", v)  #280 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #281 (line in Coconut source)
        if TYPE_CHECKING:  #281 (line in Coconut source)
            f = _coconut_sentinel  #281 (line in Coconut source)
        _coconut_match_temp_100 = Number  #281 (line in Coconut source)
        _coconut_match_temp_101 = _coconut.getattr(_coconut_match_temp_100, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_100, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_100)  #281 (line in Coconut source)
        _coconut_case_match_check_3 = True  #281 (line in Coconut source)
        if _coconut_case_match_check_3:  #281 (line in Coconut source)
            _coconut_case_match_check_3 = False  #281 (line in Coconut source)
            if not _coconut_case_match_check_3:  #281 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #281 (line in Coconut source)
                if (_coconut_match_temp_101) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #281 (line in Coconut source)
                    if TYPE_CHECKING:  #281 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut_case_match_to_3  #281 (line in Coconut source)
                    else:  #281 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #281 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_102) >= 1:  #281 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_102[0]  #281 (line in Coconut source)
                        _coconut_match_temp_103 = (_coconut.len(_coconut_match_temp_102) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_102) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_102[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_102) == 1  #281 (line in Coconut source)
                        if _coconut_match_temp_103:  #281 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #281 (line in Coconut source)
                if _coconut_case_match_check_3:  #281 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #281 (line in Coconut source)
                        f = _coconut_match_set_name_f  #281 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #281 (line in Coconut source)
                if (not _coconut_match_temp_101) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #281 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_self_match(Number, _coconut_case_match_to_3)  # type: _coconut.bool  #281 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #281 (line in Coconut source)
                if _coconut_case_match_check_3:  #281 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #281 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #281 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_sentinel  #281 (line in Coconut source)
                        if _coconut_match_temp_104:  #281 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_case_match_to_3  #281 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #281 (line in Coconut source)
                        if _coconut_case_match_check_3:  #281 (line in Coconut source)
                            if _coconut_match_set_name_f is not _coconut_sentinel:  #281 (line in Coconut source)
                                f = _coconut_match_set_name_f  #281 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #281 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_sentinel  #281 (line in Coconut source)
                        if not _coconut_match_temp_104:  #281 (line in Coconut source)
                            _coconut_match_temp_105 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #281 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_105, _coconut.tuple):  #281 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #281 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_105) < 1:  #281 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_105),))  #281 (line in Coconut source)
                            _coconut_match_temp_106 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_105[0], _coconut_sentinel)  #281 (line in Coconut source)
                            if _coconut_match_temp_106 is not _coconut_sentinel:  #281 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_106  #281 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #281 (line in Coconut source)
                        if _coconut_case_match_check_3:  #281 (line in Coconut source)
                            if _coconut_match_set_name_f is not _coconut_sentinel:  #281 (line in Coconut source)
                                f = _coconut_match_set_name_f  #281 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is float):  #281 (line in Coconut source)
            _coconut_case_match_check_3 = False  #281 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                assert origin is float  #281 (line in Coconut source)
            return _coconut_tail_call(Right, float(f))  #282 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #283 (line in Coconut source)
        _coconut_case_match_check_3 = True  #283 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is float):  #283 (line in Coconut source)
            _coconut_case_match_check_3 = False  #283 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                assert origin is float  #283 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Double", "Number", v)  #284 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #285 (line in Coconut source)
        if TYPE_CHECKING:  #285 (line in Coconut source)
            text = _coconut_sentinel  #285 (line in Coconut source)
        _coconut_match_temp_107 = String  #285 (line in Coconut source)
        _coconut_match_temp_108 = _coconut.getattr(_coconut_match_temp_107, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_107)  #285 (line in Coconut source)
        _coconut_case_match_check_3 = True  #285 (line in Coconut source)
        if _coconut_case_match_check_3:  #285 (line in Coconut source)
            _coconut_case_match_check_3 = False  #285 (line in Coconut source)
            if not _coconut_case_match_check_3:  #285 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #285 (line in Coconut source)
                if (_coconut_match_temp_108) and (_coconut.isinstance(_coconut_case_match_to_3, String)):  #285 (line in Coconut source)
                    if TYPE_CHECKING:  #285 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_case_match_to_3  #285 (line in Coconut source)
                    else:  #285 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #285 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_109) >= 1:  #285 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_109[0]  #285 (line in Coconut source)
                        _coconut_match_temp_110 = (_coconut.len(_coconut_match_temp_109) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_109) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_109[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_109) == 1  #285 (line in Coconut source)
                        if _coconut_match_temp_110:  #285 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #285 (line in Coconut source)
                if _coconut_case_match_check_3:  #285 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #285 (line in Coconut source)
                        text = _coconut_match_set_name_text  #285 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #285 (line in Coconut source)
                if (not _coconut_match_temp_108) and (_coconut.isinstance(_coconut_case_match_to_3, String)):  #285 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_self_match(String, _coconut_case_match_to_3)  # type: _coconut.bool  #285 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #285 (line in Coconut source)
                if _coconut_case_match_check_3:  #285 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #285 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #285 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #285 (line in Coconut source)
                        if _coconut_match_temp_111:  #285 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_case_match_to_3  #285 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #285 (line in Coconut source)
                        if _coconut_case_match_check_3:  #285 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #285 (line in Coconut source)
                                text = _coconut_match_set_name_text  #285 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #285 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #285 (line in Coconut source)
                        if not _coconut_match_temp_111:  #285 (line in Coconut source)
                            _coconut_match_temp_112 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #285 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_112, _coconut.tuple):  #285 (line in Coconut source)
                                raise _coconut.TypeError("String.__match_args__ must be a tuple")  #285 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_112) < 1:  #285 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_112),))  #285 (line in Coconut source)
                            _coconut_match_temp_113 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_112[0], _coconut_sentinel)  #285 (line in Coconut source)
                            if _coconut_match_temp_113 is not _coconut_sentinel:  #285 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_113  #285 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #285 (line in Coconut source)
                        if _coconut_case_match_check_3:  #285 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #285 (line in Coconut source)
                                text = _coconut_match_set_name_text  #285 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is str):  #285 (line in Coconut source)
            _coconut_case_match_check_3 = False  #285 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                assert origin is str  #285 (line in Coconut source)
            return _coconut_tail_call(Right, text)  #286 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #287 (line in Coconut source)
        _coconut_case_match_check_3 = True  #287 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is str):  #287 (line in Coconut source)
            _coconut_case_match_check_3 = False  #287 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                assert origin is str  #287 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Text", "String", v)  #288 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #289 (line in Coconut source)
        _coconut_case_match_check_3 = True  #289 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is T.Union):  #289 (line in Coconut source)
            _coconut_case_match_check_3 = False  #289 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                assert origin is T.Union  #289 (line in Coconut source)
            return _coconut_tail_call(_parse_union, tp, args, v)  #290 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #291 (line in Coconut source)
        _coconut_case_match_check_3 = True  #291 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is Maybe or origin is Just):  #291 (line in Coconut source)
            _coconut_case_match_check_3 = False  #291 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                assert origin is Maybe or origin is Just  #291 (line in Coconut source)
            if (isinstance)(v, Null):  #292 (line in Coconut source)
                return _coconut_tail_call(Right, nothing)  #292 (line in Coconut source)
            return (fmap)(Just, _parse(args[0] if args else T.Any, v))  #292 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #293 (line in Coconut source)
        if TYPE_CHECKING:  #293 (line in Coconut source)
            items = _coconut_sentinel  #293 (line in Coconut source)
        _coconut_match_temp_114 = Object  #293 (line in Coconut source)
        _coconut_match_temp_115 = _coconut.getattr(_coconut_match_temp_114, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_114, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_114)  #293 (line in Coconut source)
        _coconut_case_match_check_3 = True  #293 (line in Coconut source)
        if _coconut_case_match_check_3:  #293 (line in Coconut source)
            _coconut_case_match_check_3 = False  #293 (line in Coconut source)
            if not _coconut_case_match_check_3:  #293 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #293 (line in Coconut source)
                if (_coconut_match_temp_115) and (_coconut.isinstance(_coconut_case_match_to_3, Object)):  #293 (line in Coconut source)
                    if TYPE_CHECKING:  #293 (line in Coconut source)
                        _coconut_match_temp_116 = _coconut_case_match_to_3  #293 (line in Coconut source)
                    else:  #293 (line in Coconut source)
                        _coconut_match_temp_116 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #293 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_116) >= 1:  #293 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_116[0]  #293 (line in Coconut source)
                        _coconut_match_temp_117 = (_coconut.len(_coconut_match_temp_116) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_116) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_116[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_116) == 1  #293 (line in Coconut source)
                        if _coconut_match_temp_117:  #293 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #293 (line in Coconut source)
                if _coconut_case_match_check_3:  #293 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #293 (line in Coconut source)
                        items = _coconut_match_set_name_items  #293 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #293 (line in Coconut source)
                if (not _coconut_match_temp_115) and (_coconut.isinstance(_coconut_case_match_to_3, Object)):  #293 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_self_match(Object, _coconut_case_match_to_3)  # type: _coconut.bool  #293 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #293 (line in Coconut source)
                if _coconut_case_match_check_3:  #293 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #293 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #293 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #293 (line in Coconut source)
                        if _coconut_match_temp_118:  #293 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_case_match_to_3  #293 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #293 (line in Coconut source)
                        if _coconut_case_match_check_3:  #293 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #293 (line in Coconut source)
                                items = _coconut_match_set_name_items  #293 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #293 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #293 (line in Coconut source)
                        if not _coconut_match_temp_118:  #293 (line in Coconut source)
                            _coconut_match_temp_119 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #293 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_119, _coconut.tuple):  #293 (line in Coconut source)
                                raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #293 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_119) < 1:  #293 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_119),))  #293 (line in Coconut source)
                            _coconut_match_temp_120 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_119[0], _coconut_sentinel)  #293 (line in Coconut source)
                            if _coconut_match_temp_120 is not _coconut_sentinel:  #293 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_120  #293 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #293 (line in Coconut source)
                        if _coconut_case_match_check_3:  #293 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #293 (line in Coconut source)
                                items = _coconut_match_set_name_items  #293 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is Either and len(items) == 1 and ("Left" in items or "Right" in items)):  #293 (line in Coconut source)
            _coconut_case_match_check_3 = False  #293 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #293 (line in Coconut source)
            if TYPE_CHECKING:  #293 (line in Coconut source)
                assert origin is Either and len(items) == 1 and ("Left" in items or "Right" in items)  #293 (line in Coconut source)
            return _coconut_tail_call(_parse_either, args, items)  #294 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #295 (line in Coconut source)
        _coconut_case_match_check_3 = True  #295 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is Either):  #295 (line in Coconut source)
            _coconut_case_match_check_3 = False  #295 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                assert origin is Either  #295 (line in Coconut source)
            return _coconut_tail_call(Left, 'parsing Either failed, expected an object with a single property "Left" or "Right"')  #296 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #297 (line in Coconut source)
        pass  #298 (line in Coconut source)
    return _coconut_tail_call(_parse_structure, tp, origin, args, v)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #256 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #302 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := next((r for r in (_parse(a, v) for a in args) if (isinstance)(r, Right)), None)) is None:  #303 (line in Coconut source)
        return _coconut_tail_call(Left, "parsing {_coconut_format_0} failed, no alternative matched {_coconut_format_1}".format(_coconut_format_0=(_type_name(tp)), _coconut_format_1=(_value_type_name(v))))  #303 (line in Coconut source)
    return __coconut_none_coalesce_0__  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #302 (line in Coconut source)


def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #308 (line in Coconut source)
    return ((fmap)(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"]))) if "Left" in items else (fmap)(Right, _at('.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"]))))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #308 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #315 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #316 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping)  #317 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def _parse_structure(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #320 (line in Coconut source)
    if origin is tuple or origin in _SEQUENCES or origin in _SETS:  #321 (line in Coconut source)
        if (isinstance)(v, Array):  #322 (line in Coconut source)
            return _coconut_tail_call(_parse_array, tp, origin, args, v.elems)  #322 (line in Coconut source)
        return _coconut_tail_call(_mismatch, _type_name(tp), "Array", v)  #322 (line in Coconut source)
    if origin in _MAPPINGS:  #325 (line in Coconut source)
        if (isinstance)(v, Object):  #326 (line in Coconut source)
            return _coconut_tail_call(_parse_mapping, args, v.items)  #326 (line in Coconut source)
        return _coconut_tail_call(_mismatch, _type_name(tp), "Object", v)  #326 (line in Coconut source)
    if hasattr(origin, "_fields"):  #327 (line in Coconut source)
        return _coconut_tail_call(_parse_data, origin, v)  #328 (line in Coconut source)
    if (isinstance)(origin, type) and _cases(origin):  #329 (line in Coconut source)
        return _coconut_tail_call(_parse_variant, origin, v)  #330 (line in Coconut source)
    raise TypeError("no FromJSON instance for " + _type_name(tp))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_structure)  #320 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #334 (line in Coconut source)
    elem_tp = args[0] if args else T.Any  #335 (line in Coconut source)
    if origin is not tuple:  #336 (line in Coconut source)
        return (fmap)(origin if origin in (list, frozenset, set) else list if origin in _SEQUENCES else frozenset, _parse_elems([elem_tp,] * len(elems), elems))  #337 (line in Coconut source)
    if len(args) == 2 and args[1] is Ellipsis:  #340 (line in Coconut source)
        return (fmap)(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #341 (line in Coconut source)
    if args and len(args) != len(elems):  #342 (line in Coconut source)
        return _coconut_tail_call(Left, "parsing {_coconut_format_0}-tuple failed, expected an array of length {_coconut_format_1}, but encountered an array of length {_coconut_format_2}".format(_coconut_format_0=(len(args)), _coconut_format_1=(len(args)), _coconut_format_2=(len(elems))))  #343 (line in Coconut source)
    return (fmap)(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_array)  #334 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #349 (line in Coconut source)
    return _coconut_tail_call(_sequence, (_at("[{_coconut_format_0}]".format(_coconut_format_0=(i)), _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #349 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def _parse_key(tp: T.Any, key: str) -> Either:  #353 (line in Coconut source)
    if tp is int:  #354 (line in Coconut source)
        try:  #355 (line in Coconut source)
            return Right(int(key))  #356 (line in Coconut source)
        except ValueError:  #357 (line in Coconut source)
            return _coconut_tail_call(Left, "parsing Int failed, could not parse key {_coconut_format_0!r}".format(_coconut_format_0=(key)))  #358 (line in Coconut source)
    return _coconut_tail_call(Right, key)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_key)  #353 (line in Coconut source)


def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #362 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #367 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #368 (line in Coconut source)


    return (fmap)(dict, _sequence(((_both)(_parse_key(_coconut_where_key_tp_0, k), _at(".{_coconut_format_0}".format(_coconut_format_0=(k)), _parse(_coconut_where_value_tp_0, item))) for k, item in items.items())))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #362 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #371 (line in Coconut source)
    if (isinstance)(a, Left):  #372 (line in Coconut source)
        return a  #372 (line in Coconut source)
    if (isinstance)(b, Left):  #372 (line in Coconut source)
        return b  #372 (line in Coconut source)
    return _coconut_tail_call(Right, (a.x, b.x))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #371 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def _parse_data(cls: T.Any, v: Value) -> Either:  #375 (line in Coconut source)
    """A data type (or a variant of a union) from an Object of its fields."""  #376 (line in Coconut source)
    if not (isinstance)(v, Object):  #377 (line in Coconut source)
        return _coconut_tail_call(_mismatch, cls.__name__, "Object", v)  #378 (line in Coconut source)
    items = v.items  #379 (line in Coconut source)
    hints = _type_hints(cls)  #380 (line in Coconut source)
    results: T.List[Either] = []  #381 (line in Coconut source)
    for name in cls._fields:  #382 (line in Coconut source)
        tp = hints.get(name, T.Any)  #383 (line in Coconut source)
        if name in items:  #384 (line in Coconut source)
            results.append(_at(".{_coconut_format_0}".format(_coconut_format_0=(name)), _parse(tp, items[name])))  # NOQA (collecting the fields)  #385 (line in Coconut source)
        elif _is_optional(tp):  #386 (line in Coconut source)
            results.append(Right(nothing if (T.get_origin(tp) or tp) in (Maybe, Just) else None))  # NOQA (collecting the fields)  #387 (line in Coconut source)
        else:  #388 (line in Coconut source)
            return Left('parsing {_coconut_format_0} failed, key "{_coconut_format_1}" not found'.format(_coconut_format_0=(cls.__name__), _coconut_format_1=(name)))  #389 (line in Coconut source)
    return (fmap)(lambda fields: cls(*fields), _sequence(results))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #375 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _parse_variant(base: T.Any, v: Value) -> Either:  #393 (line in Coconut source)
    """A union: from its variant's name, or an Object with a "tag" naming the variant."""  #394 (line in Coconut source)
    cases = {c.__name__: c for c in _cases(base)}  #395 (line in Coconut source)
    _coconut_case_match_to_4 = v  #396 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #397 (line in Coconut source)
    if TYPE_CHECKING:  #397 (line in Coconut source)
        text = _coconut_sentinel  #397 (line in Coconut source)
    _coconut_match_temp_121 = String  #397 (line in Coconut source)
    _coconut_match_temp_122 = _coconut.getattr(_coconut_match_temp_121, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_121, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_121)  #397 (line in Coconut source)
    _coconut_case_match_check_4 = True  #397 (line in Coconut source)
    if _coconut_case_match_check_4:  #397 (line in Coconut source)
        _coconut_case_match_check_4 = False  #397 (line in Coconut source)
        if not _coconut_case_match_check_4:  #397 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #397 (line in Coconut source)
            if (_coconut_match_temp_122) and (_coconut.isinstance(_coconut_case_match_to_4, String)):  #397 (line in Coconut source)
                if TYPE_CHECKING:  #397 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_case_match_to_4  #397 (line in Coconut source)
                else:  #397 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #397 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_123) >= 1:  #397 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_123[0]  #397 (line in Coconut source)
                    _coconut_match_temp_124 = (_coconut.len(_coconut_match_temp_123) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_123) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_123[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_123) == 1  #397 (line in Coconut source)
                    if _coconut_match_temp_124:  #397 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #397 (line in Coconut source)
            if _coconut_case_match_check_4:  #397 (line in Coconut source)
                if _coconut_match_set_name_text is not _coconut_sentinel:  #397 (line in Coconut source)
                    text = _coconut_match_set_name_text  #397 (line in Coconut source)

        if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #397 (line in Coconut source)
            if (not _coconut_match_temp_122) and (_coconut.isinstance(_coconut_case_match_to_4, String)):  #397 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_self_match(String, _coconut_case_match_to_4)  # type: _coconut.bool  #397 (line in Coconut source)
                _coconut_case_match_check_4 = True  #397 (line in Coconut source)
            if _coconut_case_match_check_4:  #397 (line in Coconut source)
                _coconut_case_match_check_4 = False  #397 (line in Coconut source)
                if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #397 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #397 (line in Coconut source)
                    if _coconut_match_temp_125:  #397 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_case_match_to_4  #397 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #397 (line in Coconut source)
                    if _coconut_case_match_check_4:  #397 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #397 (line in Coconut source)
                            text = _coconut_match_set_name_text  #397 (line in Coconut source)

                if not _coconut_case_match_check_4:  #397 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #397 (line in Coconut source)
                    if not _coconut_match_temp_125:  #397 (line in Coconut source)
                        _coconut_match_temp_126 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #397 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_126, _coconut.tuple):  #397 (line in Coconut source)
                            raise _coconut.TypeError("String.__match_args__ must be a tuple")  #397 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_126) < 1:  #397 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_126),))  #397 (line in Coconut source)
                        _coconut_match_temp_127 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_126[0], _coconut_sentinel)  #397 (line in Coconut source)
                        if _coconut_match_temp_127 is not _coconut_sentinel:  #397 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_127  #397 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #397 (line in Coconut source)
                    if _coconut_case_match_check_4:  #397 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #397 (line in Coconut source)
                            text = _coconut_match_set_name_text  #397 (line in Coconut source)




    if _coconut_case_match_check_4 and not (_all_nullary(base) and text in cases):  #397 (line in Coconut source)
        _coconut_case_match_check_4 = False  #397 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #397 (line in Coconut source)
        if TYPE_CHECKING:  #397 (line in Coconut source)
            assert _all_nullary(base) and text in cases  #397 (line in Coconut source)
        return _coconut_tail_call(Right, cases[text]())  #398 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #399 (line in Coconut source)
        if TYPE_CHECKING:  #399 (line in Coconut source)
            items = _coconut_sentinel  #399 (line in Coconut source)
        _coconut_match_temp_128 = Object  #399 (line in Coconut source)
        _coconut_match_temp_129 = _coconut.getattr(_coconut_match_temp_128, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_128, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_128)  #399 (line in Coconut source)
        _coconut_case_match_check_4 = True  #399 (line in Coconut source)
        if _coconut_case_match_check_4:  #399 (line in Coconut source)
            _coconut_case_match_check_4 = False  #399 (line in Coconut source)
            if not _coconut_case_match_check_4:  #399 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #399 (line in Coconut source)
                if (_coconut_match_temp_129) and (_coconut.isinstance(_coconut_case_match_to_4, Object)):  #399 (line in Coconut source)
                    if TYPE_CHECKING:  #399 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut_case_match_to_4  #399 (line in Coconut source)
                    else:  #399 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #399 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_130) >= 1:  #399 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_130[0]  #399 (line in Coconut source)
                        _coconut_match_temp_131 = (_coconut.len(_coconut_match_temp_130) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_130) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_130[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_130) == 1  #399 (line in Coconut source)
                        if _coconut_match_temp_131:  #399 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #399 (line in Coconut source)
                if _coconut_case_match_check_4:  #399 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #399 (line in Coconut source)
                        items = _coconut_match_set_name_items  #399 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #399 (line in Coconut source)
                if (not _coconut_match_temp_129) and (_coconut.isinstance(_coconut_case_match_to_4, Object)):  #399 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_self_match(Object, _coconut_case_match_to_4)  # type: _coconut.bool  #399 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #399 (line in Coconut source)
                if _coconut_case_match_check_4:  #399 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #399 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #399 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #399 (line in Coconut source)
                        if _coconut_match_temp_132:  #399 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_case_match_to_4  #399 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #399 (line in Coconut source)
                        if _coconut_case_match_check_4:  #399 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #399 (line in Coconut source)
                                items = _coconut_match_set_name_items  #399 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #399 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #399 (line in Coconut source)
                        if not _coconut_match_temp_132:  #399 (line in Coconut source)
                            _coconut_match_temp_133 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #399 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_133, _coconut.tuple):  #399 (line in Coconut source)
                                raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #399 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_133) < 1:  #399 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_133),))  #399 (line in Coconut source)
                            _coconut_match_temp_134 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_133[0], _coconut_sentinel)  #399 (line in Coconut source)
                            if _coconut_match_temp_134 is not _coconut_sentinel:  #399 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_134  #399 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #399 (line in Coconut source)
                        if _coconut_case_match_check_4:  #399 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #399 (line in Coconut source)
                                items = _coconut_match_set_name_items  #399 (line in Coconut source)




        if _coconut_case_match_check_4 and not ("tag" in items and (isinstance)(items["tag"], String) and items["tag"].text in cases):  #399 (line in Coconut source)
            _coconut_case_match_check_4 = False  #399 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #399 (line in Coconut source)
            if TYPE_CHECKING:  #399 (line in Coconut source)
                assert "tag" in items and (isinstance)(items["tag"], String) and items["tag"].text in cases  #399 (line in Coconut source)
            return _coconut_tail_call(_parse_data, cases[items["tag"].text], v)  #400 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #401 (line in Coconut source)
        pass  #402 (line in Coconut source)
    return _coconut_tail_call(Left, "parsing {_coconut_format_0} failed, expected one of the tags {_coconut_format_1!r}".format(_coconut_format_0=(base.__name__), _coconut_format_1=(sorted(cases))))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #393 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def fromJSON(tp: T.Any, v: Value) -> Result:  #406 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #409 (line in Coconut source)
    return _coconut_tail_call(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))), _parse(tp, v))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #406 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def parseJSON(tp: T.Any, v: Value) -> Either:  #413 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #417 (line in Coconut source)
    return _coconut_tail_call(_parse, tp, v)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #413 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def eitherDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Either:  #421 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #424 (line in Coconut source)
    try:  #425 (line in Coconut source)
        plain = _json.loads(s)  #426 (line in Coconut source)
    except ValueError as err:  #427 (line in Coconut source)
        return _coconut_tail_call(Left, "Error in $: {_coconut_format_0}".format(_coconut_format_0=(err)))  #428 (line in Coconut source)
    return _coconut_tail_call((_with_path_prefix), _parse(tp, _from_plain(plain)))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #421 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #432 (line in Coconut source)
# aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #434 (line in Coconut source)
        return _coconut_tail_call(Left, "Error in $" + _path_sep(result.x))  #434 (line in Coconut source)
    return result  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #432 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def decode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Maybe:  #437 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #440 (line in Coconut source)
    return _coconut_tail_call(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)), eitherDecode(tp, s))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #437 (line in Coconut source)


decodeStrict = decode  #444 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #445 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #451 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #451 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #454 (line in Coconut source)
    return _coconut_tail_call(func, x)  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #451 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #458 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #461 (line in Coconut source)
    return _coconut_tail_call(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)), func(x))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #458 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #465 (line in Coconut source)
    if (isinstance)(v, kind):  #466 (line in Coconut source)
        return _coconut_tail_call(func, v[0])  #466 (line in Coconut source)
    return _coconut_tail_call(Left, "parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(name), _coconut_format_1=(kind.__name__), _coconut_format_2=(_value_type_name(v))))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #465 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #471 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #474 (line in Coconut source)
    return _coconut_tail_call(_with, name, Object, func, v)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #471 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #478 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #481 (line in Coconut source)
    return _coconut_tail_call(_with, name, Array, func, v)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #478 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #485 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #488 (line in Coconut source)
    return _coconut_tail_call(_with, name, String, func, v)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #485 (line in Coconut source)


@_coconut_tco  #492 (line in Coconut source)
def withScientific(name: str, func: _coconut.typing.Callable[[_coconut.typing.Union[int, float]], Either], v: Value) -> Either:  #492 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #495 (line in Coconut source)
    return _coconut_tail_call(_with, name, Number, func, v)  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #492 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #499 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #502 (line in Coconut source)
    return _coconut_tail_call(_with, name, Bool, func, v)  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #499 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def field(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #506 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #510 (line in Coconut source)
    if key in obj:  #511 (line in Coconut source)
        return _coconut_tail_call(_at, ".{_coconut_format_0}".format(_coconut_format_0=(key)), _parse(tp, obj[key]))  #511 (line in Coconut source)
    return _coconut_tail_call(Left, 'key "{_coconut_format_0}" not found'.format(_coconut_format_0=(key)))  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #506 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def fieldMaybe(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #514 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #518 (line in Coconut source)
    if key not in obj or (isinstance)(obj[key], Null):  #519 (line in Coconut source)
        return _coconut_tail_call(Right, nothing)  #519 (line in Coconut source)
    return (fmap)(Just, field(obj, key, tp))  #519 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #514 (line in Coconut source)


def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #525 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #529 (line in Coconut source)
    return (fmap)(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #525 (line in Coconut source)


__all__ = ["Value", "Object", "Array", "String", "Number", "Bool", "Null", "object", "pair", "emptyObject", "emptyArray", "toJSON", "encode", "encodePretty", "Result", "Error", "Success", "fromJSON", "parseJSON", "eitherDecode", "eitherDecodeStrict", "decode", "decodeStrict", "parseEither", "parseMaybe", "withObject", "withArray", "withText", "withScientific", "withBool", "field", "fieldMaybe", "_coconut_op_U2e_U21_U3d"]  #533 (line in Coconut source)
