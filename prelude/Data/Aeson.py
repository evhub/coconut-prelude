#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe5e51a8d

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Aeson.coco by the Coconut compiler; edit that file rather than this one.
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
a case data type's cases to Objects with a "tag" field naming the case (or,
if no case has fields, to the case's name as a String). Define __toJSON__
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
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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


class _coconut_case_data_Value(_coconut.case_data):  #44 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int
    --  or a float
    """  #49 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
_coconut_case_data_Value.__name__ = _coconut_case_data_Value.__qualname__ = _coconut_py_str('Value')  #44 (line in Coconut source)
class Object(_coconut.typing.NamedTuple("Object", [("items", 'T.Mapping[str, T.Any]')]), _coconut_case_data_Value, _coconut.case_data_variant):  #50 (line in Coconut source)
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

class Array(_coconut.typing.NamedTuple("Array", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut_case_data_Value, _coconut.case_data_variant):  #51 (line in Coconut source)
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

class String(_coconut.typing.NamedTuple("String", [("text", 'str')]), _coconut_case_data_Value, _coconut.case_data_variant):  #52 (line in Coconut source)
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

class Number(_coconut.typing.NamedTuple("Number", [("n", 'T.Union[int, float]')]), _coconut_case_data_Value, _coconut.case_data_variant):  #53 (line in Coconut source)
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

class Bool(_coconut.typing.NamedTuple("Bool", [("b", 'bool')]), _coconut_case_data_Value, _coconut.case_data_variant):  #54 (line in Coconut source)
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

class Null(_coconut.collections.namedtuple("Null", ()), _coconut_case_data_Value, _coconut.case_data_variant):  #55 (line in Coconut source)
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



if TYPE_CHECKING:  #44 (line in Coconut source)
    Value = Object | Array | String | Number | Bool | Null  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    Value = _coconut_case_data_Value  #44 (line in Coconut source)

def _value_type_name(v: T.Any) -> str:  #58 (line in Coconut source)
    return type(v).__name__ if (isinstance)(v, Value) else "a non-Value"  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #60 (line in Coconut source)

def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #61 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #66 (line in Coconut source)

    _coconut_where_kvs_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(kwargs.items())  #69 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_kvs_0}))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  # (not named items: a where: variable would also rename the .items() calls)  #67 (line in Coconut source)

def pair(key: str, value: T.Any) -> T.Tuple[str, Value]:  #72 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #75 (line in Coconut source)
    return (key, toJSON(value))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #78 (line in Coconut source)

emptyObject: Value = Object(_coconut_frozendict())  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
emptyArray: Value = Array(())  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


# Encoding:


def _variant_base(cls: type) -> T.Optional[type]:  #86 (line in Coconut source)
    """The case data type that cls is a case of, if any."""  #87 (line in Coconut source)
    mro = cls.__mro__  #88 (line in Coconut source)
    names = [c.__name__ for c in mro]  #89 (line in Coconut source)
    if "case_data_variant" not in names or "case_data" not in names:  #90 (line in Coconut source)
        return None  #91 (line in Coconut source)
    return mro[names.index("case_data") - 1]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variant_base)  #94 (line in Coconut source)

def _cases(base: type) -> T.List[type]:  #95 (line in Coconut source)
    return [c for c in base.__subclasses__() if hasattr(c, "_fields")]  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cases)  #98 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def _all_nullary(base: type) -> bool:  #99 (line in Coconut source)
    return _coconut_tail_call(all, (not c._fields for c in _cases(base)))  # type: ignore  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #102 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def toJSON(x: T.Any) -> Value:  #103 (line in Coconut source)
    """
    toJSON :: ToJSON a => a -> Value
    """  #106 (line in Coconut source)
    if (isinstance)(x, Value):  #107 (line in Coconut source)
        return x  #108 (line in Coconut source)
    if hasattr(x, "__toJSON__"):  #109 (line in Coconut source)
        return _coconut_tail_call(x.__toJSON__)  #110 (line in Coconut source)
    _coconut_case_match_to_0 = x  #111 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #112 (line in Coconut source)
        _coconut_case_match_check_0 = True  #112 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
        return _coconut_tail_call(Null)  #113 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, bool):  #114 (line in Coconut source)
            _coconut_case_match_check_0 = True  #114 (line in Coconut source)
        if _coconut_case_match_check_0:  #114 (line in Coconut source)
            _coconut_case_match_check_0 = False  #114 (line in Coconut source)
            if not _coconut_case_match_check_0:  #114 (line in Coconut source)
                if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #114 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #114 (line in Coconut source)

            if not _coconut_case_match_check_0:  #114 (line in Coconut source)
                if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #114 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #114 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple):  #114 (line in Coconut source)
                        raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #114 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_0) < 0:  #114 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_0),))  #114 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #114 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
            return _coconut_tail_call(Bool, x)  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #116 (line in Coconut source)
        _coconut_case_match_check_0 = True  #116 (line in Coconut source)
        if _coconut_case_match_check_0:  #116 (line in Coconut source)
            _coconut_case_match_check_0 = False  #116 (line in Coconut source)
            if not _coconut_case_match_check_0:  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, int):  #116 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #116 (line in Coconut source)
                if _coconut_case_match_check_0:  #116 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #116 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #116 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #116 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #116 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #116 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #116 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut.getattr(int, '__match_args__', ())  # type: _coconut.typing.Any  #116 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple):  #116 (line in Coconut source)
                                raise _coconut.TypeError("int.__match_args__ must be a tuple")  #116 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_1) < 0:  #116 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'int' only supports %s)" % (_coconut.len(_coconut_match_temp_1),))  #116 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #116 (line in Coconut source)



            if not _coconut_case_match_check_0:  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, float):  #116 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #116 (line in Coconut source)
                if _coconut_case_match_check_0:  #116 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #116 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #116 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #116 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #116 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #116 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #116 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut.getattr(float, '__match_args__', ())  # type: _coconut.typing.Any  #116 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_2, _coconut.tuple):  #116 (line in Coconut source)
                                raise _coconut.TypeError("float.__match_args__ must be a tuple")  #116 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_2) < 0:  #116 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'float' only supports %s)" % (_coconut.len(_coconut_match_temp_2),))  #116 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #116 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
            return _coconut_tail_call(Number, x)  #117 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, str):  #118 (line in Coconut source)
            _coconut_case_match_check_0 = True  #118 (line in Coconut source)
        if _coconut_case_match_check_0:  #118 (line in Coconut source)
            _coconut_case_match_check_0 = False  #118 (line in Coconut source)
            if not _coconut_case_match_check_0:  #118 (line in Coconut source)
                if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #118 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #118 (line in Coconut source)

            if not _coconut_case_match_check_0:  #118 (line in Coconut source)
                if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #118 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut.getattr(str, '__match_args__', ())  # type: _coconut.typing.Any  #118 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #118 (line in Coconut source)
                        raise _coconut.TypeError("str.__match_args__ must be a tuple")  #118 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_3) < 0:  #118 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'str' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #118 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #118 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
            return _coconut_tail_call(String, x)  #119 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            y = _coconut_sentinel  #120 (line in Coconut source)
        _coconut_match_temp_5 = Just  #120 (line in Coconut source)
        _coconut_match_temp_4 = _coconut.getattr(_coconut_match_temp_5, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_5)  #120 (line in Coconut source)
        _coconut_case_match_check_0 = True  #120 (line in Coconut source)
        if _coconut_case_match_check_0:  #120 (line in Coconut source)
            _coconut_case_match_check_0 = False  #120 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #120 (line in Coconut source)
                if (_coconut_match_temp_4) and (_coconut.isinstance(_coconut_case_match_to_0, Just)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #120 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_case_match_to_0[0]  #120 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #120 (line in Coconut source)
                    if _coconut_match_temp_6:  #120 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #120 (line in Coconut source)
                if _coconut_case_match_check_0:  #120 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #120 (line in Coconut source)
                        y = _coconut_match_set_name_y  #120 (line in Coconut source)

            if not _coconut_case_match_check_0:  #120 (line in Coconut source)
                if (not _coconut_match_temp_4) and (_coconut.isinstance(_coconut_case_match_to_0, Just)):  #120 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #120 (line in Coconut source)
                if _coconut_case_match_check_0:  #120 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #120 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #120 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #120 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #120 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_case_match_to_0  #120 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #120 (line in Coconut source)
                        if _coconut_case_match_check_0:  #120 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #120 (line in Coconut source)
                                y = _coconut_match_set_name_y  #120 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #120 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #120 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #120 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #120 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple):  #120 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #120 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_7) < 1:  #120 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #120 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_7[0], _coconut_sentinel)  #120 (line in Coconut source)
                            if _coconut_match_temp_8 is not _coconut_sentinel:  #120 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_8  #120 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #120 (line in Coconut source)
                        if _coconut_case_match_check_0:  #120 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #120 (line in Coconut source)
                                y = _coconut_match_set_name_y  #120 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #120 (line in Coconut source)
            return _coconut_tail_call(toJSON, y)  #121 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #122 (line in Coconut source)
        _coconut_case_match_check_0 = True  #122 (line in Coconut source)
        if _coconut_case_match_check_0 and not (x == nothing):  #122 (line in Coconut source)
            _coconut_case_match_check_0 = False  #122 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #122 (line in Coconut source)
            return _coconut_tail_call(Null)  #123 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #124 (line in Coconut source)
        if TYPE_CHECKING:  #124 (line in Coconut source)
            l = _coconut_sentinel  #124 (line in Coconut source)
        _coconut_match_temp_10 = Left  #124 (line in Coconut source)
        _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_10, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_10)  #124 (line in Coconut source)
        _coconut_case_match_check_0 = True  #124 (line in Coconut source)
        if _coconut_case_match_check_0:  #124 (line in Coconut source)
            _coconut_case_match_check_0 = False  #124 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_set_name_l = _coconut_sentinel  #124 (line in Coconut source)
                if (_coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, Left)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #124 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_case_match_to_0[0]  #124 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #124 (line in Coconut source)
                    if _coconut_match_temp_11:  #124 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #124 (line in Coconut source)
                if _coconut_case_match_check_0:  #124 (line in Coconut source)
                    if _coconut_match_set_name_l is not _coconut_sentinel:  #124 (line in Coconut source)
                        l = _coconut_match_set_name_l  #124 (line in Coconut source)

            if not _coconut_case_match_check_0:  #124 (line in Coconut source)
                if (not _coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, Left)):  #124 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #124 (line in Coconut source)
                if _coconut_case_match_check_0:  #124 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #124 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #124 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_sentinel  #124 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #124 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_case_match_to_0  #124 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #124 (line in Coconut source)
                        if _coconut_case_match_check_0:  #124 (line in Coconut source)
                            if _coconut_match_set_name_l is not _coconut_sentinel:  #124 (line in Coconut source)
                                l = _coconut_match_set_name_l  #124 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #124 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_sentinel  #124 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #124 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.getattr(Left, '__match_args__', ())  # type: _coconut.typing.Any  #124 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple):  #124 (line in Coconut source)
                                raise _coconut.TypeError("Left.__match_args__ must be a tuple")  #124 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_12) < 1:  #124 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Left' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #124 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_12[0], _coconut_sentinel)  #124 (line in Coconut source)
                            if _coconut_match_temp_13 is not _coconut_sentinel:  #124 (line in Coconut source)
                                _coconut_match_set_name_l = _coconut_match_temp_13  #124 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #124 (line in Coconut source)
                        if _coconut_case_match_check_0:  #124 (line in Coconut source)
                            if _coconut_match_set_name_l is not _coconut_sentinel:  #124 (line in Coconut source)
                                l = _coconut_match_set_name_l  #124 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
            return _coconut_tail_call(Object, _coconut_frozendict({"Left": toJSON(l)}))  #125 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            r = _coconut_sentinel  #126 (line in Coconut source)
        _coconut_match_temp_15 = Right  #126 (line in Coconut source)
        _coconut_match_temp_14 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #126 (line in Coconut source)
        _coconut_case_match_check_0 = True  #126 (line in Coconut source)
        if _coconut_case_match_check_0:  #126 (line in Coconut source)
            _coconut_case_match_check_0 = False  #126 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #126 (line in Coconut source)
                if (_coconut_match_temp_14) and (_coconut.isinstance(_coconut_case_match_to_0, Right)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #126 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_case_match_to_0[0]  #126 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #126 (line in Coconut source)
                    if _coconut_match_temp_16:  #126 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #126 (line in Coconut source)
                if _coconut_case_match_check_0:  #126 (line in Coconut source)
                    if _coconut_match_set_name_r is not _coconut_sentinel:  #126 (line in Coconut source)
                        r = _coconut_match_set_name_r  #126 (line in Coconut source)

            if not _coconut_case_match_check_0:  #126 (line in Coconut source)
                if (not _coconut_match_temp_14) and (_coconut.isinstance(_coconut_case_match_to_0, Right)):  #126 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #126 (line in Coconut source)
                if _coconut_case_match_check_0:  #126 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #126 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #126 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_sentinel  #126 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #126 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_case_match_to_0  #126 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #126 (line in Coconut source)
                        if _coconut_case_match_check_0:  #126 (line in Coconut source)
                            if _coconut_match_set_name_r is not _coconut_sentinel:  #126 (line in Coconut source)
                                r = _coconut_match_set_name_r  #126 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #126 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_sentinel  #126 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #126 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut.getattr(Right, '__match_args__', ())  # type: _coconut.typing.Any  #126 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_17, _coconut.tuple):  #126 (line in Coconut source)
                                raise _coconut.TypeError("Right.__match_args__ must be a tuple")  #126 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_17) < 1:  #126 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Right' only supports %s)" % (_coconut.len(_coconut_match_temp_17),))  #126 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_17[0], _coconut_sentinel)  #126 (line in Coconut source)
                            if _coconut_match_temp_18 is not _coconut_sentinel:  #126 (line in Coconut source)
                                _coconut_match_set_name_r = _coconut_match_temp_18  #126 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #126 (line in Coconut source)
                        if _coconut_case_match_check_0:  #126 (line in Coconut source)
                            if _coconut_match_set_name_r is not _coconut_sentinel:  #126 (line in Coconut source)
                                r = _coconut_match_set_name_r  #126 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
            return _coconut_tail_call(Object, _coconut_frozendict({"Right": toJSON(r)}))  #127 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
        _coconut_case_match_check_0 = True  #128 (line in Coconut source)
        if _coconut_case_match_check_0 and not (hasattr(x, "_fields")):  #128 (line in Coconut source)
            _coconut_case_match_check_0 = False  #128 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #128 (line in Coconut source)
            return _coconut_tail_call(_data_to_json, x)  #129 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
        _coconut_case_match_check_0 = True  #130 (line in Coconut source)
        if _coconut_case_match_check_0 and not ((isinstance)(x, _abc.Mapping)):  #130 (line in Coconut source)
            _coconut_case_match_check_0 = False  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
            return _coconut_tail_call(_mapping_to_json, x)  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
        _coconut_case_match_check_0 = True  #132 (line in Coconut source)
        if _coconut_case_match_check_0 and not ((isinstance)(x, (frozenset, set))):  #132 (line in Coconut source)
            _coconut_case_match_check_0 = False  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
            return _coconut_tail_call(Array, tuple(map(toJSON, _sorted_if_possible(x))))  #133 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
        _coconut_case_match_check_0 = True  #134 (line in Coconut source)
        if _coconut_case_match_check_0 and not ((isinstance)(x, _abc.Iterable) and not (isinstance)(x, (bytes, bytearray))):  #134 (line in Coconut source)
            _coconut_case_match_check_0 = False  #134 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
            return _coconut_tail_call(Array, tuple(map(toJSON, x)))  #135 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #136 (line in Coconut source)
        _coconut_case_match_check_0 = True  #136 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #136 (line in Coconut source)
            raise TypeError("no ToJSON instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #137 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut.match_already_handled()  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toJSON)  #139 (line in Coconut source)

def _sorted_if_possible(xs: T.Iterable[T.Any]) -> T.List[T.Any]:  #140 (line in Coconut source)
    return sorted(xs) if all(((isinstance)(x, (int, float, str)) for x in xs)) else list(xs)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #143 (line in Coconut source)

def _data_to_json(x: T.Any) -> Value:  #144 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #152 (line in Coconut source)
    _coconut_where_fields_0 = _coconut_frozendict({name: toJSON(getattr(x, name)) for name in x._fields})  #153 (line in Coconut source)


    return (String(type(x).__name__) if _coconut_where_base_0 is not None and _all_nullary(_coconut_where_base_0) else Object(_coconut_frozendict({"tag": String(type(x).__name__)}) | _coconut_where_fields_0) if _coconut_where_base_0 is not None else Object(_coconut_where_fields_0))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_to_json)  #144 (line in Coconut source)

def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #145 (line in Coconut source)
    return (Object(_coconut_frozendict({str(k): toJSON(v) for k, v in m.items()})) if all(((isinstance)(k, (str, int)) and not (isinstance)(k, bool) for k in m)) else Array(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items()))))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #162 (line in Coconut source)

def _plain(v: Value) -> T.Any:  #163 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #164 (line in Coconut source)
    _coconut_case_match_to_1 = v  #165 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #166 (line in Coconut source)
    if TYPE_CHECKING:  #166 (line in Coconut source)
        items = _coconut_sentinel  #166 (line in Coconut source)
    _coconut_match_temp_20 = Object  #166 (line in Coconut source)
    _coconut_match_temp_19 = _coconut.getattr(_coconut_match_temp_20, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_20)  #166 (line in Coconut source)
    _coconut_case_match_check_1 = True  #166 (line in Coconut source)
    if _coconut_case_match_check_1:  #166 (line in Coconut source)
        _coconut_case_match_check_1 = False  #166 (line in Coconut source)
        if not _coconut_case_match_check_1:  #166 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #166 (line in Coconut source)
            if (_coconut_match_temp_19) and (_coconut.isinstance(_coconut_case_match_to_1, Object)) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #166 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_case_match_to_1[0]  #166 (line in Coconut source)
                _coconut_match_temp_21 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 1  #166 (line in Coconut source)
                if _coconut_match_temp_21:  #166 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_1:  #166 (line in Coconut source)
                if _coconut_match_set_name_items is not _coconut_sentinel:  #166 (line in Coconut source)
                    items = _coconut_match_set_name_items  #166 (line in Coconut source)

        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #166 (line in Coconut source)
            if (not _coconut_match_temp_19) and (_coconut.isinstance(_coconut_case_match_to_1, Object)):  #166 (line in Coconut source)
                _coconut_case_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_1:  #166 (line in Coconut source)
                _coconut_case_match_check_1 = False  #166 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #166 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #166 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #166 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_case_match_to_1  #166 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #166 (line in Coconut source)
                    if _coconut_case_match_check_1:  #166 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #166 (line in Coconut source)
                            items = _coconut_match_set_name_items  #166 (line in Coconut source)

                if not _coconut_case_match_check_1:  #166 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_sentinel  #166 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #166 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #166 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple):  #166 (line in Coconut source)
                            raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #166 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_22) < 1:  #166 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_22),))  #166 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_22[0], _coconut_sentinel)  #166 (line in Coconut source)
                        if _coconut_match_temp_23 is not _coconut_sentinel:  #166 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_23  #166 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #166 (line in Coconut source)
                    if _coconut_case_match_check_1:  #166 (line in Coconut source)
                        if _coconut_match_set_name_items is not _coconut_sentinel:  #166 (line in Coconut source)
                            items = _coconut_match_set_name_items  #166 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #166 (line in Coconut source)
        return {k: _plain(item) for k, item in items.items()}  #167 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #168 (line in Coconut source)
        if TYPE_CHECKING:  #168 (line in Coconut source)
            elems = _coconut_sentinel  #168 (line in Coconut source)
        _coconut_match_temp_25 = Array  #168 (line in Coconut source)
        _coconut_match_temp_24 = _coconut.getattr(_coconut_match_temp_25, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_25)  #168 (line in Coconut source)
        _coconut_case_match_check_1 = True  #168 (line in Coconut source)
        if _coconut_case_match_check_1:  #168 (line in Coconut source)
            _coconut_case_match_check_1 = False  #168 (line in Coconut source)
            if not _coconut_case_match_check_1:  #168 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #168 (line in Coconut source)
                if (_coconut_match_temp_24) and (_coconut.isinstance(_coconut_case_match_to_1, Array)) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #168 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_case_match_to_1[0]  #168 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 1  #168 (line in Coconut source)
                    if _coconut_match_temp_26:  #168 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #168 (line in Coconut source)
                if _coconut_case_match_check_1:  #168 (line in Coconut source)
                    if _coconut_match_set_name_elems is not _coconut_sentinel:  #168 (line in Coconut source)
                        elems = _coconut_match_set_name_elems  #168 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #168 (line in Coconut source)
                if (not _coconut_match_temp_24) and (_coconut.isinstance(_coconut_case_match_to_1, Array)):  #168 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #168 (line in Coconut source)
                if _coconut_case_match_check_1:  #168 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #168 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #168 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_sentinel  #168 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #168 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_case_match_to_1  #168 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #168 (line in Coconut source)
                        if _coconut_case_match_check_1:  #168 (line in Coconut source)
                            if _coconut_match_set_name_elems is not _coconut_sentinel:  #168 (line in Coconut source)
                                elems = _coconut_match_set_name_elems  #168 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #168 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_sentinel  #168 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #168 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.getattr(Array, '__match_args__', ())  # type: _coconut.typing.Any  #168 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_27, _coconut.tuple):  #168 (line in Coconut source)
                                raise _coconut.TypeError("Array.__match_args__ must be a tuple")  #168 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_27) < 1:  #168 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Array' only supports %s)" % (_coconut.len(_coconut_match_temp_27),))  #168 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_27[0], _coconut_sentinel)  #168 (line in Coconut source)
                            if _coconut_match_temp_28 is not _coconut_sentinel:  #168 (line in Coconut source)
                                _coconut_match_set_name_elems = _coconut_match_temp_28  #168 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #168 (line in Coconut source)
                        if _coconut_case_match_check_1:  #168 (line in Coconut source)
                            if _coconut_match_set_name_elems is not _coconut_sentinel:  #168 (line in Coconut source)
                                elems = _coconut_match_set_name_elems  #168 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #168 (line in Coconut source)
            return [_plain(e) for e in elems]  #169 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #170 (line in Coconut source)
        if TYPE_CHECKING:  #170 (line in Coconut source)
            text = _coconut_sentinel  #170 (line in Coconut source)
        _coconut_match_temp_30 = String  #170 (line in Coconut source)
        _coconut_match_temp_29 = _coconut.getattr(_coconut_match_temp_30, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_30)  #170 (line in Coconut source)
        _coconut_case_match_check_1 = True  #170 (line in Coconut source)
        if _coconut_case_match_check_1:  #170 (line in Coconut source)
            _coconut_case_match_check_1 = False  #170 (line in Coconut source)
            if not _coconut_case_match_check_1:  #170 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #170 (line in Coconut source)
                if (_coconut_match_temp_29) and (_coconut.isinstance(_coconut_case_match_to_1, String)) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #170 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_case_match_to_1[0]  #170 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 1  #170 (line in Coconut source)
                    if _coconut_match_temp_31:  #170 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #170 (line in Coconut source)
                if _coconut_case_match_check_1:  #170 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #170 (line in Coconut source)
                        text = _coconut_match_set_name_text  #170 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #170 (line in Coconut source)
                if (not _coconut_match_temp_29) and (_coconut.isinstance(_coconut_case_match_to_1, String)):  #170 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #170 (line in Coconut source)
                if _coconut_case_match_check_1:  #170 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #170 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #170 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #170 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #170 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_case_match_to_1  #170 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #170 (line in Coconut source)
                        if _coconut_case_match_check_1:  #170 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #170 (line in Coconut source)
                                text = _coconut_match_set_name_text  #170 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #170 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #170 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #170 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #170 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_32, _coconut.tuple):  #170 (line in Coconut source)
                                raise _coconut.TypeError("String.__match_args__ must be a tuple")  #170 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_32) < 1:  #170 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_32),))  #170 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_32[0], _coconut_sentinel)  #170 (line in Coconut source)
                            if _coconut_match_temp_33 is not _coconut_sentinel:  #170 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_33  #170 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #170 (line in Coconut source)
                        if _coconut_case_match_check_1:  #170 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #170 (line in Coconut source)
                                text = _coconut_match_set_name_text  #170 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #170 (line in Coconut source)
            return text  #171 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            n = _coconut_sentinel  #172 (line in Coconut source)
        _coconut_match_temp_35 = Number  #172 (line in Coconut source)
        _coconut_match_temp_34 = _coconut.getattr(_coconut_match_temp_35, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_35)  #172 (line in Coconut source)
        _coconut_case_match_check_1 = True  #172 (line in Coconut source)
        if _coconut_case_match_check_1:  #172 (line in Coconut source)
            _coconut_case_match_check_1 = False  #172 (line in Coconut source)
            if not _coconut_case_match_check_1:  #172 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #172 (line in Coconut source)
                if (_coconut_match_temp_34) and (_coconut.isinstance(_coconut_case_match_to_1, Number)) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #172 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_case_match_to_1[0]  #172 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 1  #172 (line in Coconut source)
                    if _coconut_match_temp_36:  #172 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #172 (line in Coconut source)
                if _coconut_case_match_check_1:  #172 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #172 (line in Coconut source)
                        n = _coconut_match_set_name_n  #172 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #172 (line in Coconut source)
                if (not _coconut_match_temp_34) and (_coconut.isinstance(_coconut_case_match_to_1, Number)):  #172 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #172 (line in Coconut source)
                if _coconut_case_match_check_1:  #172 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #172 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #172 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #172 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #172 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_case_match_to_1  #172 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #172 (line in Coconut source)
                        if _coconut_case_match_check_1:  #172 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #172 (line in Coconut source)
                                n = _coconut_match_set_name_n  #172 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #172 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #172 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #172 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #172 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_37, _coconut.tuple):  #172 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #172 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_37) < 1:  #172 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_37),))  #172 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_37[0], _coconut_sentinel)  #172 (line in Coconut source)
                            if _coconut_match_temp_38 is not _coconut_sentinel:  #172 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_38  #172 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #172 (line in Coconut source)
                        if _coconut_case_match_check_1:  #172 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #172 (line in Coconut source)
                                n = _coconut_match_set_name_n  #172 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #172 (line in Coconut source)
            return n  #173 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            b = _coconut_sentinel  #174 (line in Coconut source)
        _coconut_match_temp_40 = Bool  #174 (line in Coconut source)
        _coconut_match_temp_39 = _coconut.getattr(_coconut_match_temp_40, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_40)  #174 (line in Coconut source)
        _coconut_case_match_check_1 = True  #174 (line in Coconut source)
        if _coconut_case_match_check_1:  #174 (line in Coconut source)
            _coconut_case_match_check_1 = False  #174 (line in Coconut source)
            if not _coconut_case_match_check_1:  #174 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #174 (line in Coconut source)
                if (_coconut_match_temp_39) and (_coconut.isinstance(_coconut_case_match_to_1, Bool)) and (_coconut.len(_coconut_case_match_to_1) >= 1):  #174 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_case_match_to_1[0]  #174 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 1  #174 (line in Coconut source)
                    if _coconut_match_temp_41:  #174 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #174 (line in Coconut source)
                if _coconut_case_match_check_1:  #174 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #174 (line in Coconut source)
                        b = _coconut_match_set_name_b  #174 (line in Coconut source)

            if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #174 (line in Coconut source)
                if (not _coconut_match_temp_39) and (_coconut.isinstance(_coconut_case_match_to_1, Bool)):  #174 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #174 (line in Coconut source)
                if _coconut_case_match_check_1:  #174 (line in Coconut source)
                    _coconut_case_match_check_1 = False  #174 (line in Coconut source)
                    if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #174 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #174 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #174 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_case_match_to_1  #174 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #174 (line in Coconut source)
                        if _coconut_case_match_check_1:  #174 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #174 (line in Coconut source)
                                b = _coconut_match_set_name_b  #174 (line in Coconut source)

                    if not _coconut_case_match_check_1:  #174 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #174 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #174 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut.getattr(Bool, '__match_args__', ())  # type: _coconut.typing.Any  #174 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_42, _coconut.tuple):  #174 (line in Coconut source)
                                raise _coconut.TypeError("Bool.__match_args__ must be a tuple")  #174 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_42) < 1:  #174 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Bool' only supports %s)" % (_coconut.len(_coconut_match_temp_42),))  #174 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_42[0], _coconut_sentinel)  #174 (line in Coconut source)
                            if _coconut_match_temp_43 is not _coconut_sentinel:  #174 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_43  #174 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #174 (line in Coconut source)
                        if _coconut_case_match_check_1:  #174 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #174 (line in Coconut source)
                                b = _coconut_match_set_name_b  #174 (line in Coconut source)




        if _coconut_case_match_check_1 is True:  #174 (line in Coconut source)
            return b  #175 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #176 (line in Coconut source)
        _coconut_case_match_check_1 = True  #176 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #176 (line in Coconut source)
            return None  #177 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #165 (line in Coconut source)
        if TYPE_CHECKING:  #165 (line in Coconut source)
            _coconut.match_already_handled()  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #179 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def _from_plain(x: T.Any) -> Value:  #180 (line in Coconut source)
    """The Value for json.loads's result."""  #181 (line in Coconut source)
    _coconut_case_match_to_2 = x  #182 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #183 (line in Coconut source)
    if _coconut_case_match_to_2 is None:  #183 (line in Coconut source)
        _coconut_case_match_check_2 = True  #183 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #183 (line in Coconut source)
        return _coconut_tail_call(Null)  #184 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #185 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, bool):  #185 (line in Coconut source)
            _coconut_case_match_check_2 = True  #185 (line in Coconut source)
        if _coconut_case_match_check_2:  #185 (line in Coconut source)
            _coconut_case_match_check_2 = False  #185 (line in Coconut source)
            if not _coconut_case_match_check_2:  #185 (line in Coconut source)
                if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #185 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #185 (line in Coconut source)

            if not _coconut_case_match_check_2:  #185 (line in Coconut source)
                if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #185 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #185 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple):  #185 (line in Coconut source)
                        raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #185 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_44) < 0:  #185 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_44),))  #185 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #185 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #185 (line in Coconut source)
            return _coconut_tail_call(Bool, x)  #186 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #187 (line in Coconut source)
        _coconut_case_match_check_2 = True  #187 (line in Coconut source)
        if _coconut_case_match_check_2:  #187 (line in Coconut source)
            _coconut_case_match_check_2 = False  #187 (line in Coconut source)
            if not _coconut_case_match_check_2:  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, int):  #187 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #187 (line in Coconut source)
                if _coconut_case_match_check_2:  #187 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #187 (line in Coconut source)
                    if not _coconut_case_match_check_2:  #187 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #187 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #187 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #187 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #187 (line in Coconut source)
                            _coconut_match_temp_45 = _coconut.getattr(int, '__match_args__', ())  # type: _coconut.typing.Any  #187 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_45, _coconut.tuple):  #187 (line in Coconut source)
                                raise _coconut.TypeError("int.__match_args__ must be a tuple")  #187 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_45) < 0:  #187 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'int' only supports %s)" % (_coconut.len(_coconut_match_temp_45),))  #187 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #187 (line in Coconut source)



            if not _coconut_case_match_check_2:  #187 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, float):  #187 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #187 (line in Coconut source)
                if _coconut_case_match_check_2:  #187 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #187 (line in Coconut source)
                    if not _coconut_case_match_check_2:  #187 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #187 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #187 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #187 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #187 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut.getattr(float, '__match_args__', ())  # type: _coconut.typing.Any  #187 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_46, _coconut.tuple):  #187 (line in Coconut source)
                                raise _coconut.TypeError("float.__match_args__ must be a tuple")  #187 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_46) < 0:  #187 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'float' only supports %s)" % (_coconut.len(_coconut_match_temp_46),))  #187 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #187 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #187 (line in Coconut source)
            return _coconut_tail_call(Number, x)  #188 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #189 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, str):  #189 (line in Coconut source)
            _coconut_case_match_check_2 = True  #189 (line in Coconut source)
        if _coconut_case_match_check_2:  #189 (line in Coconut source)
            _coconut_case_match_check_2 = False  #189 (line in Coconut source)
            if not _coconut_case_match_check_2:  #189 (line in Coconut source)
                if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #189 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #189 (line in Coconut source)

            if not _coconut_case_match_check_2:  #189 (line in Coconut source)
                if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #189 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut.getattr(str, '__match_args__', ())  # type: _coconut.typing.Any  #189 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_47, _coconut.tuple):  #189 (line in Coconut source)
                        raise _coconut.TypeError("str.__match_args__ must be a tuple")  #189 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_47) < 0:  #189 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'str' only supports %s)" % (_coconut.len(_coconut_match_temp_47),))  #189 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #189 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #189 (line in Coconut source)
            return _coconut_tail_call(String, x)  #190 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #191 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, list):  #191 (line in Coconut source)
            _coconut_case_match_check_2 = True  #191 (line in Coconut source)
        if _coconut_case_match_check_2:  #191 (line in Coconut source)
            _coconut_case_match_check_2 = False  #191 (line in Coconut source)
            if not _coconut_case_match_check_2:  #191 (line in Coconut source)
                if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #191 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #191 (line in Coconut source)

            if not _coconut_case_match_check_2:  #191 (line in Coconut source)
                if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #191 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut.getattr(list, '__match_args__', ())  # type: _coconut.typing.Any  #191 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_48, _coconut.tuple):  #191 (line in Coconut source)
                        raise _coconut.TypeError("list.__match_args__ must be a tuple")  #191 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_48) < 0:  #191 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'list' only supports %s)" % (_coconut.len(_coconut_match_temp_48),))  #191 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #191 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #191 (line in Coconut source)
            return _coconut_tail_call(Array, tuple(map(_from_plain, x)))  #192 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #193 (line in Coconut source)
        _coconut_case_match_check_2 = True  #193 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #193 (line in Coconut source)
            return _coconut_tail_call(Object, _coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #194 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut.match_already_handled()  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #196 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #197 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #202 (line in Coconut source)
    return _coconut_tail_call(_json.dumps(_plain(toJSON(x)), separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode, "utf-8")  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #205 (line in Coconut source)

@_coconut_tco  #206 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #206 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #210 (line in Coconut source)
    return _coconut_tail_call(_json.dumps(_plain(toJSON(x)), indent=indent, ensure_ascii=False, allow_nan=False).encode, "utf-8")  #211 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #216 (line in Coconut source)

class _coconut_case_data_Result(_coconut.case_data):  #217 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #220 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
_coconut_case_data_Result.__name__ = _coconut_case_data_Result.__qualname__ = _coconut_py_str('Result')  #217 (line in Coconut source)
class Error(_coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut_case_data_Result, _coconut.case_data_variant):  #221 (line in Coconut source)
    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('msg',)  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #221 (line in Coconut source)

class Success(_coconut.typing.NamedTuple("Success", [("x", 'T.Any')]), _coconut_case_data_Result, _coconut.case_data_variant):  #222 (line in Coconut source)
    __slots__ = ()  #222 (line in Coconut source)
    _coconut_is_data = True  #222 (line in Coconut source)
    __match_args__ = ('x',)  #222 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #222 (line in Coconut source)
    def __eq__(self, other):  #222 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #222 (line in Coconut source)
    def __hash__(self):  #222 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #222 (line in Coconut source)



if TYPE_CHECKING:  #217 (line in Coconut source)
    Result = Error | Success  #217 (line in Coconut source)
else:  #217 (line in Coconut source)
    Result = _coconut_case_data_Result  #217 (line in Coconut source)

def _type_name(tp: T.Any) -> str:  #225 (line in Coconut source)
    return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #228 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #229 (line in Coconut source)
    return _coconut_tail_call(Left, "parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(tp_name), _coconut_format_1=(expected), _coconut_format_2=(_value_type_name(v))))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #232 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def _sequence(results: T.Iterable[Either]) -> Either:  #233 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #234 (line in Coconut source)
    values: T.List[T.Any] = []  #235 (line in Coconut source)
    for r in results:  #236 (line in Coconut source)
        if (isinstance)(r, Left):  #237 (line in Coconut source)
            return r  #238 (line in Coconut source)
        values.append(r.x)  # NOQA (collecting the results)  #239 (line in Coconut source)
    return _coconut_tail_call(Right, values)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #242 (line in Coconut source)

def _at(path: str, result: Either) -> Either:  #243 (line in Coconut source)
# prefixes a failure's message with where it happened (aeson's JSONPath)
    return Left(path + _path_sep(result.x)) if (isinstance)(result, Left) else result  #245 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  # (helpers rather than f-strings inside generators, which crash the released formatter)  #248 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def _index_path(i: int) -> str:  #249 (line in Coconut source)
    return _coconut_tail_call("[{_coconut_format_0}]".format, _coconut_format_0=(i))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_path)  #251 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def _key_path(key: str) -> str:  #252 (line in Coconut source)
    return _coconut_tail_call(".{_coconut_format_0}".format, _coconut_format_0=(key))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_path)  #254 (line in Coconut source)

def _path_sep(msg: str) -> str:  #255 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #258 (line in Coconut source)

def _type_hints(cls: T.Any) -> T.Dict[str, T.Any]:  #259 (line in Coconut source)
    return T.get_type_hints(cls) if hasattr(cls, "__annotations__") else {}  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_hints)  #262 (line in Coconut source)

