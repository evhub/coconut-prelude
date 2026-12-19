#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x47fd93ed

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
    if not TYPE_CHECKING:  #45 (line in Coconut source)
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


@_coconut_tco  #90 (line in Coconut source)
def toJSON(x: T.Any) -> Value:  #90 (line in Coconut source)
    """
    toJSON :: ToJSON a => a -> Value
    """  #93 (line in Coconut source)
    while True:  #90 (line in Coconut source)
        if (isinstance)(x, Value):  #94 (line in Coconut source)
            return x  #95 (line in Coconut source)
        if hasattr(x, "__toJSON__"):  #96 (line in Coconut source)
            return _coconut_tail_call(x.__toJSON__)  #97 (line in Coconut source)
        _coconut_case_match_to_0 = x  #98 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #99 (line in Coconut source)
            _coconut_case_match_check_0 = True  #99 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
            return _coconut_tail_call(Null)  #100 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #101 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, bool):  #101 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_self_match(bool, _coconut_case_match_to_0)  # type: _coconut.bool  #101 (line in Coconut source)
                _coconut_case_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_case_match_check_0:  #101 (line in Coconut source)
                _coconut_case_match_check_0 = False  #101 (line in Coconut source)
                if not _coconut_case_match_check_0:  #101 (line in Coconut source)
                    if _coconut_match_temp_0:  #101 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #101 (line in Coconut source)

                if not _coconut_case_match_check_0:  #101 (line in Coconut source)
                    if not _coconut_match_temp_0:  #101 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #101 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple):  #101 (line in Coconut source)
                            raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #101 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_1) < 0:  #101 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_1),))  #101 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #101 (line in Coconut source)


            if _coconut_case_match_check_0 is True:  #101 (line in Coconut source)
                return _coconut_tail_call(Bool, x)  #102 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #103 (line in Coconut source)
            _coconut_case_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_case_match_check_0:  #103 (line in Coconut source)
                _coconut_case_match_check_0 = False  #103 (line in Coconut source)
                if not _coconut_case_match_check_0:  #103 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, int):  #103 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_self_match(int, _coconut_case_match_to_0)  # type: _coconut.bool  #103 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #103 (line in Coconut source)
                    if _coconut_case_match_check_0:  #103 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #103 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #103 (line in Coconut source)
                            if _coconut_match_temp_2:  #103 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #103 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #103 (line in Coconut source)
                            if not _coconut_match_temp_2:  #103 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut.getattr(int, '__match_args__', ())  # type: _coconut.typing.Any  #103 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #103 (line in Coconut source)
                                    raise _coconut.TypeError("int.__match_args__ must be a tuple")  #103 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_3) < 0:  #103 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'int' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #103 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #103 (line in Coconut source)



                if not _coconut_case_match_check_0:  #103 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, float):  #103 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_self_match(float, _coconut_case_match_to_0)  # type: _coconut.bool  #103 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #103 (line in Coconut source)
                    if _coconut_case_match_check_0:  #103 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #103 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #103 (line in Coconut source)
                            if _coconut_match_temp_4:  #103 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #103 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #103 (line in Coconut source)
                            if not _coconut_match_temp_4:  #103 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut.getattr(float, '__match_args__', ())  # type: _coconut.typing.Any  #103 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #103 (line in Coconut source)
                                    raise _coconut.TypeError("float.__match_args__ must be a tuple")  #103 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_5) < 0:  #103 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'float' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #103 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #103 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #103 (line in Coconut source)
                return _coconut_tail_call(Number, x)  #104 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #105 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, str):  #105 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_self_match(str, _coconut_case_match_to_0)  # type: _coconut.bool  #105 (line in Coconut source)
                _coconut_case_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_case_match_check_0:  #105 (line in Coconut source)
                _coconut_case_match_check_0 = False  #105 (line in Coconut source)
                if not _coconut_case_match_check_0:  #105 (line in Coconut source)
                    if _coconut_match_temp_6:  #105 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #105 (line in Coconut source)

                if not _coconut_case_match_check_0:  #105 (line in Coconut source)
                    if not _coconut_match_temp_6:  #105 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut.getattr(str, '__match_args__', ())  # type: _coconut.typing.Any  #105 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple):  #105 (line in Coconut source)
                            raise _coconut.TypeError("str.__match_args__ must be a tuple")  #105 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_7) < 0:  #105 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'str' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #105 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #105 (line in Coconut source)


            if _coconut_case_match_check_0 is True:  #105 (line in Coconut source)
                return _coconut_tail_call(String, x)  #106 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                y = _coconut_sentinel  #107 (line in Coconut source)
            _coconut_match_temp_8 = Just  #107 (line in Coconut source)
            _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #107 (line in Coconut source)
            _coconut_case_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_case_match_check_0:  #107 (line in Coconut source)
                _coconut_case_match_check_0 = False  #107 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #107 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #107 (line in Coconut source)
                    if (_coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, Just)):  #107 (line in Coconut source)
                        if TYPE_CHECKING:  #107 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_case_match_to_0  #107 (line in Coconut source)
                        else:  #107 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #107 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_10) >= 1:  #107 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_10[0]  #107 (line in Coconut source)
                            _coconut_match_temp_11 = (_coconut.len(_coconut_match_temp_10) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_10[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_10) == 1  #107 (line in Coconut source)
                            if _coconut_match_temp_11:  #107 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #107 (line in Coconut source)
                    if _coconut_case_match_check_0:  #107 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #107 (line in Coconut source)
                            y = _coconut_match_set_name_y  #107 (line in Coconut source)

                if not _coconut_case_match_check_0:  #107 (line in Coconut source)
                    if (not _coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, Just)):  #107 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_self_match(Just, _coconut_case_match_to_0)  # type: _coconut.bool  #107 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #107 (line in Coconut source)
                    if _coconut_case_match_check_0:  #107 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #107 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #107 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #107 (line in Coconut source)
                            if _coconut_match_temp_12:  #107 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_case_match_to_0  #107 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #107 (line in Coconut source)
                            if _coconut_case_match_check_0:  #107 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #107 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #107 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #107 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #107 (line in Coconut source)
                            if not _coconut_match_temp_12:  #107 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #107 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #107 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #107 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_13) < 1:  #107 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #107 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_13[0], _coconut_sentinel)  #107 (line in Coconut source)
                                if _coconut_match_temp_14 is not _coconut_sentinel:  #107 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_14  #107 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #107 (line in Coconut source)
                            if _coconut_case_match_check_0:  #107 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #107 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #107 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #107 (line in Coconut source)
                try:  #108 (line in Coconut source)
                    _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #108 (line in Coconut source)
                except _coconut.NameError:  #108 (line in Coconut source)
                    _coconut_tre_check_0 = False  #108 (line in Coconut source)
                if _coconut_tre_check_0:  #108 (line in Coconut source)
                    (x,) = (y,)  #108 (line in Coconut source)
                    continue  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    return _coconut_tail_call(toJSON, y)  #108 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
            _coconut_case_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_case_match_check_0 and not (x == nothing):  #109 (line in Coconut source)
                _coconut_case_match_check_0 = False  #109 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
                if TYPE_CHECKING:  #109 (line in Coconut source)
                    assert x == nothing  #109 (line in Coconut source)
                return _coconut_tail_call(Null)  #110 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                l = _coconut_sentinel  #111 (line in Coconut source)
            _coconut_match_temp_15 = Left  #111 (line in Coconut source)
            _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #111 (line in Coconut source)
            _coconut_case_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_case_match_check_0:  #111 (line in Coconut source)
                _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #111 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #111 (line in Coconut source)
                    if (_coconut_match_temp_16) and (_coconut.isinstance(_coconut_case_match_to_0, Left)):  #111 (line in Coconut source)
                        if TYPE_CHECKING:  #111 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_case_match_to_0  #111 (line in Coconut source)
                        else:  #111 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #111 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_17) >= 1:  #111 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_17[0]  #111 (line in Coconut source)
                            _coconut_match_temp_18 = (_coconut.len(_coconut_match_temp_17) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_17) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_17[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_17) == 1  #111 (line in Coconut source)
                            if _coconut_match_temp_18:  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                    if _coconut_case_match_check_0:  #111 (line in Coconut source)
                        if _coconut_match_set_name_l is not _coconut_sentinel:  #111 (line in Coconut source)
                            l = _coconut_match_set_name_l  #111 (line in Coconut source)

                if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                    if (not _coconut_match_temp_16) and (_coconut.isinstance(_coconut_case_match_to_0, Left)):  #111 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_self_match(Left, _coconut_case_match_to_0)  # type: _coconut.bool  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                    if _coconut_case_match_check_0:  #111 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #111 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_sentinel  #111 (line in Coconut source)
                            if _coconut_match_temp_19:  #111 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_case_match_to_0  #111 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                            if _coconut_case_match_check_0:  #111 (line in Coconut source)
                                if _coconut_match_set_name_l is not _coconut_sentinel:  #111 (line in Coconut source)
                                    l = _coconut_match_set_name_l  #111 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_sentinel  #111 (line in Coconut source)
                            if not _coconut_match_temp_19:  #111 (line in Coconut source)
                                _coconut_match_temp_20 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #111 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple):  #111 (line in Coconut source)
                                    raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #111 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_20) < 1:  #111 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_20),))  #111 (line in Coconut source)
                                _coconut_match_temp_21 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_20[0], _coconut_sentinel)  #111 (line in Coconut source)
                                if _coconut_match_temp_21 is not _coconut_sentinel:  #111 (line in Coconut source)
                                    _coconut_match_set_name_l = _coconut_match_temp_21  #111 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                            if _coconut_case_match_check_0:  #111 (line in Coconut source)
                                if _coconut_match_set_name_l is not _coconut_sentinel:  #111 (line in Coconut source)
                                    l = _coconut_match_set_name_l  #111 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
                return _coconut_tail_call(Object, _coconut_frozendict({"Left": toJSON(l)}))  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                r = _coconut_sentinel  #113 (line in Coconut source)
            _coconut_match_temp_22 = Right  #113 (line in Coconut source)
            _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_22, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_22)  #113 (line in Coconut source)
            _coconut_case_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_case_match_check_0:  #113 (line in Coconut source)
                _coconut_case_match_check_0 = False  #113 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #113 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #113 (line in Coconut source)
                    if (_coconut_match_temp_23) and (_coconut.isinstance(_coconut_case_match_to_0, Right)):  #113 (line in Coconut source)
                        if TYPE_CHECKING:  #113 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_case_match_to_0  #113 (line in Coconut source)
                        else:  #113 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #113 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_24) >= 1:  #113 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_24[0]  #113 (line in Coconut source)
                            _coconut_match_temp_25 = (_coconut.len(_coconut_match_temp_24) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_24) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_24[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_24) == 1  #113 (line in Coconut source)
                            if _coconut_match_temp_25:  #113 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #113 (line in Coconut source)
                    if _coconut_case_match_check_0:  #113 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #113 (line in Coconut source)
                            r = _coconut_match_set_name_r  #113 (line in Coconut source)

                if not _coconut_case_match_check_0:  #113 (line in Coconut source)
                    if (not _coconut_match_temp_23) and (_coconut.isinstance(_coconut_case_match_to_0, Right)):  #113 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_self_match(Right, _coconut_case_match_to_0)  # type: _coconut.bool  #113 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #113 (line in Coconut source)
                    if _coconut_case_match_check_0:  #113 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #113 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #113 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #113 (line in Coconut source)
                            if _coconut_match_temp_26:  #113 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_case_match_to_0  #113 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #113 (line in Coconut source)
                            if _coconut_case_match_check_0:  #113 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #113 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #113 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #113 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_sentinel  #113 (line in Coconut source)
                            if not _coconut_match_temp_26:  #113 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #113 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_27, _coconut.tuple):  #113 (line in Coconut source)
                                    raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #113 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_27) < 1:  #113 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_27),))  #113 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_27[0], _coconut_sentinel)  #113 (line in Coconut source)
                                if _coconut_match_temp_28 is not _coconut_sentinel:  #113 (line in Coconut source)
                                    _coconut_match_set_name_r = _coconut_match_temp_28  #113 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #113 (line in Coconut source)
                            if _coconut_case_match_check_0:  #113 (line in Coconut source)
                                if _coconut_match_set_name_r is not _coconut_sentinel:  #113 (line in Coconut source)
                                    r = _coconut_match_set_name_r  #113 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
                return _coconut_tail_call(Object, _coconut_frozendict({"Right": toJSON(r)}))  #114 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
            _coconut_case_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_case_match_check_0 and not (hasattr(x, "_fields")):  #115 (line in Coconut source)
                _coconut_case_match_check_0 = False  #115 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    assert hasattr(x, "_fields")  #115 (line in Coconut source)
                return _coconut_tail_call(_data_to_json, x)  #116 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
            _coconut_case_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_case_match_check_0 and not ((isinstance)(x, _abc.Mapping)):  #117 (line in Coconut source)
                _coconut_case_match_check_0 = False  #117 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    assert (isinstance)(x, _abc.Mapping)  #117 (line in Coconut source)
                return _coconut_tail_call(_mapping_to_json, x)  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
            _coconut_case_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_case_match_check_0 and not ((isinstance)(x, (frozenset, set))):  #119 (line in Coconut source)
                _coconut_case_match_check_0 = False  #119 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
                if TYPE_CHECKING:  #119 (line in Coconut source)
                    assert (isinstance)(x, (frozenset, set))  #119 (line in Coconut source)
                return _coconut_tail_call(Array, tuple(map(toJSON, _sorted_if_possible(x))))  #120 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #121 (line in Coconut source)
            _coconut_case_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_case_match_check_0 and not ((isinstance)(x, _abc.Iterable) and not (isinstance)(x, (bytes, bytearray))):  #121 (line in Coconut source)
                _coconut_case_match_check_0 = False  #121 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #121 (line in Coconut source)
                if TYPE_CHECKING:  #121 (line in Coconut source)
                    assert (isinstance)(x, _abc.Iterable) and not (isinstance)(x, (bytes, bytearray))  #121 (line in Coconut source)
                return _coconut_tail_call(Array, tuple(map(toJSON, x)))  #122 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #123 (line in Coconut source)
            raise TypeError("no ToJSON instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #124 (line in Coconut source)
        return None  #90 (line in Coconut source)

_coconut_recursive_func_0 = toJSON  #90 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toJSON)  #90 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #127 (line in Coconut source)
    return sorted(xs) if all(((isinstance)(x, (int, float, str)) for x in xs)) else list(xs)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #127 (line in Coconut source)


def _data_to_json(x: T.Any) -> Value:  #131 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #139 (line in Coconut source)
    _coconut_where_fields_0 = _coconut_frozendict({name: toJSON(getattr(x, name)) for name in x._fields})  #140 (line in Coconut source)


    return (String(type(x).__name__) if _coconut_where_base_0 is not None and _all_nullary(_coconut_where_base_0) else Object(_coconut_frozendict({"tag": String(type(x).__name__)}) | _coconut_where_fields_0) if _coconut_where_base_0 is not None else Object(_coconut_where_fields_0))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_to_json)  #131 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #132 (line in Coconut source)
    if all(((isinstance)(k, (str, int)) and not (isinstance)(k, bool) for k in m)):  #143 (line in Coconut source)
        return _coconut_tail_call(Object, _coconut_frozendict({str(k): toJSON(v) for k, v in m.items()}))  #143 (line in Coconut source)
    return _coconut_tail_call(Array, tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items())))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #143 (line in Coconut source)