def _is_optional(tp: T.Any) -> bool:  #263 (line in Coconut source)
    _coconut_where_origin_0 = T.get_origin(tp) or tp  #265 (line in Coconut source)


    return _coconut_where_origin_0 is Maybe or _coconut_where_origin_0 is Just or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #263 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def _parse(tp: T.Any, v: Value) -> Either:  #268 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #269 (line in Coconut source)
    origin: T.Any = T.get_origin(tp) or tp  #270 (line in Coconut source)
    args = T.get_args(tp)  #271 (line in Coconut source)
    if origin is Value or (isinstance)(origin, type) and issubclass(origin, Value):  #272 (line in Coconut source)
        return Right(v) if (isinstance)(v, origin) else _mismatch(_type_name(origin), origin.__name__, v)  #273 (line in Coconut source)
    if hasattr(origin, "__parseJSON__"):  #274 (line in Coconut source)
        return _coconut_tail_call(origin.__parseJSON__, v, *args)  #275 (line in Coconut source)
    _coconut_case_match_to_3 = v  #276 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #277 (line in Coconut source)
    _coconut_case_match_check_3 = True  #277 (line in Coconut source)
    if _coconut_case_match_check_3 and not (origin is T.Any or origin is object):  #277 (line in Coconut source)
        _coconut_case_match_check_3 = False  #277 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #277 (line in Coconut source)
        return _coconut_tail_call(Right, _plain(v))  #278 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #279 (line in Coconut source)
        _coconut_match_temp_50 = Null  #279 (line in Coconut source)
        _coconut_match_temp_49 = _coconut.getattr(_coconut_match_temp_50, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_50)  #279 (line in Coconut source)
        _coconut_case_match_check_3 = True  #279 (line in Coconut source)
        if _coconut_case_match_check_3:  #279 (line in Coconut source)
            _coconut_case_match_check_3 = False  #279 (line in Coconut source)
            if not _coconut_case_match_check_3:  #279 (line in Coconut source)
                if (_coconut_match_temp_49) and (_coconut.isinstance(_coconut_case_match_to_3, Null)):  #279 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 0  #279 (line in Coconut source)
                    if _coconut_match_temp_51:  #279 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #279 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #279 (line in Coconut source)
                if (not _coconut_match_temp_49) and (_coconut.isinstance(_coconut_case_match_to_3, Null)):  #279 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #279 (line in Coconut source)
                if _coconut_case_match_check_3:  #279 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #279 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #279 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #279 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #279 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #279 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #279 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut.getattr(Null, '__match_args__', ())  # type: _coconut.typing.Any  #279 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_52, _coconut.tuple):  #279 (line in Coconut source)
                                raise _coconut.TypeError("Null.__match_args__ must be a tuple")  #279 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_52) < 0:  #279 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Null' only supports %s)" % (_coconut.len(_coconut_match_temp_52),))  #279 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #279 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is type(None) or tp is None):  #279 (line in Coconut source)
            _coconut_case_match_check_3 = False  #279 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #279 (line in Coconut source)
            return _coconut_tail_call(Right, None)  #280 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #281 (line in Coconut source)
        _coconut_case_match_check_3 = True  #281 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is type(None) or tp is None):  #281 (line in Coconut source)
            _coconut_case_match_check_3 = False  #281 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #281 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "()", "Null", v)  #282 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #283 (line in Coconut source)
        if TYPE_CHECKING:  #283 (line in Coconut source)
            b = _coconut_sentinel  #283 (line in Coconut source)
        _coconut_match_temp_54 = Bool  #283 (line in Coconut source)
        _coconut_match_temp_53 = _coconut.getattr(_coconut_match_temp_54, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_54)  #283 (line in Coconut source)
        _coconut_case_match_check_3 = True  #283 (line in Coconut source)
        if _coconut_case_match_check_3:  #283 (line in Coconut source)
            _coconut_case_match_check_3 = False  #283 (line in Coconut source)
            if not _coconut_case_match_check_3:  #283 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #283 (line in Coconut source)
                if (_coconut_match_temp_53) and (_coconut.isinstance(_coconut_case_match_to_3, Bool)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #283 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_case_match_to_3[0]  #283 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 1  #283 (line in Coconut source)
                    if _coconut_match_temp_55:  #283 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #283 (line in Coconut source)
                if _coconut_case_match_check_3:  #283 (line in Coconut source)
                    if _coconut_match_set_name_b is not _coconut_sentinel:  #283 (line in Coconut source)
                        b = _coconut_match_set_name_b  #283 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #283 (line in Coconut source)
                if (not _coconut_match_temp_53) and (_coconut.isinstance(_coconut_case_match_to_3, Bool)):  #283 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #283 (line in Coconut source)
                if _coconut_case_match_check_3:  #283 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #283 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #283 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #283 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #283 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_case_match_to_3  #283 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #283 (line in Coconut source)
                        if _coconut_case_match_check_3:  #283 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #283 (line in Coconut source)
                                b = _coconut_match_set_name_b  #283 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #283 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_sentinel  #283 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #283 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut.getattr(Bool, '__match_args__', ())  # type: _coconut.typing.Any  #283 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_56, _coconut.tuple):  #283 (line in Coconut source)
                                raise _coconut.TypeError("Bool.__match_args__ must be a tuple")  #283 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_56) < 1:  #283 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Bool' only supports %s)" % (_coconut.len(_coconut_match_temp_56),))  #283 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_56[0], _coconut_sentinel)  #283 (line in Coconut source)
                            if _coconut_match_temp_57 is not _coconut_sentinel:  #283 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_57  #283 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #283 (line in Coconut source)
                        if _coconut_case_match_check_3:  #283 (line in Coconut source)
                            if _coconut_match_set_name_b is not _coconut_sentinel:  #283 (line in Coconut source)
                                b = _coconut_match_set_name_b  #283 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is bool):  #283 (line in Coconut source)
            _coconut_case_match_check_3 = False  #283 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #283 (line in Coconut source)
            return _coconut_tail_call(Right, b)  #284 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #285 (line in Coconut source)
        _coconut_case_match_check_3 = True  #285 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is bool):  #285 (line in Coconut source)
            _coconut_case_match_check_3 = False  #285 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #285 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Bool", "Bool", v)  #286 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #287 (line in Coconut source)
        if TYPE_CHECKING:  #287 (line in Coconut source)
            n = _coconut_sentinel  #287 (line in Coconut source)
        _coconut_match_temp_59 = Number  #287 (line in Coconut source)
        _coconut_match_temp_58 = _coconut.getattr(_coconut_match_temp_59, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_59)  #287 (line in Coconut source)
        _coconut_case_match_check_3 = True  #287 (line in Coconut source)
        if _coconut_case_match_check_3:  #287 (line in Coconut source)
            _coconut_case_match_check_3 = False  #287 (line in Coconut source)
            if not _coconut_case_match_check_3:  #287 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #287 (line in Coconut source)
                if (_coconut_match_temp_58) and (_coconut.isinstance(_coconut_case_match_to_3, Number)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #287 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_case_match_to_3[0]  #287 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 1  #287 (line in Coconut source)
                    if _coconut_match_temp_60:  #287 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #287 (line in Coconut source)
                if _coconut_case_match_check_3:  #287 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #287 (line in Coconut source)
                        n = _coconut_match_set_name_n  #287 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #287 (line in Coconut source)
                if (not _coconut_match_temp_58) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #287 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #287 (line in Coconut source)
                if _coconut_case_match_check_3:  #287 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #287 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #287 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #287 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #287 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_case_match_to_3  #287 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #287 (line in Coconut source)
                        if _coconut_case_match_check_3:  #287 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #287 (line in Coconut source)
                                n = _coconut_match_set_name_n  #287 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #287 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_sentinel  #287 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #287 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #287 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_61, _coconut.tuple):  #287 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #287 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_61) < 1:  #287 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_61),))  #287 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_61[0], _coconut_sentinel)  #287 (line in Coconut source)
                            if _coconut_match_temp_62 is not _coconut_sentinel:  #287 (line in Coconut source)
                                _coconut_match_set_name_n = _coconut_match_temp_62  #287 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #287 (line in Coconut source)
                        if _coconut_case_match_check_3:  #287 (line in Coconut source)
                            if _coconut_match_set_name_n is not _coconut_sentinel:  #287 (line in Coconut source)
                                n = _coconut_match_set_name_n  #287 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is int and ((isinstance)(n, int) or n == int(n))):  #287 (line in Coconut source)
            _coconut_case_match_check_3 = False  #287 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #287 (line in Coconut source)
            return _coconut_tail_call(Right, int(n))  #288 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #289 (line in Coconut source)
        if TYPE_CHECKING:  #289 (line in Coconut source)
            m = _coconut_sentinel  #289 (line in Coconut source)
        _coconut_match_temp_64 = Number  #289 (line in Coconut source)
        _coconut_match_temp_63 = _coconut.getattr(_coconut_match_temp_64, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_64)  #289 (line in Coconut source)
        _coconut_case_match_check_3 = True  #289 (line in Coconut source)
        if _coconut_case_match_check_3:  #289 (line in Coconut source)
            _coconut_case_match_check_3 = False  #289 (line in Coconut source)
            if not _coconut_case_match_check_3:  #289 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #289 (line in Coconut source)
                if (_coconut_match_temp_63) and (_coconut.isinstance(_coconut_case_match_to_3, Number)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #289 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_case_match_to_3[0]  #289 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 1  #289 (line in Coconut source)
                    if _coconut_match_temp_65:  #289 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #289 (line in Coconut source)
                if _coconut_case_match_check_3:  #289 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #289 (line in Coconut source)
                        m = _coconut_match_set_name_m  #289 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #289 (line in Coconut source)
                if (not _coconut_match_temp_63) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #289 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #289 (line in Coconut source)
                if _coconut_case_match_check_3:  #289 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #289 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #289 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_sentinel  #289 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #289 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_case_match_to_3  #289 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #289 (line in Coconut source)
                        if _coconut_case_match_check_3:  #289 (line in Coconut source)
                            if _coconut_match_set_name_m is not _coconut_sentinel:  #289 (line in Coconut source)
                                m = _coconut_match_set_name_m  #289 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #289 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_sentinel  #289 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #289 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #289 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_66, _coconut.tuple):  #289 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #289 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_66) < 1:  #289 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_66),))  #289 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_66[0], _coconut_sentinel)  #289 (line in Coconut source)
                            if _coconut_match_temp_67 is not _coconut_sentinel:  #289 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_67  #289 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #289 (line in Coconut source)
                        if _coconut_case_match_check_3:  #289 (line in Coconut source)
                            if _coconut_match_set_name_m is not _coconut_sentinel:  #289 (line in Coconut source)
                                m = _coconut_match_set_name_m  #289 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is int):  #289 (line in Coconut source)
            _coconut_case_match_check_3 = False  #289 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #289 (line in Coconut source)
            return _coconut_tail_call(Left, "parsing Int failed, unexpected floating number {_coconut_format_0}".format(_coconut_format_0=(m)))  #290 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #291 (line in Coconut source)
        _coconut_case_match_check_3 = True  #291 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is int):  #291 (line in Coconut source)
            _coconut_case_match_check_3 = False  #291 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #291 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Int", "Number", v)  #292 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #293 (line in Coconut source)
        if TYPE_CHECKING:  #293 (line in Coconut source)
            f = _coconut_sentinel  #293 (line in Coconut source)
        _coconut_match_temp_69 = Number  #293 (line in Coconut source)
        _coconut_match_temp_68 = _coconut.getattr(_coconut_match_temp_69, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_69)  #293 (line in Coconut source)
        _coconut_case_match_check_3 = True  #293 (line in Coconut source)
        if _coconut_case_match_check_3:  #293 (line in Coconut source)
            _coconut_case_match_check_3 = False  #293 (line in Coconut source)
            if not _coconut_case_match_check_3:  #293 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #293 (line in Coconut source)
                if (_coconut_match_temp_68) and (_coconut.isinstance(_coconut_case_match_to_3, Number)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #293 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_case_match_to_3[0]  #293 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 1  #293 (line in Coconut source)
                    if _coconut_match_temp_70:  #293 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #293 (line in Coconut source)
                if _coconut_case_match_check_3:  #293 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #293 (line in Coconut source)
                        f = _coconut_match_set_name_f  #293 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #293 (line in Coconut source)
                if (not _coconut_match_temp_68) and (_coconut.isinstance(_coconut_case_match_to_3, Number)):  #293 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #293 (line in Coconut source)
                if _coconut_case_match_check_3:  #293 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #293 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #293 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_sentinel  #293 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #293 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_case_match_to_3  #293 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #293 (line in Coconut source)
                        if _coconut_case_match_check_3:  #293 (line in Coconut source)
                            if _coconut_match_set_name_f is not _coconut_sentinel:  #293 (line in Coconut source)
                                f = _coconut_match_set_name_f  #293 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #293 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_sentinel  #293 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #293 (line in Coconut source)
                            _coconut_match_temp_71 = _coconut.getattr(Number, '__match_args__', ())  # type: _coconut.typing.Any  #293 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_71, _coconut.tuple):  #293 (line in Coconut source)
                                raise _coconut.TypeError("Number.__match_args__ must be a tuple")  #293 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_71) < 1:  #293 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Number' only supports %s)" % (_coconut.len(_coconut_match_temp_71),))  #293 (line in Coconut source)
                            _coconut_match_temp_72 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_71[0], _coconut_sentinel)  #293 (line in Coconut source)
                            if _coconut_match_temp_72 is not _coconut_sentinel:  #293 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_72  #293 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #293 (line in Coconut source)
                        if _coconut_case_match_check_3:  #293 (line in Coconut source)
                            if _coconut_match_set_name_f is not _coconut_sentinel:  #293 (line in Coconut source)
                                f = _coconut_match_set_name_f  #293 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is float):  #293 (line in Coconut source)
            _coconut_case_match_check_3 = False  #293 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #293 (line in Coconut source)
            return _coconut_tail_call(Right, float(f))  #294 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #295 (line in Coconut source)
        _coconut_case_match_check_3 = True  #295 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is float):  #295 (line in Coconut source)
            _coconut_case_match_check_3 = False  #295 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #295 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Double", "Number", v)  #296 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #297 (line in Coconut source)
        if TYPE_CHECKING:  #297 (line in Coconut source)
            text = _coconut_sentinel  #297 (line in Coconut source)
        _coconut_match_temp_74 = String  #297 (line in Coconut source)
        _coconut_match_temp_73 = _coconut.getattr(_coconut_match_temp_74, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_74)  #297 (line in Coconut source)
        _coconut_case_match_check_3 = True  #297 (line in Coconut source)
        if _coconut_case_match_check_3:  #297 (line in Coconut source)
            _coconut_case_match_check_3 = False  #297 (line in Coconut source)
            if not _coconut_case_match_check_3:  #297 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #297 (line in Coconut source)
                if (_coconut_match_temp_73) and (_coconut.isinstance(_coconut_case_match_to_3, String)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #297 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_case_match_to_3[0]  #297 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 1  #297 (line in Coconut source)
                    if _coconut_match_temp_75:  #297 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #297 (line in Coconut source)
                if _coconut_case_match_check_3:  #297 (line in Coconut source)
                    if _coconut_match_set_name_text is not _coconut_sentinel:  #297 (line in Coconut source)
                        text = _coconut_match_set_name_text  #297 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #297 (line in Coconut source)
                if (not _coconut_match_temp_73) and (_coconut.isinstance(_coconut_case_match_to_3, String)):  #297 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #297 (line in Coconut source)
                if _coconut_case_match_check_3:  #297 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #297 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #297 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #297 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #297 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_case_match_to_3  #297 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #297 (line in Coconut source)
                        if _coconut_case_match_check_3:  #297 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #297 (line in Coconut source)
                                text = _coconut_match_set_name_text  #297 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #297 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_sentinel  #297 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #297 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #297 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_76, _coconut.tuple):  #297 (line in Coconut source)
                                raise _coconut.TypeError("String.__match_args__ must be a tuple")  #297 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_76) < 1:  #297 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_76),))  #297 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_76[0], _coconut_sentinel)  #297 (line in Coconut source)
                            if _coconut_match_temp_77 is not _coconut_sentinel:  #297 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_77  #297 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #297 (line in Coconut source)
                        if _coconut_case_match_check_3:  #297 (line in Coconut source)
                            if _coconut_match_set_name_text is not _coconut_sentinel:  #297 (line in Coconut source)
                                text = _coconut_match_set_name_text  #297 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is str):  #297 (line in Coconut source)
            _coconut_case_match_check_3 = False  #297 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #297 (line in Coconut source)
            return _coconut_tail_call(Right, text)  #298 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #299 (line in Coconut source)
        _coconut_case_match_check_3 = True  #299 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is str):  #299 (line in Coconut source)
            _coconut_case_match_check_3 = False  #299 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #299 (line in Coconut source)
            return _coconut_tail_call(_mismatch, "Text", "String", v)  #300 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #301 (line in Coconut source)
        _coconut_case_match_check_3 = True  #301 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is T.Union):  #301 (line in Coconut source)
            _coconut_case_match_check_3 = False  #301 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #301 (line in Coconut source)
            return _coconut_tail_call(_parse_union, tp, args, v)  #302 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #303 (line in Coconut source)
        _coconut_case_match_check_3 = True  #303 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is Maybe or origin is Just):  #303 (line in Coconut source)
            _coconut_case_match_check_3 = False  #303 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #303 (line in Coconut source)
            return Right(nothing) if (isinstance)(v, Null) else (fmap)(Just, _parse(args[0] if args else T.Any, v))  #304 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #305 (line in Coconut source)
        if TYPE_CHECKING:  #305 (line in Coconut source)
            items = _coconut_sentinel  #305 (line in Coconut source)
        _coconut_match_temp_79 = Object  #305 (line in Coconut source)
        _coconut_match_temp_78 = _coconut.getattr(_coconut_match_temp_79, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_79)  #305 (line in Coconut source)
        _coconut_case_match_check_3 = True  #305 (line in Coconut source)
        if _coconut_case_match_check_3:  #305 (line in Coconut source)
            _coconut_case_match_check_3 = False  #305 (line in Coconut source)
            if not _coconut_case_match_check_3:  #305 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #305 (line in Coconut source)
                if (_coconut_match_temp_78) and (_coconut.isinstance(_coconut_case_match_to_3, Object)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #305 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_case_match_to_3[0]  #305 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 1  #305 (line in Coconut source)
                    if _coconut_match_temp_80:  #305 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #305 (line in Coconut source)
                if _coconut_case_match_check_3:  #305 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #305 (line in Coconut source)
                        items = _coconut_match_set_name_items  #305 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #305 (line in Coconut source)
                if (not _coconut_match_temp_78) and (_coconut.isinstance(_coconut_case_match_to_3, Object)):  #305 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #305 (line in Coconut source)
                if _coconut_case_match_check_3:  #305 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #305 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #305 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #305 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #305 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_case_match_to_3  #305 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #305 (line in Coconut source)
                        if _coconut_case_match_check_3:  #305 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #305 (line in Coconut source)
                                items = _coconut_match_set_name_items  #305 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #305 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #305 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #305 (line in Coconut source)
                            _coconut_match_temp_81 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #305 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_81, _coconut.tuple):  #305 (line in Coconut source)
                                raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #305 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_81) < 1:  #305 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_81),))  #305 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_81[0], _coconut_sentinel)  #305 (line in Coconut source)
                            if _coconut_match_temp_82 is not _coconut_sentinel:  #305 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_82  #305 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #305 (line in Coconut source)
                        if _coconut_case_match_check_3:  #305 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #305 (line in Coconut source)
                                items = _coconut_match_set_name_items  #305 (line in Coconut source)




        if _coconut_case_match_check_3 and not (origin is Either and len(items) == 1 and ("Left" in items or "Right" in items)):  #305 (line in Coconut source)
            _coconut_case_match_check_3 = False  #305 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #305 (line in Coconut source)
            return _coconut_tail_call(_parse_either, args, items)  #306 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #307 (line in Coconut source)
        _coconut_case_match_check_3 = True  #307 (line in Coconut source)
        if _coconut_case_match_check_3 and not (origin is Either):  #307 (line in Coconut source)
            _coconut_case_match_check_3 = False  #307 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #307 (line in Coconut source)
            return _coconut_tail_call(Left, 'parsing Either failed, expected an object with a single property "Left" or "Right"')  #308 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #309 (line in Coconut source)
        _coconut_case_match_check_3 = True  #309 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #309 (line in Coconut source)
            pass  #310 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #276 (line in Coconut source)
        if TYPE_CHECKING:  #276 (line in Coconut source)
            _coconut.match_already_handled()  #276 (line in Coconut source)

    return _coconut_tail_call(_parse_structure, tp, origin, args, v)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #313 (line in Coconut source)

def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #314 (line in Coconut source)
    return (Left("parsing {_coconut_format_0} failed, no alternative matched {_coconut_format_1}".format(_coconut_format_0=(_type_name(tp)), _coconut_format_1=(_value_type_name(v)))) if (__coconut_none_coalesce_0__ := next((r for r in (_parse(a, v) for a in args) if (isinstance)(r, Right)), None)) is None else __coconut_none_coalesce_0__)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #319 (line in Coconut source)

def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #320 (line in Coconut source)
    return ((fmap)(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"]))) if "Left" in items else (fmap)(Right, _at('.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"]))))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #326 (line in Coconut source)

_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #327 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #328 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping)  #329 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def _parse_structure(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #332 (line in Coconut source)
    if origin is tuple or origin in _SEQUENCES or origin in _SETS:  #333 (line in Coconut source)
        return (_parse_array(tp, origin, args, v.elems) if (isinstance)(v, Array) else _mismatch(_type_name(tp), "Array", v))  #334 (line in Coconut source)
    if origin in _MAPPINGS:  #337 (line in Coconut source)
        return _parse_mapping(args, v.items) if (isinstance)(v, Object) else _mismatch(_type_name(tp), "Object", v)  #338 (line in Coconut source)
    if hasattr(origin, "_fields"):  #339 (line in Coconut source)
        return _coconut_tail_call(_parse_data, origin, v)  #340 (line in Coconut source)
    if (isinstance)(origin, type) and _cases(origin):  #341 (line in Coconut source)
        return _coconut_tail_call(_parse_case_data, origin, v)  #342 (line in Coconut source)
    raise TypeError("no FromJSON instance for " + _type_name(tp))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_structure)  #345 (line in Coconut source)

@_coconut_tco  #346 (line in Coconut source)
def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #346 (line in Coconut source)
    elem_tp = args[0] if args else T.Any  #347 (line in Coconut source)
    if origin is not tuple:  #348 (line in Coconut source)
        return _coconut_tail_call((fmap), origin if origin in (list, frozenset, set) else list if origin in _SEQUENCES else frozenset, _parse_elems([elem_tp,] * len(elems), elems))  #349 (line in Coconut source)
    if len(args) == 2 and args[1] is Ellipsis:  #352 (line in Coconut source)
        return _coconut_tail_call((fmap), tuple, _parse_elems([elem_tp,] * len(elems), elems))  #353 (line in Coconut source)
    if args and len(args) != len(elems):  #354 (line in Coconut source)
        return _coconut_tail_call(Left, "parsing {_coconut_format_0}-tuple failed, expected an array of length {_coconut_format_1}, but encountered an array of length {_coconut_format_2}".format(_coconut_format_0=(len(args)), _coconut_format_1=(len(args)), _coconut_format_2=(len(elems))))  #355 (line in Coconut source)
    return _coconut_tail_call((fmap), tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_array)  #360 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: T.Sequence[Value]) -> Either:  #361 (line in Coconut source)
    return _coconut_tail_call(_sequence, (_at(_index_path(i), _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #364 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def _parse_key(tp: T.Any, key: str) -> Either:  #365 (line in Coconut source)
    if tp is int:  #366 (line in Coconut source)
        try:  #367 (line in Coconut source)
            return Right(int(key))  #368 (line in Coconut source)
        except ValueError:  #369 (line in Coconut source)
            return _coconut_tail_call(Left, "parsing Int failed, could not parse key {_coconut_format_0!r}".format(_coconut_format_0=(key)))  #370 (line in Coconut source)
    return _coconut_tail_call(Right, key)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_key)  #373 (line in Coconut source)

def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #374 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #379 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #380 (line in Coconut source)


    return (fmap)(dict, _sequence(((_both)(_parse_key(_coconut_where_key_tp_0, k), _at(_key_path(k), _parse(_coconut_where_value_tp_0, item))) for k, item in items.items())))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #374 (line in Coconut source)

def _both(a: Either, b: Either) -> Either:  #383 (line in Coconut source)
    return a if (isinstance)(a, Left) else b if (isinstance)(b, Left) else Right((a.x, b.x))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #386 (line in Coconut source)

@_coconut_tco  #387 (line in Coconut source)
def _parse_data(cls: T.Any, v: Value) -> Either:  #387 (line in Coconut source)
    """A data type (or a case of a case data type) from an Object of its fields."""  #388 (line in Coconut source)
    if not (isinstance)(v, Object):  #389 (line in Coconut source)
        return _coconut_tail_call(_mismatch, cls.__name__, "Object", v)  #390 (line in Coconut source)
    items = v.items  #391 (line in Coconut source)
    hints = _type_hints(cls)  #392 (line in Coconut source)
    results: T.List[Either] = []  #393 (line in Coconut source)
    for name in cls._fields:  #394 (line in Coconut source)
        tp = hints.get(name, T.Any)  #395 (line in Coconut source)
        if name in items:  #396 (line in Coconut source)
            results.append(_at(_key_path(name), _parse(tp, items[name])))  # NOQA (collecting the fields)  #397 (line in Coconut source)
        elif _is_optional(tp):  #398 (line in Coconut source)
            results.append(Right(nothing if (T.get_origin(tp) or tp) in (Maybe, Just) else None))  # NOQA (collecting the fields)  #399 (line in Coconut source)
        else:  #400 (line in Coconut source)
            return Left('parsing {_coconut_format_0} failed, key "{_coconut_format_1}" not found'.format(_coconut_format_0=(cls.__name__), _coconut_format_1=(name)))  #401 (line in Coconut source)
    return _coconut_tail_call((fmap), lambda fields: cls(*fields), _sequence(results))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #404 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def _parse_case_data(base: T.Any, v: Value) -> Either:  #405 (line in Coconut source)
    """A case data type: from its case's name, or an Object with a "tag" naming the case."""  #406 (line in Coconut source)
    cases = {c.__name__: c for c in _cases(base)}  #407 (line in Coconut source)
    _coconut_case_match_to_4 = v  #408 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #409 (line in Coconut source)
    if TYPE_CHECKING:  #409 (line in Coconut source)
        text = _coconut_sentinel  #409 (line in Coconut source)
    _coconut_match_temp_84 = String  #409 (line in Coconut source)
    _coconut_match_temp_83 = _coconut.getattr(_coconut_match_temp_84, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_84)  #409 (line in Coconut source)
    _coconut_case_match_check_4 = True  #409 (line in Coconut source)
    if _coconut_case_match_check_4:  #409 (line in Coconut source)
        _coconut_case_match_check_4 = False  #409 (line in Coconut source)
        if not _coconut_case_match_check_4:  #409 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #409 (line in Coconut source)
            if (_coconut_match_temp_83) and (_coconut.isinstance(_coconut_case_match_to_4, String)) and (_coconut.len(_coconut_case_match_to_4) >= 1):  #409 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_case_match_to_4[0]  #409 (line in Coconut source)
                _coconut_match_temp_85 = _coconut.len(_coconut_case_match_to_4) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_case_match_to_4[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_case_match_to_4) == 1  #409 (line in Coconut source)
                if _coconut_match_temp_85:  #409 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #409 (line in Coconut source)
            if _coconut_case_match_check_4:  #409 (line in Coconut source)
                if _coconut_match_set_name_text is not _coconut_sentinel:  #409 (line in Coconut source)
                    text = _coconut_match_set_name_text  #409 (line in Coconut source)

        if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #409 (line in Coconut source)
            if (not _coconut_match_temp_83) and (_coconut.isinstance(_coconut_case_match_to_4, String)):  #409 (line in Coconut source)
                _coconut_case_match_check_4 = True  #409 (line in Coconut source)
            if _coconut_case_match_check_4:  #409 (line in Coconut source)
                _coconut_case_match_check_4 = False  #409 (line in Coconut source)
                if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #409 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #409 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #409 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_case_match_to_4  #409 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #409 (line in Coconut source)
                    if _coconut_case_match_check_4:  #409 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #409 (line in Coconut source)
                            text = _coconut_match_set_name_text  #409 (line in Coconut source)

                if not _coconut_case_match_check_4:  #409 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #409 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #409 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut.getattr(String, '__match_args__', ())  # type: _coconut.typing.Any  #409 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_86, _coconut.tuple):  #409 (line in Coconut source)
                            raise _coconut.TypeError("String.__match_args__ must be a tuple")  #409 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_86) < 1:  #409 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'String' only supports %s)" % (_coconut.len(_coconut_match_temp_86),))  #409 (line in Coconut source)
                        _coconut_match_temp_87 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_86[0], _coconut_sentinel)  #409 (line in Coconut source)
                        if _coconut_match_temp_87 is not _coconut_sentinel:  #409 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_87  #409 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #409 (line in Coconut source)
                    if _coconut_case_match_check_4:  #409 (line in Coconut source)
                        if _coconut_match_set_name_text is not _coconut_sentinel:  #409 (line in Coconut source)
                            text = _coconut_match_set_name_text  #409 (line in Coconut source)




    if _coconut_case_match_check_4 and not (_all_nullary(base) and text in cases):  #409 (line in Coconut source)
        _coconut_case_match_check_4 = False  #409 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #409 (line in Coconut source)
        return _coconut_tail_call(Right, cases[text]())  #410 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #411 (line in Coconut source)
        if TYPE_CHECKING:  #411 (line in Coconut source)
            items = _coconut_sentinel  #411 (line in Coconut source)
        _coconut_match_temp_89 = Object  #411 (line in Coconut source)
        _coconut_match_temp_88 = _coconut.getattr(_coconut_match_temp_89, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_89)  #411 (line in Coconut source)
        _coconut_case_match_check_4 = True  #411 (line in Coconut source)
        if _coconut_case_match_check_4:  #411 (line in Coconut source)
            _coconut_case_match_check_4 = False  #411 (line in Coconut source)
            if not _coconut_case_match_check_4:  #411 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #411 (line in Coconut source)
                if (_coconut_match_temp_88) and (_coconut.isinstance(_coconut_case_match_to_4, Object)) and (_coconut.len(_coconut_case_match_to_4) >= 1):  #411 (line in Coconut source)
                    _coconut_match_set_name_items = _coconut_case_match_to_4[0]  #411 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut.len(_coconut_case_match_to_4) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_case_match_to_4[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_case_match_to_4) == 1  #411 (line in Coconut source)
                    if _coconut_match_temp_90:  #411 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #411 (line in Coconut source)
                if _coconut_case_match_check_4:  #411 (line in Coconut source)
                    if _coconut_match_set_name_items is not _coconut_sentinel:  #411 (line in Coconut source)
                        items = _coconut_match_set_name_items  #411 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #411 (line in Coconut source)
                if (not _coconut_match_temp_88) and (_coconut.isinstance(_coconut_case_match_to_4, Object)):  #411 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #411 (line in Coconut source)
                if _coconut_case_match_check_4:  #411 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #411 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #411 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #411 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #411 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_case_match_to_4  #411 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #411 (line in Coconut source)
                        if _coconut_case_match_check_4:  #411 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #411 (line in Coconut source)
                                items = _coconut_match_set_name_items  #411 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #411 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_sentinel  #411 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #411 (line in Coconut source)
                            _coconut_match_temp_91 = _coconut.getattr(Object, '__match_args__', ())  # type: _coconut.typing.Any  #411 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_91, _coconut.tuple):  #411 (line in Coconut source)
                                raise _coconut.TypeError("Object.__match_args__ must be a tuple")  #411 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_91) < 1:  #411 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Object' only supports %s)" % (_coconut.len(_coconut_match_temp_91),))  #411 (line in Coconut source)
                            _coconut_match_temp_92 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_91[0], _coconut_sentinel)  #411 (line in Coconut source)
                            if _coconut_match_temp_92 is not _coconut_sentinel:  #411 (line in Coconut source)
                                _coconut_match_set_name_items = _coconut_match_temp_92  #411 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #411 (line in Coconut source)
                        if _coconut_case_match_check_4:  #411 (line in Coconut source)
                            if _coconut_match_set_name_items is not _coconut_sentinel:  #411 (line in Coconut source)
                                items = _coconut_match_set_name_items  #411 (line in Coconut source)




        if _coconut_case_match_check_4 and not ("tag" in items and (isinstance)(items["tag"], String) and items["tag"].text in cases):  #411 (line in Coconut source)
            _coconut_case_match_check_4 = False  #411 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #411 (line in Coconut source)
            return _coconut_tail_call(_parse_data, cases[items["tag"].text], v)  #412 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #413 (line in Coconut source)
        _coconut_case_match_check_4 = True  #413 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #413 (line in Coconut source)
            pass  #414 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #408 (line in Coconut source)
        if TYPE_CHECKING:  #408 (line in Coconut source)
            _coconut.match_already_handled()  #408 (line in Coconut source)

    return _coconut_tail_call(Left, "parsing {_coconut_format_0} failed, expected one of the tags {_coconut_format_1!r}".format(_coconut_format_0=(base.__name__), _coconut_format_1=(sorted(cases))))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_case_data)  #417 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def fromJSON(tp: T.Any, v: Value) -> Result:  #418 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #421 (line in Coconut source)
    return _coconut_tail_call(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))), _parse(tp, v))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #424 (line in Coconut source)