def _plain(v: Value) -> T.Any:  #150 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #151 (line in Coconut source)
    _coconut_case_match_to_1 = v  #152 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #153 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        items = _coconut_sentinel  #153 (line in Coconut source)
    _coconut_match_temp_29 = Object  #153 (line in Coconut source)
    _coconut_match_temp_30 = _coconut.getattr(_coconut_match_temp_29, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_29)  #153 (line in Coconut source)
    _coconut_case_match_check_1 = True  #153 (line in Coconut source)
    if _coconut_case_match_check_1:  #153 (line in Coconut source)
        _coconut_case_match_check_1 = False  #153 (line in Coconut source)
        if not _coconut_case_match_check_1:  #153 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #153 (line in Coconut source)
            if (_coconut_match_temp_30) and (_coconut.isinstance(_coconut_case_match_to_1, Object)):  #153 (line in Coconut source)
                if TYPE_CHECKING:  #153 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_case_match_to_1  #153 (line in Coconut source)
                else:  #153 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #153 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_31) >= 1:  #153 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_match_temp_31[0]  #153 (line in Coconut source)
                    _coconut_match_temp_32 = (_coconut.len(_coconut_match_temp_31) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_31) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_31[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_31) == 1  #153 (line in Coconut source)
                    if _coconut_match_temp_32:  #153 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #153 (line in Coconut source)
            if _coconut_case_match_check_1:  #153 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #153 (line in Coconut source)
                    items = _coconut_match_set_name_items  #153 (line in Coconut source)

        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #153 (line in Coconut source)
            if (not _coconut_match_temp_30) and (_coconut.isinstance(_coconut_case_match_to_1, Object)):  #153 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_self_match(Object, _coconut_case_match_to_1)  # type: _coconut.bool  #153 (line in Coconut source)
                _coconut_case_match_check_1 = True  #153 (line in Coconut source)
            if _coconut_case_match_check_1:  #153 (line in Coconut source)
                _coconut_case_match_check_1 = False  #153 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #153 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #153 (line in Coconut source)
                    if _coconut_match_temp_33:  #153 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_case_match_to_1  #153 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #153 (line in Coconut source)
                    if _coconut_case_match_check_1:  #153 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #153 (line in Coconut source)
                            items = _coconut_match_set_name_items  #153 (line in Coconut source)

                if not _coconut_case_match_check_1:  #153 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #153 (line in Coconut source)
                    if not _coconut_match_temp_33:  #153 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #153 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_34, _coconut.tuple):  #153 (line in Coconut source)
                            raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #153 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_34) < 1:  #153 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_34),))  #153 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_34[0], _coconut_sentinel)  #153 (line in Coconut source)
                        if _coconut_match_temp_35 is not _coconut_sentinel:  #153 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_35  #153 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #153 (line in Coconut source)
                    if _coconut_case_match_check_1:  #153 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #153 (line in Coconut source)
                            items = _coconut_match_set_name_items  #153 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #153 (line in Coconut source)
        return {k: _plain(item) for k, item in items.items()}  #154 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            elems = _coconut_sentinel  #155 (line in Coconut source)
        _coconut_match_temp_36 = Array  #155 (line in Coconut source)
        _coconut_match_temp_37 = _coconut.getattr(_coconut_match_temp_36, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_36)  #155 (line in Coconut source)
        _coconut_case_match_check_1 = True  #155 (line in Coconut source)
        if _coconut_case_match_check_1:  #155 (line in Coconut source)
            _coconut_case_match_check_1 = False  #155 (line in Coconut source)
            if not _coconut_case_match_check_1:  #155 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #155 (line in Coconut source)
                if (_coconut_match_temp_37) and (_coconut.isinstance(_coconut_case_match_to_1, Array)):  #155 (line in Coconut source)
                    if TYPE_CHECKING:  #155 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_case_match_to_1  #155 (line in Coconut source)
                    else:  #155 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #155 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_38) >= 1:  #155 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_38[0]  #155 (line in Coconut source)
                        _coconut_match_temp_39 = (_coconut.len(_coconut_match_temp_38) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_38) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_38[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_38) == 1  #155 (line in Coconut source)
                        if _coconut_match_temp_39:  #155 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #155 (line in Coconut source)
                if _coconut_case_match_check_1:  #155 (line in Coconut source)
                    if _coconut_match_set_name_elems is not _coconut_sentinel:  #155 (line in Coconut source)
                        elems = _coconut_match_set_name_elems  #155 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #155 (line in Coconut source)
                if (not _coconut_match_temp_37) and (_coconut.isinstance(_coconut_case_match_to_1, Array)):  #155 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_self_match(Array, _coconut_case_match_to_1)  # type: _coconut.bool  #155 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #155 (line in Coconut source)
                if _coconut_case_match_check_1:  #155 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #155 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #155 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_sentinel  #155 (line in Coconut source)
                        if _coconut_match_temp_40:  #155 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_case_match_to_1  #155 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #155 (line in Coconut source)
                        if _coconut_case_match_check_1:  #155 (line in Coconut source)
                            if _coconut_match_set_name_elems is not _coconut_sentinel:  #155 (line in Coconut source)
                                elems = _coconut_match_set_name_elems  #155 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #155 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_sentinel  #155 (line in Coconut source)
                        if not _coconut_match_temp_40:  #155 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut.getattr(Array, '__match_args__', ())  # type: _coconut.typing.Any  #155 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_41, _coconut.tuple):  #155 (line in Coconut source)
                                raise _coconut.TypeError("Array.__match_args__ must be a tuple")  #155 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_41) < 1:  #155 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Array' only supports %s)" % (_coconut.len(_coconut_match_temp_41),))  #155 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_41[0], _coconut_sentinel)  #155 (line in Coconut source)
                            if _coconut_match_temp_42 is not _coconut_sentinel:  #155 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_42  #155 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #155 (line in Coconut source)
                        if _coconut_case_match_check_1:  #155 (line in Coconut source)
                            if _coconut_match_set_name_elems is not _coconut_sentinel:  #155 (line in Coconut source)
                                elems = _coconut_match_set_name_elems  #155 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #155 (line in Coconut source)
            return [_plain(e) for e in elems]  #156 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #157 (line in Coconut source)
        if TYPE_CHECKING:  #157 (line in Coconut source)
            text = _coconut_sentinel  #157 (line in Coconut source)
        _coconut_match_temp_43 = String  #157 (line in Coconut source)
        _coconut_match_temp_44 = _coconut.getattr(_coconut_match_temp_43, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_43)  #157 (line in Coconut source)
        _coconut_case_match_check_1 = True  #157 (line in Coconut source)
        if _coconut_case_match_check_1:  #157 (line in Coconut source)
            _coconut_case_match_check_1 = False  #157 (line in Coconut source)
            if not _coconut_case_match_check_1:  #157 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #157 (line in Coconut source)
                if (_coconut_match_temp_44) and (_coconut.isinstance(_coconut_case_match_to_1, String)):  #157 (line in Coconut source)
                    if TYPE_CHECKING:  #157 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_case_match_to_1  #157 (line in Coconut source)
                    else:  #157 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #157 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_45) >= 1:  #157 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_45[0]  #157 (line in Coconut source)
                        _coconut_match_temp_46 = (_coconut.len(_coconut_match_temp_45) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_45) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_45[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_45) == 1  #157 (line in Coconut source)
                        if _coconut_match_temp_46:  #157 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #157 (line in Coconut source)
                if _coconut_case_match_check_1:  #157 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #157 (line in Coconut source)
                        text = _coconut_match_set_name_text  #157 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #157 (line in Coconut source)
                if (not _coconut_match_temp_44) and (_coconut.isinstance(_coconut_case_match_to_1, String)):  #157 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_self_match(String, _coconut_case_match_to_1)  # type: _coconut.bool  #157 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #157 (line in Coconut source)
                if _coconut_case_match_check_1:  #157 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #157 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #157 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #157 (line in Coconut source)
                        if _coconut_match_temp_47:  #157 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_case_match_to_1  #157 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #157 (line in Coconut source)
                        if _coconut_case_match_check_1:  #157 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #157 (line in Coconut source)
                                text = _coconut_match_set_name_text  #157 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #157 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #157 (line in Coconut source)
                        if not _coconut_match_temp_47:  #157 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #157 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_48, _coconut.tuple):  #157 (line in Coconut source)
                                raise _coconut.TypeError("String.__match_args__ must be a tuple")  #157 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_48) < 1:  #157 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_48),))  #157 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_48[0], _coconut_sentinel)  #157 (line in Coconut source)
                            if _coconut_match_temp_49 is not _coconut_sentinel:  #157 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_49  #157 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #157 (line in Coconut source)
                        if _coconut_case_match_check_1:  #157 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #157 (line in Coconut source)
                                text = _coconut_match_set_name_text  #157 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #157 (line in Coconut source)
            return text  #158 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            n = _coconut_sentinel  #159 (line in Coconut source)
        _coconut_match_temp_50 = Number  #159 (line in Coconut source)
        _coconut_match_temp_51 = _coconut.getattr(_coconut_match_temp_50, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_50)  #159 (line in Coconut source)
        _coconut_case_match_check_1 = True  #159 (line in Coconut source)
        if _coconut_case_match_check_1:  #159 (line in Coconut source)
            _coconut_case_match_check_1 = False  #159 (line in Coconut source)
            if not _coconut_case_match_check_1:  #159 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #159 (line in Coconut source)
                if (_coconut_match_temp_51) and (_coconut.isinstance(_coconut_case_match_to_1, Number)):  #159 (line in Coconut source)
                    if TYPE_CHECKING:  #159 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_case_match_to_1  #159 (line in Coconut source)
                    else:  #159 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #159 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_52) >= 1:  #159 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_52[0]  #159 (line in Coconut source)
                        _coconut_match_temp_53 = (_coconut.len(_coconut_match_temp_52) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_52) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_52[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_52) == 1  #159 (line in Coconut source)
                        if _coconut_match_temp_53:  #159 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #159 (line in Coconut source)
                if _coconut_case_match_check_1:  #159 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #159 (line in Coconut source)
                        n = _coconut_match_set_name_n  #159 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #159 (line in Coconut source)
                if (not _coconut_match_temp_51) and (_coconut.isinstance(_coconut_case_match_to_1, Number)):  #159 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_self_match(Number, _coconut_case_match_to_1)  # type: _coconut.bool  #159 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #159 (line in Coconut source)
                if _coconut_case_match_check_1:  #159 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #159 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #159 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #159 (line in Coconut source)
                        if _coconut_match_temp_54:  #159 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_case_match_to_1  #159 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #159 (line in Coconut source)
                        if _coconut_case_match_check_1:  #159 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #159 (line in Coconut source)
                                n = _coconut_match_set_name_n  #159 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #159 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #159 (line in Coconut source)
                        if not _coconut_match_temp_54:  #159 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #159 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_55, _coconut.tuple):  #159 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #159 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_55) < 1:  #159 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_55),))  #159 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_55[0], _coconut_sentinel)  #159 (line in Coconut source)
                            if _coconut_match_temp_56 is not _coconut_sentinel:  #159 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_56  #159 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #159 (line in Coconut source)
                        if _coconut_case_match_check_1:  #159 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #159 (line in Coconut source)
                                n = _coconut_match_set_name_n  #159 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #159 (line in Coconut source)
            return n  #160 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #161 (line in Coconut source)
        if TYPE_CHECKING:  #161 (line in Coconut source)
            b = _coconut_sentinel  #161 (line in Coconut source)
        _coconut_match_temp_57 = Bool  #161 (line in Coconut source)
        _coconut_match_temp_58 = _coconut.getattr(_coconut_match_temp_57, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_57)  #161 (line in Coconut source)
        _coconut_case_match_check_1 = True  #161 (line in Coconut source)
        if _coconut_case_match_check_1:  #161 (line in Coconut source)
            _coconut_case_match_check_1 = False  #161 (line in Coconut source)
            if not _coconut_case_match_check_1:  #161 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #161 (line in Coconut source)
                if (_coconut_match_temp_58) and (_coconut.isinstance(_coconut_case_match_to_1, Bool)):  #161 (line in Coconut source)
                    if TYPE_CHECKING:  #161 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_case_match_to_1  #161 (line in Coconut source)
                    else:  #161 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #161 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_59) >= 1:  #161 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_59[0]  #161 (line in Coconut source)
                        _coconut_match_temp_60 = (_coconut.len(_coconut_match_temp_59) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_59) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_59[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_59) == 1  #161 (line in Coconut source)
                        if _coconut_match_temp_60:  #161 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #161 (line in Coconut source)
                if _coconut_case_match_check_1:  #161 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #161 (line in Coconut source)
                        b = _coconut_match_set_name_b  #161 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #161 (line in Coconut source)
                if (not _coconut_match_temp_58) and (_coconut.isinstance(_coconut_case_match_to_1, Bool)):  #161 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_self_match(Bool, _coconut_case_match_to_1)  # type: _coconut.bool  #161 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #161 (line in Coconut source)
                if _coconut_case_match_check_1:  #161 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #161 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #161 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #161 (line in Coconut source)
                        if _coconut_match_temp_61:  #161 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_case_match_to_1  #161 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #161 (line in Coconut source)
                        if _coconut_case_match_check_1:  #161 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #161 (line in Coconut source)
                                b = _coconut_match_set_name_b  #161 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #161 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #161 (line in Coconut source)
                        if not _coconut_match_temp_61:  #161 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut.getattr(Bool, '__match_args__', ())  # type: _coconut.typing.Any  #161 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_62, _coconut.tuple):  #161 (line in Coconut source)
                                raise _coconut.TypeError("Bool.__match_args__ must be a tuple")  #161 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_62) < 1:  #161 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Bool' only supports %s)" % (_coconut.len(_coconut_match_temp_62),))  #161 (line in Coconut source)
                            _coconut_match_temp_63 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_62[0], _coconut_sentinel)  #161 (line in Coconut source)
                            if _coconut_match_temp_63 is not _coconut_sentinel:  #161 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_63  #161 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #161 (line in Coconut source)
                        if _coconut_case_match_check_1:  #161 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #161 (line in Coconut source)
                                b = _coconut_match_set_name_b  #161 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #161 (line in Coconut source)
            return b  #162 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #163 (line in Coconut source)
        return None  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #150 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _from_plain(x: T.Any) -> Value:  #167 (line in Coconut source)
    """The Value for json.loads's result."""  #168 (line in Coconut source)
    _coconut_case_match_to_2 = x  #169 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #170 (line in Coconut source)
    if _coconut_case_match_to_2 is None:  #170 (line in Coconut source)
        _coconut_case_match_check_2 = True  #170 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #170 (line in Coconut source)
        return _coconut_tail_call(Null)  #171 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #172 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, bool):  #172 (line in Coconut source)
            _coconut_match_temp_64 = _coconut_self_match(bool, _coconut_case_match_to_2)  # type: _coconut.bool  #172 (line in Coconut source)
            _coconut_case_match_check_2 = True  #172 (line in Coconut source)
        if _coconut_case_match_check_2:  #172 (line in Coconut source)
            _coconut_case_match_check_2 = False  #172 (line in Coconut source)
            if not _coconut_case_match_check_2:  #172 (line in Coconut source)
                if _coconut_match_temp_64:  #172 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #172 (line in Coconut source)

            if not _coconut_case_match_check_2:  #172 (line in Coconut source)
                if not _coconut_match_temp_64:  #172 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #172 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_65, _coconut.tuple):  #172 (line in Coconut source)
                        raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #172 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_65) < 0:  #172 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_65),))  #172 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #172 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #172 (line in Coconut source)
            return _coconut_tail_call(Bool, x)  #173 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #174 (line in Coconut source)
        _coconut_case_match_check_2 = True  #174 (line in Coconut source)
        if _coconut_case_match_check_2:  #174 (line in Coconut source)
            _coconut_case_match_check_2 = False  #174 (line in Coconut source)
            if not _coconut_case_match_check_2:  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, int):  #174 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_self_match(int, _coconut_case_match_to_2)  # type: _coconut.bool  #174 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #174 (line in Coconut source)
                if _coconut_case_match_check_2:  #174 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #174 (line in Coconut source)
                    if not _coconut_case_match_check_2:  #174 (line in Coconut source)
                        if _coconut_match_temp_66:  #174 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #174 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #174 (line in Coconut source)
                        if not _coconut_match_temp_66:  #174 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut.getattr(int, '__match_args__', ())  # type: _coconut.typing.Any  #174 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_67, _coconut.tuple):  #174 (line in Coconut source)
                                raise _coconut.TypeError("int.__match_args__ must be a tuple")  #174 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_67) < 0:  #174 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'int' only supports %s)" % (_coconut.len(_coconut_match_temp_67),))  #174 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #174 (line in Coconut source)



            if not _coconut_case_match_check_2:  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, float):  #174 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_self_match(float, _coconut_case_match_to_2)  # type: _coconut.bool  #174 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #174 (line in Coconut source)
                if _coconut_case_match_check_2:  #174 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #174 (line in Coconut source)
                    if not _coconut_case_match_check_2:  #174 (line in Coconut source)
                        if _coconut_match_temp_68:  #174 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #174 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #174 (line in Coconut source)
                        if not _coconut_match_temp_68:  #174 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut.getattr(float, '__match_args__', ())  # type: _coconut.typing.Any  #174 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_69, _coconut.tuple):  #174 (line in Coconut source)
                                raise _coconut.TypeError("float.__match_args__ must be a tuple")  #174 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_69) < 0:  #174 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'float' only supports %s)" % (_coconut.len(_coconut_match_temp_69),))  #174 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #174 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #174 (line in Coconut source)
            return _coconut_tail_call(Number, x)  #175 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #176 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, str):  #176 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_self_match(str, _coconut_case_match_to_2)  # type: _coconut.bool  #176 (line in Coconut source)
            _coconut_case_match_check_2 = True  #176 (line in Coconut source)
        if _coconut_case_match_check_2:  #176 (line in Coconut source)
            _coconut_case_match_check_2 = False  #176 (line in Coconut source)
            if not _coconut_case_match_check_2:  #176 (line in Coconut source)
                if _coconut_match_temp_70:  #176 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #176 (line in Coconut source)

            if not _coconut_case_match_check_2:  #176 (line in Coconut source)
                if not _coconut_match_temp_70:  #176 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut.getattr(str, '__match_args__', ())  # type: _coconut.typing.Any  #176 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_71, _coconut.tuple):  #176 (line in Coconut source)
                        raise _coconut.TypeError("str.__match_args__ must be a tuple")  #176 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_71) < 0:  #176 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'str' only supports %s)" % (_coconut.len(_coconut_match_temp_71),))  #176 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #176 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #176 (line in Coconut source)
            return _coconut_tail_call(String, x)  #177 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #178 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, list):  #178 (line in Coconut source)
            _coconut_match_temp_72 = _coconut_self_match(list, _coconut_case_match_to_2)  # type: _coconut.bool  #178 (line in Coconut source)
            _coconut_case_match_check_2 = True  #178 (line in Coconut source)
        if _coconut_case_match_check_2:  #178 (line in Coconut source)
            _coconut_case_match_check_2 = False  #178 (line in Coconut source)
            if not _coconut_case_match_check_2:  #178 (line in Coconut source)
                if _coconut_match_temp_72:  #178 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #178 (line in Coconut source)

            if not _coconut_case_match_check_2:  #178 (line in Coconut source)
                if not _coconut_match_temp_72:  #178 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut.getattr(list, '__match_args__', ())  # type: _coconut.typing.Any  #178 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_73, _coconut.tuple):  #178 (line in Coconut source)
                        raise _coconut.TypeError("list.__match_args__ must be a tuple")  #178 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_73) < 0:  #178 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'list' only supports %s)" % (_coconut.len(_coconut_match_temp_73),))  #178 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #178 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #178 (line in Coconut source)
            return _coconut_tail_call(Array, tuple(map(_from_plain, x)))  #179 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #180 (line in Coconut source)
        return _coconut_tail_call(Object, _coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #167 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #184 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #189 (line in Coconut source)
    return _coconut_tail_call(_json.dumps(_plain(toJSON(x)), separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode, "utf-8")  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #184 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #193 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #197 (line in Coconut source)
    return _coconut_tail_call(_json.dumps(_plain(toJSON(x)), indent=indent, ensure_ascii=False, allow_nan=False).encode, "utf-8")  #198 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #193 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #204 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #207 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #204 (line in Coconut source)
_coconut_union_Result.__name__ = _coconut_union_Result.__qualname__ = _coconut_py_str('Result')  #204 (line in Coconut source)
class Error(_coconut_union_Result, _coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.union_variant):  #208 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('msg',)  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)

class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("x", 'T.Any')]), _coconut.union_variant):  #209 (line in Coconut source)
    __slots__ = ()  #209 (line in Coconut source)
    _coconut_is_data = True  #209 (line in Coconut source)
    __match_args__ = ('x',)  #209 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #209 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #209 (line in Coconut source)
    def __eq__(self, other):  #209 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #209 (line in Coconut source)
    def __hash__(self):  #209 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #209 (line in Coconut source)
    if not TYPE_CHECKING:  #209 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #209 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #209 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #209 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #209 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #209 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #209 (line in Coconut source)