@_coconut_tco  #425 (line in Coconut source)
def parseJSON(tp: T.Any, v: Value) -> Either:  #425 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #429 (line in Coconut source)
    return _coconut_tail_call(_parse, tp, v)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #432 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def eitherDecode(tp: T.Any, s: T.Union[bytes, str]) -> Either:  #433 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #436 (line in Coconut source)
    try:  #437 (line in Coconut source)
        plain = _json.loads(s)  #438 (line in Coconut source)
    except ValueError as err:  #439 (line in Coconut source)
        return _coconut_tail_call(Left, "Error in $: {_coconut_format_0}".format(_coconut_format_0=(err)))  #440 (line in Coconut source)
    return _coconut_tail_call((_with_path_prefix), _parse(tp, _from_plain(plain)))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #443 (line in Coconut source)

def _with_path_prefix(result: Either) -> Either:  #444 (line in Coconut source)
# aeson's messages read "Error in $.path: message"
    return Left("Error in $" + _path_sep(result.x)) if (isinstance)(result, Left) else result  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #448 (line in Coconut source)

@_coconut_tco  #449 (line in Coconut source)
def decode(tp: T.Any, s: T.Union[bytes, str]) -> Maybe:  #449 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #452 (line in Coconut source)
    return _coconut_tail_call(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)), eitherDecode(tp, s))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #455 (line in Coconut source)