if TYPE_CHECKING:  #204 (line in Coconut source)
    Result = Error | Success  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    Result = _coconut_union_Result  #204 (line in Coconut source)

def _type_name(tp: T.Any) -> str:  #212 (line in Coconut source)
    return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #212 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #216 (line in Coconut source)
    return _coconut_tail_call(Left, "parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(tp_name), _coconut_format_1=(expected), _coconut_format_2=(_value_type_name(v))))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #216 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #220 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #221 (line in Coconut source)
    values: T.List[T.Any] = []  #222 (line in Coconut source)
    for r in results:  #223 (line in Coconut source)
        if (isinstance)(r, Left):  #224 (line in Coconut source)
            return r  #225 (line in Coconut source)
        values.append(r.x)  # NOQA (collecting the results)  #226 (line in Coconut source)
    return _coconut_tail_call(Right, values)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #220 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #230 (line in Coconut source)
# prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #232 (line in Coconut source)
        return _coconut_tail_call(Left, path + _path_sep(result.x))  #232 (line in Coconut source)
    return result  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #230 (line in Coconut source)


def _path_sep(msg: str) -> str:  #235 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #235 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _type_hints(cls: T.Any) -> T.Dict[str, T.Any]:  #239 (line in Coconut source)
    if hasattr(cls, "__annotations__"):  #240 (line in Coconut source)
        return _coconut_tail_call(T.get_type_hints, cls)  #240 (line in Coconut source)
    return {}  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_hints)  #239 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #243 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #245 (line in Coconut source)


    return _coconut_where_origin_0 is Maybe or _coconut_where_origin_0 is Just or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #243 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _parse(tp: T.Any, v: Value) -> Either:  #248 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #249 (line in Coconut source)
    origin, args = type_parts(tp)  #250 (line in Coconut source)
    if origin is Value or (isinstance)(origin, type) and issubclass(origin, Value):  #251 (line in Coconut source)
        if (isinstance)(v, origin):  #252 (line in Coconut source)
            return _coconut_tail_call(Right, v)  #252 (line in Coconut source)
        return _coconut_tail_call(_mismatch, _type_name(origin), origin.__name__, v)  #252 (line in Coconut source)
    if hasattr(origin, "__parseJSON__"):  #253 (line in Coconut source)
        return _coconut_tail_call(origin.__parseJSON__, v, *args)  #254 (line in Coconut source)
    _coconut_case_match_to_3 = v  #255 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #256 (line in Coconut source)
    _coconut_case_match_check_3 = True  #256 (line in Coconut source)
    if _coconut_case_match_check_3 and not (origin is T.Any or origin is object):  #256 (line in Coconut source)
        _coconut_case_match_check_3 = False  #256 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            assert origin is T.Any or origin is object  #256 (line in Coconut source)
        return _coconut_tail_call(Right, _plain(v))  #257 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #258 (line in Coconut source)
        _coconut_match_temp_74 = Null  #258 (line in Coconut source)
        _coconut_match_temp_75 = _coconut.getattr(_coconut_match_temp_74, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_74)  #258 (line in Coconut source)
        _coconut_case_match_check_3 = True  #258 (line in Coconut source)
        if _coconut_case_match_check_3:  #258 (line in Coconut source)
            _coconut_case_match_check_3 = False  #258 (line in Coconut source)
            if not _coconut_case_match_check_3:  #258 (line in Coconut source)
                if (_coconut_match_temp_75) and (_coconut.isinstance(_coconut_case_match_to_3, Null)):  #258 (line in Coconut source)
                    _coconut_match_temp_76 = (_coconut_tuple_len(_coconut_case_match_to_3) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_3) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_3, i) == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_3) == 0  #258 (line in Coconut source)
                    if _coconut_match_temp_76:  #258 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #258 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #258 (line in Coconut source)
                if (not _coconut_match_temp_75) and (_coconut.isinstance(_coconut_case_match_to_3, Null)):  #258 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_self_match(Null, _coconut_case_match_to_3)  # type: _coconut.bool  #258 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #258 (line in Coconut source)
                if _coconut_case_match_check_3:  #258 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #258 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #258 (line in Coconut source)
                        if _coconut_match_temp_77:  #258 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #258 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #258 (line in Coconut source)
                        if not _coconut_match_temp_77:  #258 (line in Coconut source)
                            _coconut_match_temp_78 = _coconut.getattr(Null, '__match_args__', ())  # type: _coconut.typing.Any  #258 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_78, _coconut.tuple):  #258 (line in Coconut source)
                                raise _coconut.TypeError("Null.__match_args__ must be a tuple")  #258 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_78) < 0:  #258 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Null' only supports %s)" % (_coconut.len(_coconut_match_temp_78),))  #258 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #258 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is type(None) or tp is None):  #258 (line in Coconut source)
            _coconut_case_match_check_3 = False  #258 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                assert origin is type(None) or tp is None  #258 (line in Coconut source)
            return _coconut_tail_call(Right, None)  #259 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #260 (line in Coconut source)
        _coconut_case_match_check_3 = True  #260 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is type(None) or tp is None):  #260 (line in Coconut source)
            _coconut_case_match_check_3 = False  #260 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                assert origin is type(None) or tp is None  #260 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "()", "Null", v)  #261 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #262 (line in Coconut source)
        if TYPE_CHECKING:  #262 (line in Coconut source)
            b = _coconut_sentinel  #262 (line in Coconut source)
        _coconut_match_temp_79 = Bool  #262 (line in Coconut source)
        _coconut_match_temp_80 = _coconut.getattr(_coconut_match_temp_79, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_79)  #262 (line in Coconut source)
        _coconut_case_match_check_3 = True  #262 (line in Coconut source)
        if _coconut_case_match_check_3:  #262 (line in Coconut source)
            _coconut_case_match_check_3 = False  #262 (line in Coconut source)
            if not _coconut_case_match_check_3:  #262 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #262 (line in Coconut source)
                if (_coconut_match_temp_80) and (_coconut.isinstance(_coconut_case_match_to_3, Bool)):  #262 (line in Coconut source)
                    if TYPE_CHECKING:  #262 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_case_match_to_3  #262 (line in Coconut source)
                    else:  #262 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #262 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_81) >= 1:  #262 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_81[0]  #262 (line in Coconut source)
                        _coconut_match_temp_82 = (_coconut.len(_coconut_match_temp_81) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_81) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_81[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_81) == 1  #262 (line in Coconut source)
                        if _coconut_match_temp_82:  #262 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #262 (line in Coconut source)
                if _coconut_case_match_check_3:  #262 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #262 (line in Coconut source)
                        b = _coconut_match_set_name_b  #262 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #262 (line in Coconut source)
                if (not _coconut_match_temp_80) and (_coconut.isinstance(_coconut_case_match_to_3, Bool)):  #262 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_self_match(Bool, _coconut_case_match_to_3)  # type: _coconut.bool  #262 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #262 (line in Coconut source)
                if _coconut_case_match_check_3:  #262 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #262 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #262 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #262 (line in Coconut source)
                        if _coconut_match_temp_83:  #262 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_case_match_to_3  #262 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #262 (line in Coconut source)
                        if _coconut_case_match_check_3:  #262 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #262 (line in Coconut source)
                                b = _coconut_match_set_name_b  #262 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #262 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #262 (line in Coconut source)
                        if not _coconut_match_temp_83:  #262 (line in Coconut source)
                            _coconut_match_temp_84 = _coconut.getattr(Bool, '__match_args__', ())  # type: _coconut.typing.Any  #262 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_84, _coconut.tuple):  #262 (line in Coconut source)
                                raise _coconut.TypeError("Bool.__match_args__ must be a tuple")  #262 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_84) < 1:  #262 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Bool' only supports %s)" % (_coconut.len(_coconut_match_temp_84),))  #262 (line in Coconut source)
                            _coconut_match_temp_85 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_84[0], _coconut_sentinel)  #262 (line in Coconut source)
                            if _coconut_match_temp_85 is not _coconut_sentinel:  #262 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_85  #262 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #262 (line in Coconut source)
                        if _coconut_case_match_check_3:  #262 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #262 (line in Coconut source)
                                b = _coconut_match_set_name_b  #262 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is bool):  #262 (line in Coconut source)
            _coconut_case_match_check_3 = False  #262 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                assert origin is bool  #262 (line in Coconut source)
            return _coconut_tail_call(Right, b)  #263 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #264 (line in Coconut source)
        _coconut_case_match_check_3 = True  #264 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is bool):  #264 (line in Coconut source)
            _coconut_case_match_check_3 = False  #264 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                assert origin is bool  #264 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Bool", "Bool", v)  #265 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #266 (line in Coconut source)
        if TYPE_CHECKING:  #266 (line in Coconut source)
            n = _coconut_sentinel  #266 (line in Coconut source)
        _coconut_match_temp_86 = Number  #266 (line in Coconut source)
        _coconut_match_temp_87 = _coconut.getattr(_coconut_match_temp_86, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_86, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_86)  #266 (line in Coconut source)
        _coconut_case_match_check_3 = True  #266 (line in Coconut source)
        if _coconut_case_match_check_3:  #266 (line in Coconut source)
            _coconut_case_match_check_3 = False  #266 (line in Coconut source)
            if not _coconut_case_match_check_3:  #266 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #266 (line in Coconut source)
                if (_coconut_match_temp_87) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #266 (line in Coconut source)
                    if TYPE_CHECKING:  #266 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_case_match_to_3  #266 (line in Coconut source)
                    else:  #266 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #266 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_88) >= 1:  #266 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_88[0]  #266 (line in Coconut source)
                        _coconut_match_temp_89 = (_coconut.len(_coconut_match_temp_88) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_88) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_88[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_88) == 1  #266 (line in Coconut source)
                        if _coconut_match_temp_89:  #266 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #266 (line in Coconut source)
                if _coconut_case_match_check_3:  #266 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #266 (line in Coconut source)
                        n = _coconut_match_set_name_n  #266 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #266 (line in Coconut source)
                if (not _coconut_match_temp_87) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #266 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_self_match(Number, _coconut_case_match_to_3)  # type: _coconut.bool  #266 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #266 (line in Coconut source)
                if _coconut_case_match_check_3:  #266 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #266 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #266 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #266 (line in Coconut source)
                        if _coconut_match_temp_90:  #266 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_case_match_to_3  #266 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #266 (line in Coconut source)
                        if _coconut_case_match_check_3:  #266 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #266 (line in Coconut source)
                                n = _coconut_match_set_name_n  #266 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #266 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #266 (line in Coconut source)
                        if not _coconut_match_temp_90:  #266 (line in Coconut source)
                            _coconut_match_temp_91 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #266 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_91, _coconut.tuple):  #266 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #266 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_91) < 1:  #266 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_91),))  #266 (line in Coconut source)
                            _coconut_match_temp_92 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_91[0], _coconut_sentinel)  #266 (line in Coconut source)
                            if _coconut_match_temp_92 is not _coconut_sentinel:  #266 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_92  #266 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #266 (line in Coconut source)
                        if _coconut_case_match_check_3:  #266 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #266 (line in Coconut source)
                                n = _coconut_match_set_name_n  #266 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is int and ((isinstance)(n, int) or n == int(n))):  #266 (line in Coconut source)
            _coconut_case_match_check_3 = False  #266 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #266 (line in Coconut source)
            if TYPE_CHECKING:  #266 (line in Coconut source)
                assert origin is int and ((isinstance)(n, int) or n == int(n))  #266 (line in Coconut source)
            return _coconut_tail_call(Right, int(n))  #267 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            m = _coconut_sentinel  #268 (line in Coconut source)
        _coconut_match_temp_93 = Number  #268 (line in Coconut source)
        _coconut_match_temp_94 = _coconut.getattr(_coconut_match_temp_93, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_93, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_93)  #268 (line in Coconut source)
        _coconut_case_match_check_3 = True  #268 (line in Coconut source)
        if _coconut_case_match_check_3:  #268 (line in Coconut source)
            _coconut_case_match_check_3 = False  #268 (line in Coconut source)
            if not _coconut_case_match_check_3:  #268 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #268 (line in Coconut source)
                if (_coconut_match_temp_94) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #268 (line in Coconut source)
                    if TYPE_CHECKING:  #268 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_case_match_to_3  #268 (line in Coconut source)
                    else:  #268 (line in Coconut source)
                        _coconut_match_temp_95 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #268 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_95) >= 1:  #268 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_95[0]  #268 (line in Coconut source)
                        _coconut_match_temp_96 = (_coconut.len(_coconut_match_temp_95) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_95) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_95[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_95) == 1  #268 (line in Coconut source)
                        if _coconut_match_temp_96:  #268 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #268 (line in Coconut source)
                if _coconut_case_match_check_3:  #268 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #268 (line in Coconut source)
                        m = _coconut_match_set_name_m  #268 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #268 (line in Coconut source)
                if (not _coconut_match_temp_94) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #268 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_self_match(Number, _coconut_case_match_to_3)  # type: _coconut.bool  #268 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #268 (line in Coconut source)
                if _coconut_case_match_check_3:  #268 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #268 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #268 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_sentinel  #268 (line in Coconut source)
                        if _coconut_match_temp_97:  #268 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_case_match_to_3  #268 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #268 (line in Coconut source)
                        if _coconut_case_match_check_3:  #268 (line in Coconut source)
                            if _coconut_match_set_name_m is not _coconut_sentinel:  #268 (line in Coconut source)
                                m = _coconut_match_set_name_m  #268 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #268 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_sentinel  #268 (line in Coconut source)
                        if not _coconut_match_temp_97:  #268 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #268 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_98, _coconut.tuple):  #268 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #268 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_98) < 1:  #268 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_98),))  #268 (line in Coconut source)
                            _coconut_match_temp_99 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_98[0], _coconut_sentinel)  #268 (line in Coconut source)
                            if _coconut_match_temp_99 is not _coconut_sentinel:  #268 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_99  #268 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #268 (line in Coconut source)
                        if _coconut_case_match_check_3:  #268 (line in Coconut source)
                            if _coconut_match_set_name_m is not _coconut_sentinel:  #268 (line in Coconut source)
                                m = _coconut_match_set_name_m  #268 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is int):  #268 (line in Coconut source)
            _coconut_case_match_check_3 = False  #268 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                assert origin is int  #268 (line in Coconut source)
            return _coconut_tail_call(Left, "parsing Int failed, unexpected floating number {_coconut_format_0}".format(_coconut_format_0=(m)))  #269 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #270 (line in Coconut source)
        _coconut_case_match_check_3 = True  #270 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is int):  #270 (line in Coconut source)
            _coconut_case_match_check_3 = False  #270 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                assert origin is int  #270 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Int", "Number", v)  #271 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #272 (line in Coconut source)
        if TYPE_CHECKING:  #272 (line in Coconut source)
            f = _coconut_sentinel  #272 (line in Coconut source)
        _coconut_match_temp_100 = Number  #272 (line in Coconut source)
        _coconut_match_temp_101 = _coconut.getattr(_coconut_match_temp_100, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_100, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_100)  #272 (line in Coconut source)
        _coconut_case_match_check_3 = True  #272 (line in Coconut source)
        if _coconut_case_match_check_3:  #272 (line in Coconut source)
            _coconut_case_match_check_3 = False  #272 (line in Coconut source)
            if not _coconut_case_match_check_3:  #272 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #272 (line in Coconut source)
                if (_coconut_match_temp_101) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #272 (line in Coconut source)
                    if TYPE_CHECKING:  #272 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut_case_match_to_3  #272 (line in Coconut source)
                    else:  #272 (line in Coconut source)
                        _coconut_match_temp_102 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #272 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_102) >= 1:  #272 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_102[0]  #272 (line in Coconut source)
                        _coconut_match_temp_103 = (_coconut.len(_coconut_match_temp_102) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_102) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_102[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_102) == 1  #272 (line in Coconut source)
                        if _coconut_match_temp_103:  #272 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #272 (line in Coconut source)
                if _coconut_case_match_check_3:  #272 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #272 (line in Coconut source)
                        f = _coconut_match_set_name_f  #272 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #272 (line in Coconut source)
                if (not _coconut_match_temp_101) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #272 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_self_match(Number, _coconut_case_match_to_3)  # type: _coconut.bool  #272 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #272 (line in Coconut source)
                if _coconut_case_match_check_3:  #272 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #272 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #272 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_sentinel  #272 (line in Coconut source)
                        if _coconut_match_temp_104:  #272 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_case_match_to_3  #272 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #272 (line in Coconut source)
                        if _coconut_case_match_check_3:  #272 (line in Coconut source)
                            if _coconut_match_set_name_f is not _coconut_sentinel:  #272 (line in Coconut source)
                                f = _coconut_match_set_name_f  #272 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #272 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_sentinel  #272 (line in Coconut source)
                        if not _coconut_match_temp_104:  #272 (line in Coconut source)
                            _coconut_match_temp_105 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #272 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_105, _coconut.tuple):  #272 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #272 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_105) < 1:  #272 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_105),))  #272 (line in Coconut source)
                            _coconut_match_temp_106 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_105[0], _coconut_sentinel)  #272 (line in Coconut source)
                            if _coconut_match_temp_106 is not _coconut_sentinel:  #272 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_106  #272 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #272 (line in Coconut source)
                        if _coconut_case_match_check_3:  #272 (line in Coconut source)
                            if _coconut_match_set_name_f is not _coconut_sentinel:  #272 (line in Coconut source)
                                f = _coconut_match_set_name_f  #272 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is float):  #272 (line in Coconut source)
            _coconut_case_match_check_3 = False  #272 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #272 (line in Coconut source)
            if TYPE_CHECKING:  #272 (line in Coconut source)
                assert origin is float  #272 (line in Coconut source)
            return _coconut_tail_call(Right, float(f))  #273 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #274 (line in Coconut source)
        _coconut_case_match_check_3 = True  #274 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is float):  #274 (line in Coconut source)
            _coconut_case_match_check_3 = False  #274 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                assert origin is float  #274 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Double", "Number", v)  #275 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #276 (line in Coconut source)
        if TYPE_CHECKING:  #276 (line in Coconut source)
            text = _coconut_sentinel  #276 (line in Coconut source)
        _coconut_match_temp_107 = String  #276 (line in Coconut source)
        _coconut_match_temp_108 = _coconut.getattr(_coconut_match_temp_107, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_107)  #276 (line in Coconut source)
        _coconut_case_match_check_3 = True  #276 (line in Coconut source)
        if _coconut_case_match_check_3:  #276 (line in Coconut source)
            _coconut_case_match_check_3 = False  #276 (line in Coconut source)
            if not _coconut_case_match_check_3:  #276 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #276 (line in Coconut source)
                if (_coconut_match_temp_108) and (_coconut.isinstance(_coconut_case_match_to_3, String)):  #276 (line in Coconut source)
                    if TYPE_CHECKING:  #276 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_case_match_to_3  #276 (line in Coconut source)
                    else:  #276 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #276 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_109) >= 1:  #276 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_109[0]  #276 (line in Coconut source)
                        _coconut_match_temp_110 = (_coconut.len(_coconut_match_temp_109) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_109) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_109[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_109) == 1  #276 (line in Coconut source)
                        if _coconut_match_temp_110:  #276 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #276 (line in Coconut source)
                if _coconut_case_match_check_3:  #276 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #276 (line in Coconut source)
                        text = _coconut_match_set_name_text  #276 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #276 (line in Coconut source)
                if (not _coconut_match_temp_108) and (_coconut.isinstance(_coconut_case_match_to_3, String)):  #276 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_self_match(String, _coconut_case_match_to_3)  # type: _coconut.bool  #276 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #276 (line in Coconut source)
                if _coconut_case_match_check_3:  #276 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #276 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #276 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #276 (line in Coconut source)
                        if _coconut_match_temp_111:  #276 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_case_match_to_3  #276 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #276 (line in Coconut source)
                        if _coconut_case_match_check_3:  #276 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #276 (line in Coconut source)
                                text = _coconut_match_set_name_text  #276 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #276 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #276 (line in Coconut source)
                        if not _coconut_match_temp_111:  #276 (line in Coconut source)
                            _coconut_match_temp_112 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #276 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_112, _coconut.tuple):  #276 (line in Coconut source)
                                raise _coconut.TypeError("String.__match_args__ must be a tuple")  #276 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_112) < 1:  #276 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_112),))  #276 (line in Coconut source)
                            _coconut_match_temp_113 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_112[0], _coconut_sentinel)  #276 (line in Coconut source)
                            if _coconut_match_temp_113 is not _coconut_sentinel:  #276 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_113  #276 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #276 (line in Coconut source)
                        if _coconut_case_match_check_3:  #276 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #276 (line in Coconut source)
                                text = _coconut_match_set_name_text  #276 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is str):  #276 (line in Coconut source)
            _coconut_case_match_check_3 = False  #276 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                assert origin is str  #276 (line in Coconut source)
            return _coconut_tail_call(Right, text)  #277 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #278 (line in Coconut source)
        _coconut_case_match_check_3 = True  #278 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is str):  #278 (line in Coconut source)
            _coconut_case_match_check_3 = False  #278 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                assert origin is str  #278 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Text", "String", v)  #279 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #280 (line in Coconut source)
        _coconut_case_match_check_3 = True  #280 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is T.Union):  #280 (line in Coconut source)
            _coconut_case_match_check_3 = False  #280 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                assert origin is T.Union  #280 (line in Coconut source)
            return _coconut_tail_call(_parse_union, tp, args, v)  #281 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #282 (line in Coconut source)
        _coconut_case_match_check_3 = True  #282 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is Maybe or origin is Just):  #282 (line in Coconut source)
            _coconut_case_match_check_3 = False  #282 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                assert origin is Maybe or origin is Just  #282 (line in Coconut source)
            if (isinstance)(v, Null):  #283 (line in Coconut source)
                return _coconut_tail_call(Right, nothing)  #283 (line in Coconut source)
            return (fmap)(Just, _parse(args[0] if args else T.Any, v))  #283 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #284 (line in Coconut source)
        if TYPE_CHECKING:  #284 (line in Coconut source)
            items = _coconut_sentinel  #284 (line in Coconut source)
        _coconut_match_temp_114 = Object  #284 (line in Coconut source)
        _coconut_match_temp_115 = _coconut.getattr(_coconut_match_temp_114, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_114, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_114)  #284 (line in Coconut source)
        _coconut_case_match_check_3 = True  #284 (line in Coconut source)
        if _coconut_case_match_check_3:  #284 (line in Coconut source)
            _coconut_case_match_check_3 = False  #284 (line in Coconut source)
            if not _coconut_case_match_check_3:  #284 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #284 (line in Coconut source)
                if (_coconut_match_temp_115) and (_coconut.isinstance(_coconut_case_match_to_3, Object)):  #284 (line in Coconut source)
                    if TYPE_CHECKING:  #284 (line in Coconut source)
                        _coconut_match_temp_116 = _coconut_case_match_to_3  #284 (line in Coconut source)
                    else:  #284 (line in Coconut source)
                        _coconut_match_temp_116 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #284 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_116) >= 1:  #284 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_116[0]  #284 (line in Coconut source)
                        _coconut_match_temp_117 = (_coconut.len(_coconut_match_temp_116) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_116) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_116[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_116) == 1  #284 (line in Coconut source)
                        if _coconut_match_temp_117:  #284 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #284 (line in Coconut source)
                if _coconut_case_match_check_3:  #284 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #284 (line in Coconut source)
                        items = _coconut_match_set_name_items  #284 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #284 (line in Coconut source)
                if (not _coconut_match_temp_115) and (_coconut.isinstance(_coconut_case_match_to_3, Object)):  #284 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_self_match(Object, _coconut_case_match_to_3)  # type: _coconut.bool  #284 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #284 (line in Coconut source)
                if _coconut_case_match_check_3:  #284 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #284 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #284 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #284 (line in Coconut source)
                        if _coconut_match_temp_118:  #284 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_case_match_to_3  #284 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #284 (line in Coconut source)
                        if _coconut_case_match_check_3:  #284 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #284 (line in Coconut source)
                                items = _coconut_match_set_name_items  #284 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #284 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #284 (line in Coconut source)
                        if not _coconut_match_temp_118:  #284 (line in Coconut source)
                            _coconut_match_temp_119 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #284 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_119, _coconut.tuple):  #284 (line in Coconut source)
                                raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #284 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_119) < 1:  #284 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_119),))  #284 (line in Coconut source)
                            _coconut_match_temp_120 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_119[0], _coconut_sentinel)  #284 (line in Coconut source)
                            if _coconut_match_temp_120 is not _coconut_sentinel:  #284 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_120  #284 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #284 (line in Coconut source)
                        if _coconut_case_match_check_3:  #284 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #284 (line in Coconut source)
                                items = _coconut_match_set_name_items  #284 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is Either and len(items) == 1 and ("Left" in items or "Right" in items)):  #284 (line in Coconut source)
            _coconut_case_match_check_3 = False  #284 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                assert origin is Either and len(items) == 1 and ("Left" in items or "Right" in items)  #284 (line in Coconut source)
            return _coconut_tail_call(_parse_either, args, items)  #285 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #286 (line in Coconut source)
        _coconut_case_match_check_3 = True  #286 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is Either):  #286 (line in Coconut source)
            _coconut_case_match_check_3 = False  #286 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #286 (line in Coconut source)
            if TYPE_CHECKING:  #286 (line in Coconut source)
                assert origin is Either  #286 (line in Coconut source)
            return _coconut_tail_call(Left, 'parsing Either failed, expected an object with a single property "Left" or "Right"')  #287 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #288 (line in Coconut source)
        pass  #289 (line in Coconut source)
    return _coconut_tail_call(_parse_structure, tp, origin, args, v)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #248 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #293 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := next((r for r in (_parse(a, v) for a in args) if (isinstance)(r, Right)), None)) is None:  #294 (line in Coconut source)
        return _coconut_tail_call(Left, "parsing {_coconut_format_0} failed, no alternative matched {_coconut_format_1}".format(_coconut_format_0=(_type_name(tp)), _coconut_format_1=(_value_type_name(v))))  #294 (line in Coconut source)
    return __coconut_none_coalesce_0__  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #293 (line in Coconut source)


def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #299 (line in Coconut source)
    return ((fmap)(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"]))) if "Left" in items else (fmap)(Right, _at('.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"]))))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #299 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #306 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #307 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping)  #308 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _parse_structure(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #311 (line in Coconut source)
    if origin is tuple or origin in _SEQUENCES or origin in _SETS:  #312 (line in Coconut source)
        if (isinstance)(v, Array):  #313 (line in Coconut source)
            return _coconut_tail_call(_parse_array, tp, origin, args, v.elems)  #313 (line in Coconut source)
        return _coconut_tail_call(_mismatch, _type_name(tp), "Array", v)  #313 (line in Coconut source)
    if origin in _MAPPINGS:  #316 (line in Coconut source)
        if (isinstance)(v, Object):  #317 (line in Coconut source)
            return _coconut_tail_call(_parse_mapping, args, v.items)  #317 (line in Coconut source)
        return _coconut_tail_call(_mismatch, _type_name(tp), "Object", v)  #317 (line in Coconut source)
    if hasattr(origin, "_fields"):  #318 (line in Coconut source)
        return _coconut_tail_call(_parse_data, origin, v)  #319 (line in Coconut source)
    if (isinstance)(origin, type) and _cases(origin):  #320 (line in Coconut source)
        return _coconut_tail_call(_parse_variant, origin, v)  #321 (line in Coconut source)
    raise TypeError("no FromJSON instance for " + _type_name(tp))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_structure)  #311 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #325 (line in Coconut source)
    elem_tp = args[0] if args else T.Any  #326 (line in Coconut source)
    if origin is not tuple:  #327 (line in Coconut source)
        return (fmap)(origin if origin in (list, frozenset, set) else list if origin in _SEQUENCES else frozenset, _parse_elems([elem_tp,] * len(elems), elems))  #328 (line in Coconut source)
    if len(args) == 2 and args[1] is Ellipsis:  #331 (line in Coconut source)
        return (fmap)(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #332 (line in Coconut source)
    if args and len(args) != len(elems):  #333 (line in Coconut source)
        return _coconut_tail_call(Left, "parsing {_coconut_format_0}-tuple failed, expected an array of length {_coconut_format_1}, but encountered an array of length {_coconut_format_2}".format(_coconut_format_0=(len(args)), _coconut_format_1=(len(args)), _coconut_format_2=(len(elems))))  #334 (line in Coconut source)
    return (fmap)(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_array)  #325 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #340 (line in Coconut source)
    return _coconut_tail_call(_sequence, (_at("[{_coconut_format_0}]".format(_coconut_format_0=(i)), _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #340 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def _parse_key(tp: T.Any, key: str) -> Either:  #344 (line in Coconut source)
    if tp is int:  #345 (line in Coconut source)
        try:  #346 (line in Coconut source)
            return Right(int(key))  #347 (line in Coconut source)
        except ValueError:  #348 (line in Coconut source)
            return _coconut_tail_call(Left, "parsing Int failed, could not parse key {_coconut_format_0!r}".format(_coconut_format_0=(key)))  #349 (line in Coconut source)
    return _coconut_tail_call(Right, key)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_key)  #344 (line in Coconut source)


def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #353 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #358 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #359 (line in Coconut source)


    return (fmap)(dict, _sequence(((_both)(_parse_key(_coconut_where_key_tp_0, k), _at(".{_coconut_format_0}".format(_coconut_format_0=(k)), _parse(_coconut_where_value_tp_0, item))) for k, item in items.items())))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #353 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #362 (line in Coconut source)
    if (isinstance)(a, Left):  #363 (line in Coconut source)
        return a  #363 (line in Coconut source)
    if (isinstance)(b, Left):  #363 (line in Coconut source)
        return b  #363 (line in Coconut source)
    return _coconut_tail_call(Right, (a.x, b.x))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #362 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def _parse_data(cls: T.Any, v: Value) -> Either:  #366 (line in Coconut source)
    """A data type (or a variant of a union) from an Object of its fields."""  #367 (line in Coconut source)
    if not (isinstance)(v, Object):  #368 (line in Coconut source)
        return _coconut_tail_call(_mismatch, cls.__name__, "Object", v)  #369 (line in Coconut source)
    items = v.items  #370 (line in Coconut source)
    hints = _type_hints(cls)  #371 (line in Coconut source)
    results: T.List[Either] = []  #372 (line in Coconut source)
    for name in cls._fields:  #373 (line in Coconut source)
        tp = hints.get(name, T.Any)  #374 (line in Coconut source)
        if name in items:  #375 (line in Coconut source)
            results.append(_at(".{_coconut_format_0}".format(_coconut_format_0=(name)), _parse(tp, items[name])))  # NOQA (collecting the fields)  #376 (line in Coconut source)
        elif _is_optional(tp):  #377 (line in Coconut source)
            results.append(Right(nothing if type_parts(tp)[0] in (Maybe, Just) else None))  # NOQA (collecting the fields)  #378 (line in Coconut source)
        else:  #379 (line in Coconut source)
            return Left('parsing {_coconut_format_0} failed, key "{_coconut_format_1}" not found'.format(_coconut_format_0=(cls.__name__), _coconut_format_1=(name)))  #380 (line in Coconut source)
    return (fmap)(lambda fields: cls(*fields), _sequence(results))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #366 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def _parse_variant(base: T.Any, v: Value) -> Either:  #384 (line in Coconut source)
    """A union: from its variant's name, or an Object with a "tag" naming the variant."""  #385 (line in Coconut source)
    cases = {c.__name__: c for c in _cases(base)}  #386 (line in Coconut source)
    _coconut_case_match_to_4 = v  #387 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #388 (line in Coconut source)
    if TYPE_CHECKING:  #388 (line in Coconut source)
        text = _coconut_sentinel  #388 (line in Coconut source)
    _coconut_match_temp_121 = String  #388 (line in Coconut source)
    _coconut_match_temp_122 = _coconut.getattr(_coconut_match_temp_121, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_121, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_121)  #388 (line in Coconut source)
    _coconut_case_match_check_4 = True  #388 (line in Coconut source)
    if _coconut_case_match_check_4:  #388 (line in Coconut source)
        _coconut_case_match_check_4 = False  #388 (line in Coconut source)
        if not _coconut_case_match_check_4:  #388 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #388 (line in Coconut source)
            if (_coconut_match_temp_122) and (_coconut.isinstance(_coconut_case_match_to_4, String)):  #388 (line in Coconut source)
                if TYPE_CHECKING:  #388 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_case_match_to_4  #388 (line in Coconut source)
                else:  #388 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #388 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_123) >= 1:  #388 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_123[0]  #388 (line in Coconut source)
                    _coconut_match_temp_124 = (_coconut.len(_coconut_match_temp_123) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_123) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_123[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_123) == 1  #388 (line in Coconut source)
                    if _coconut_match_temp_124:  #388 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #388 (line in Coconut source)
            if _coconut_case_match_check_4:  #388 (line in Coconut source)
                if _coconut_match_set_name_text is not _coconut_sentinel:  #388 (line in Coconut source)
                    text = _coconut_match_set_name_text  #388 (line in Coconut source)

        if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #388 (line in Coconut source)
            if (not _coconut_match_temp_122) and (_coconut.isinstance(_coconut_case_match_to_4, String)):  #388 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_self_match(String, _coconut_case_match_to_4)  # type: _coconut.bool  #388 (line in Coconut source)
                _coconut_case_match_check_4 = True  #388 (line in Coconut source)
            if _coconut_case_match_check_4:  #388 (line in Coconut source)
                _coconut_case_match_check_4 = False  #388 (line in Coconut source)
                if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #388 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #388 (line in Coconut source)
                    if _coconut_match_temp_125:  #388 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_case_match_to_4  #388 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #388 (line in Coconut source)
                    if _coconut_case_match_check_4:  #388 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #388 (line in Coconut source)
                            text = _coconut_match_set_name_text  #388 (line in Coconut source)

                if not _coconut_case_match_check_4:  #388 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #388 (line in Coconut source)
                    if not _coconut_match_temp_125:  #388 (line in Coconut source)
                        _coconut_match_temp_126 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #388 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_126, _coconut.tuple):  #388 (line in Coconut source)
                            raise _coconut.TypeError("String.__match_args__ must be a tuple")  #388 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_126) < 1:  #388 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_126),))  #388 (line in Coconut source)
                        _coconut_match_temp_127 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_126[0], _coconut_sentinel)  #388 (line in Coconut source)
                        if _coconut_match_temp_127 is not _coconut_sentinel:  #388 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_127  #388 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #388 (line in Coconut source)
                    if _coconut_case_match_check_4:  #388 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #388 (line in Coconut source)
                            text = _coconut_match_set_name_text  #388 (line in Coconut source)




    if _coconut_case_match_check_4 and not (_all_nullary(base) and text in cases):  #388 (line in Coconut source)
        _coconut_case_match_check_4 = False  #388 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #388 (line in Coconut source)
        if TYPE_CHECKING:  #388 (line in Coconut source)
            assert _all_nullary(base) and text in cases  #388 (line in Coconut source)
        return _coconut_tail_call(Right, cases[text]())  #389 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #390 (line in Coconut source)
        if TYPE_CHECKING:  #390 (line in Coconut source)
            items = _coconut_sentinel  #390 (line in Coconut source)
        _coconut_match_temp_128 = Object  #390 (line in Coconut source)
        _coconut_match_temp_129 = _coconut.getattr(_coconut_match_temp_128, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_128, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_128)  #390 (line in Coconut source)
        _coconut_case_match_check_4 = True  #390 (line in Coconut source)
        if _coconut_case_match_check_4:  #390 (line in Coconut source)
            _coconut_case_match_check_4 = False  #390 (line in Coconut source)
            if not _coconut_case_match_check_4:  #390 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #390 (line in Coconut source)
                if (_coconut_match_temp_129) and (_coconut.isinstance(_coconut_case_match_to_4, Object)):  #390 (line in Coconut source)
                    if TYPE_CHECKING:  #390 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut_case_match_to_4  #390 (line in Coconut source)
                    else:  #390 (line in Coconut source)
                        _coconut_match_temp_130 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #390 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_130) >= 1:  #390 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_130[0]  #390 (line in Coconut source)
                        _coconut_match_temp_131 = (_coconut.len(_coconut_match_temp_130) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_130) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_130[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_130) == 1  #390 (line in Coconut source)
                        if _coconut_match_temp_131:  #390 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #390 (line in Coconut source)
                if _coconut_case_match_check_4:  #390 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #390 (line in Coconut source)
                        items = _coconut_match_set_name_items  #390 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #390 (line in Coconut source)
                if (not _coconut_match_temp_129) and (_coconut.isinstance(_coconut_case_match_to_4, Object)):  #390 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_self_match(Object, _coconut_case_match_to_4)  # type: _coconut.bool  #390 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #390 (line in Coconut source)
                if _coconut_case_match_check_4:  #390 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #390 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #390 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #390 (line in Coconut source)
                        if _coconut_match_temp_132:  #390 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_case_match_to_4  #390 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #390 (line in Coconut source)
                        if _coconut_case_match_check_4:  #390 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #390 (line in Coconut source)
                                items = _coconut_match_set_name_items  #390 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #390 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #390 (line in Coconut source)
                        if not _coconut_match_temp_132:  #390 (line in Coconut source)
                            _coconut_match_temp_133 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #390 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_133, _coconut.tuple):  #390 (line in Coconut source)
                                raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #390 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_133) < 1:  #390 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_133),))  #390 (line in Coconut source)
                            _coconut_match_temp_134 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_133[0], _coconut_sentinel)  #390 (line in Coconut source)
                            if _coconut_match_temp_134 is not _coconut_sentinel:  #390 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_134  #390 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #390 (line in Coconut source)
                        if _coconut_case_match_check_4:  #390 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #390 (line in Coconut source)
                                items = _coconut_match_set_name_items  #390 (line in Coconut source)




        if _coconut_case_match_check_4 and not ("tag" in items and (isinstance)(items["tag"], String) and items["tag"].text in cases):  #390 (line in Coconut source)
            _coconut_case_match_check_4 = False  #390 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #390 (line in Coconut source)
            if TYPE_CHECKING:  #390 (line in Coconut source)
                assert "tag" in items and (isinstance)(items["tag"], String) and items["tag"].text in cases  #390 (line in Coconut source)
            return _coconut_tail_call(_parse_data, cases[items["tag"].text], v)  #391 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #392 (line in Coconut source)
        pass  #393 (line in Coconut source)
    return _coconut_tail_call(Left, "parsing {_coconut_format_0} failed, expected one of the tags {_coconut_format_1!r}".format(_coconut_format_0=(base.__name__), _coconut_format_1=(sorted(cases))))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #384 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def fromJSON(tp: T.Any, v: Value) -> Result:  #397 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #400 (line in Coconut source)
    return _coconut_tail_call(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))), _parse(tp, v))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #397 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def parseJSON(tp: T.Any, v: Value) -> Either:  #404 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #408 (line in Coconut source)
    return _coconut_tail_call(_parse, tp, v)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #404 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def eitherDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Either:  #412 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #415 (line in Coconut source)
    try:  #416 (line in Coconut source)
        plain = _json.loads(s)  #417 (line in Coconut source)
    except ValueError as err:  #418 (line in Coconut source)
        return _coconut_tail_call(Left, "Error in $: {_coconut_format_0}".format(_coconut_format_0=(err)))  #419 (line in Coconut source)
    return _coconut_tail_call((_with_path_prefix), _parse(tp, _from_plain(plain)))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #412 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #423 (line in Coconut source)
# aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #425 (line in Coconut source)
        return _coconut_tail_call(Left, "Error in $" + _path_sep(result.x))  #425 (line in Coconut source)
    return result  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #423 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def decode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Maybe:  #428 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #431 (line in Coconut source)
    return _coconut_tail_call(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)), eitherDecode(tp, s))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #428 (line in Coconut source)


decodeStrict = decode  #435 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #436 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #442 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #442 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #445 (line in Coconut source)
    return _coconut_tail_call(func, x)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #442 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #449 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #452 (line in Coconut source)
    return _coconut_tail_call(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)), func(x))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #449 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #456 (line in Coconut source)
    if (isinstance)(v, kind):  #457 (line in Coconut source)
        return _coconut_tail_call(func, v[0])  #457 (line in Coconut source)
    return _coconut_tail_call(Left, "parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(name), _coconut_format_1=(kind.__name__), _coconut_format_2=(_value_type_name(v))))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #456 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #462 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #465 (line in Coconut source)
    return _coconut_tail_call(_with, name, Object, func, v)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #469 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #472 (line in Coconut source)
    return _coconut_tail_call(_with, name, Array, func, v)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #469 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #476 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #479 (line in Coconut source)
    return _coconut_tail_call(_with, name, String, func, v)  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #476 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def withScientific(name: str, func: _coconut.typing.Callable[[_coconut.typing.Union[int, float]], Either], v: Value) -> Either:  #483 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #486 (line in Coconut source)
    return _coconut_tail_call(_with, name, Number, func, v)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #483 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #490 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #493 (line in Coconut source)
    return _coconut_tail_call(_with, name, Bool, func, v)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #490 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def field(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #497 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #501 (line in Coconut source)
    if key in obj:  #502 (line in Coconut source)
        return _coconut_tail_call(_at, ".{_coconut_format_0}".format(_coconut_format_0=(key)), _parse(tp, obj[key]))  #502 (line in Coconut source)
    return _coconut_tail_call(Left, 'key "{_coconut_format_0}" not found'.format(_coconut_format_0=(key)))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #497 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def fieldMaybe(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #505 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #509 (line in Coconut source)
    if key not in obj or (isinstance)(obj[key], Null):  #510 (line in Coconut source)
        return _coconut_tail_call(Right, nothing)  #510 (line in Coconut source)
    return (fmap)(Just, field(obj, key, tp))  #510 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #505 (line in Coconut source)


def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #516 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #520 (line in Coconut source)
    return (fmap)(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #516 (line in Coconut source)


__all__ = ["Value", "Object", "Array", "String", "Number", "Bool", "Null", "object", "pair", "emptyObject", "emptyArray", "toJSON", "encode", "encodePretty", "Result", "Error", "Success", "fromJSON", "parseJSON", "eitherDecode", "eitherDecodeStrict", "decode", "decodeStrict", "parseEither", "parseMaybe", "withObject", "withArray", "withText", "withScientific", "withBool", "field", "fieldMaybe", "_coconut_op_U2e_U21_U3d"]  #524 (line in Coconut source)