decodeStrict = decode  #456 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #457 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #463 (line in Coconut source)
def parseEither(func: T.Callable[[T.Any,], Either], x: T.Any) -> Either:  #463 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #466 (line in Coconut source)
    return _coconut_tail_call(func, x)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #469 (line in Coconut source)

@_coconut_tco  #470 (line in Coconut source)
def parseMaybe(func: T.Callable[[T.Any,], Either], x: T.Any) -> Maybe:  #470 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #473 (line in Coconut source)
    return _coconut_tail_call(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)), func(x))  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #476 (line in Coconut source)

def _with(name: str, kind: type, func: T.Callable[[T.Any,], Either], v: T.Any) -> Either:  #477 (line in Coconut source)
    return func(v[0]) if (isinstance)(v, kind) else Left("parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(name), _coconut_format_1=(kind.__name__), _coconut_format_2=(_value_type_name(v))))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #482 (line in Coconut source)

@_coconut_tco  #483 (line in Coconut source)
def withObject(name: str, func: T.Callable[[T.Mapping[str, Value],], Either], v: Value) -> Either:  #483 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #486 (line in Coconut source)
    return _coconut_tail_call(_with, name, Object, func, v)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #489 (line in Coconut source)

@_coconut_tco  #490 (line in Coconut source)
def withArray(name: str, func: T.Callable[[T.Tuple[Value, ...],], Either], v: Value) -> Either:  #490 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #493 (line in Coconut source)
    return _coconut_tail_call(_with, name, Array, func, v)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #496 (line in Coconut source)

@_coconut_tco  #497 (line in Coconut source)
def withText(name: str, func: T.Callable[[str,], Either], v: Value) -> Either:  #497 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #500 (line in Coconut source)
    return _coconut_tail_call(_with, name, String, func, v)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #503 (line in Coconut source)

@_coconut_tco  #504 (line in Coconut source)
def withScientific(name: str, func: T.Callable[[T.Union[int, float],], Either], v: Value) -> Either:  #504 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #507 (line in Coconut source)
    return _coconut_tail_call(_with, name, Number, func, v)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #510 (line in Coconut source)

@_coconut_tco  #511 (line in Coconut source)
def withBool(name: str, func: T.Callable[[bool,], Either], v: Value) -> Either:  #511 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #514 (line in Coconut source)
    return _coconut_tail_call(_with, name, Bool, func, v)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #517 (line in Coconut source)

def field(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #518 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #522 (line in Coconut source)
    return _at(_key_path(key), _parse(tp, obj[key])) if key in obj else Left('key "{_coconut_format_0}" not found'.format(_coconut_format_0=(key)))  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #525 (line in Coconut source)

def fieldMaybe(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #526 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #530 (line in Coconut source)
    return Right(nothing) if key not in obj or (isinstance)(obj[key], Null) else (fmap)(Just, field(obj, key, tp))  #531 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #535 (line in Coconut source)

@_coconut_tco  #536 (line in Coconut source)
def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #536 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #540 (line in Coconut source)
    return _coconut_tail_call((fmap), lambda m: m.x if (isinstance)(m, Just) else default, parser)  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #543 (line in Coconut source)

__all__ = ["Value", "Object", "Array", "String", "Number", "Bool", "Null", "object", "pair", "emptyObject", "emptyArray", "toJSON", "encode", "encodePretty", "Result", "Error", "Success", "fromJSON", "parseJSON", "eitherDecode", "eitherDecodeStrict", "decode", "decodeStrict", "parseEither", "parseMaybe", "withObject", "withArray", "withText", "withScientific", "withBool", "field", "fieldMaybe", "_coconut_op_U2e_U21_U3d"]  #544 (line in Coconut source)
