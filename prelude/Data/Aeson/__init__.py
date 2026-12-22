#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x64235cdc

# Compiled with Coconut version 3.4.0-post_dev14
# This file was compiled from ../../../prelude-source/Data/Aeson/__init__.coco by the Coconut compiler; edit that file rather than this one.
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
if no variant has fields, to the variant's name as a String). Newtypes
convert as what they wrap, and the types of Data.Time as aeson writes them
("2024-01-05T12:30:00Z"). When decoding, a missing field gets its default,
if it has one. Decoding to T.Any gives plain Python values (dicts, lists,
and so on).

To change how a data type or union converts, give deriveJSON some Options:

    @A.deriveJSON(A.defaultOptions._replace(fieldLabelModifier=A.camelTo2$("_")))
    data Person(firstName: str, homeTown: str)

    A.deriveJSON(A.defaultOptions._replace(sumEncoding=A.ObjectWithSingleField()))(Shape)  # a union

or define __toJSON__ (returning a Value) and a static __parseJSON__ (taking
a Value, and any arguments of the type, and returning Either an error or the
result), in the type or in an @instance for it.

The aeson operators (.:) and (.:?) can't be custom operators (Coconut
operators can't contain ':'), and (.=) is Coconut's own, so they are the
functions field, fieldMaybe, and pair; (.!=) is an operator.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev14', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import json as _json  #46 (line in Coconut source)
import re as _re  #47 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    import typing as T  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    try:  #48 (line in Coconut source)
        T = _coconut.typing  #48 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #48 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #48 (line in Coconut source)
import collections.abc as _abc  #49 (line in Coconut source)

from fractions import Fraction as _Fraction  #51 (line in Coconut source)

from prelude.base.classes import asTypeOf  #53 (line in Coconut source)
from prelude.base.classes import pure  #53 (line in Coconut source)
from prelude.base.instances import defines  #54 (line in Coconut source)
from prelude.base.instances import method  #54 (line in Coconut source)
from prelude.base.instances import instance  #54 (line in Coconut source)
from prelude.base.io import IO  #55 (line in Coconut source)
from prelude.base.newtype import Wrapper  #56 (line in Coconut source)
from prelude.base.types import Maybe  #57 (line in Coconut source)
from prelude.base.types import Just  #57 (line in Coconut source)
from prelude.base.types import Nothing  #57 (line in Coconut source)
from prelude.base.types import nothing  #57 (line in Coconut source)
from prelude.base.types import Either  #57 (line in Coconut source)
from prelude.base.types import Left  #57 (line in Coconut source)
from prelude.base.types import Right  #57 (line in Coconut source)
from prelude.base.types import Unit  #57 (line in Coconut source)
from prelude.util import _union_of as _variant_base  #58 (line in Coconut source)
from prelude.util import _union_variants as _cases  #58 (line in Coconut source)
from prelude.util import type_parts  #58 (line in Coconut source)
from prelude.util import field_types  #58 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #59 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #60 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #61 (line in Coconut source)
from prelude.Data.Sequence import Seq  #62 (line in Coconut source)
from prelude.Data.These import These_  #63 (line in Coconut source)
from prelude.Data.These import This  #63 (line in Coconut source)
from prelude.Data.These import That  #63 (line in Coconut source)
from prelude.Data.These import These  #63 (line in Coconut source)
from prelude.Data.Time import Day  #64 (line in Coconut source)
from prelude.Data.Time import DayOfWeek  #64 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #64 (line in Coconut source)
from prelude.Data.Time import LocalTime  #64 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #64 (line in Coconut source)
from prelude.Data.Time import UTCTime  #64 (line in Coconut source)
from prelude.Data.Time import DiffTime  #64 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #64 (line in Coconut source)
from prelude.Data.Time import CalendarDiffDays  #64 (line in Coconut source)
from prelude.Data.Time import CalendarDiffTime  #64 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #64 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #64 (line in Coconut source)
from prelude.Data.Time import secondsToNominalDiffTime  #64 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #79 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #80 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #80 (line in Coconut source)
from prelude.Data.Tree import Node  #81 (line in Coconut source)
from prelude.Data.Version import Version  #82 (line in Coconut source)
from prelude.Data.Version import showVersion  #82 (line in Coconut source)
from prelude.Data.Version import parseVersion  #82 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #83 (line in Coconut source)


# Values:


class _coconut_union_Value(_coconut.union_base):  #89 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int
    --  or a float
    """  #94 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Object], _coconut.typing.Type[Array], _coconut.typing.Type[String], _coconut.typing.Type[Number], _coconut.typing.Type[Bool], _coconut.typing.Type[Null]], ...]]'  #89 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #89 (line in Coconut source)
    else:  #89 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'String', 'Number', 'Bool', 'Null')  #89 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #89 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.typing.NamedTuple("Object", [("items", 'T.Mapping[str, T.Any]')]), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('items',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        items: T.Mapping[str, T.Any]  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #95 (line in Coconut source)
class Array(_coconut_union_Value, _coconut.typing.NamedTuple("Array", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('elems',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        elems: T.Tuple[T.Any, ...]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elems',))  #96 (line in Coconut source)
class String(_coconut_union_Value, _coconut.typing.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('text',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        text: str  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #97 (line in Coconut source)
class Number(_coconut_union_Value, _coconut.typing.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float]')]), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('n',)  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        n: _coconut.typing.Union[int, float]  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #98 (line in Coconut source)
class Bool(_coconut_union_Value, _coconut.typing.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('b',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        b: bool  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b',))  #99 (line in Coconut source)
class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ()  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)



if TYPE_CHECKING:  #89 (line in Coconut source)
    Value = Object | Array | String | Number | Bool | Null  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, String, Number, Bool, Null)  #89 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #89 (line in Coconut source)
    Value = _coconut_union_Value  #89 (line in Coconut source)

def _value_type_name(v: T.Any) -> str:  #103 (line in Coconut source)
    return type(v).__name__ if (isinstance)(v, Value) else "a non-Value"  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #103 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #106 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #111 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(kwargs.items())  #113 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #106 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #116 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #119 (line in Coconut source)
    return (key, toJSON(value))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #116 (line in Coconut source)


def pairOmit(key: str, value: T.Any) -> T.List[(_coconut.typing.Tuple[str, Value])]:  #123 (line in Coconut source)
    """
    (.?=) :: ToJSON v => Key -> v -> [Pair]
    -- no pairs at all if value is Nothing (or None), otherwise one:
    --  object([pair("a", 1), *pairOmit("b", b)])
    """  #128 (line in Coconut source)
    return [] if omitField(value) else [pair(key, value),]  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairOmit)  #123 (line in Coconut source)


def explicitToField(encoder: _coconut.typing.Callable[[T.Any], Value], key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #132 (line in Coconut source)
    """
    explicitToField :: (v -> Value) -> Key -> v -> Pair
    """  #135 (line in Coconut source)
    return (key, encoder(value))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitToField)  #132 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)
emptyArray: Value = Array(())  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


def isEmptyArray(v: Value) -> bool:  #143 (line in Coconut source)
    """
    isEmptyArray :: Value -> Bool
    """  #146 (line in Coconut source)
    return v == emptyArray  #147 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyArray)  #143 (line in Coconut source)


class _coconut_union_SumEncoding(_coconut.union_base):  #153 (line in Coconut source)
    """
    data SumEncoding
        = TaggedObject {tagFieldName :: String, contentsFieldName :: String}
        | UntaggedValue | ObjectWithSingleField | TwoElemArray
    -- how to write which variant of a union a value is: in a field beside
    --  the variant's own, not at all, as {name: fields}, or as [name, fields]
    --  (the fields of a data type always have names, so contentsFieldName
    --  goes unused)
    """  #162 (line in Coconut source)
    __slots__ = ()  #153 (line in Coconut source)
    if TYPE_CHECKING:  #153 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TaggedObject], _coconut.typing.Type[UntaggedValue], _coconut.typing.Type[ObjectWithSingleField], _coconut.typing.Type[TwoElemArray]], ...]]'  #153 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SumEncoding]]'  #153 (line in Coconut source)
    else:  #153 (line in Coconut source)
        _coconut_union_variants = ('TaggedObject', 'UntaggedValue', 'ObjectWithSingleField', 'TwoElemArray')  #153 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SumEncoding'))(_coconut_union_SumEncoding)  #153 (line in Coconut source)
class TaggedObject(_coconut_union_SumEncoding, _coconut.typing.NamedTuple("TaggedObject", [("tagFieldName", 'str'), ("contentsFieldName", 'str')]), _coconut.union_variant):  #163 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('tagFieldName', 'contentsFieldName')  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        tagFieldName: str  #163 (line in Coconut source)
        contentsFieldName: str  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tagFieldName, contentsFieldName,) = _coconut.data_field_getters(2)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    def __new__(cls, tagFieldName: str="tag", contentsFieldName: str="contents"):  #163 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tagFieldName, contentsFieldName))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #163 (line in Coconut source)
        _field_defaults = {"tagFieldName": __new__.__defaults__[0], "contentsFieldName": __new__.__defaults__[1]}  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tagFieldName', 'contentsFieldName'))  #163 (line in Coconut source)
class UntaggedValue(_coconut_union_SumEncoding, _coconut.collections.namedtuple("UntaggedValue", ()), _coconut.union_variant):  #164 (line in Coconut source)
    __slots__ = ()  #164 (line in Coconut source)
    _coconut_is_data = True  #164 (line in Coconut source)
    __match_args__ = ()  #164 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #164 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #164 (line in Coconut source)
    def __eq__(self, other):  #164 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #164 (line in Coconut source)
    def __hash__(self):  #164 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #164 (line in Coconut source)
    if not TYPE_CHECKING:  #164 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #164 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #164 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #164 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #164 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #164 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #164 (line in Coconut source)

class ObjectWithSingleField(_coconut_union_SumEncoding, _coconut.collections.namedtuple("ObjectWithSingleField", ()), _coconut.union_variant):  #165 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ()  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)

class TwoElemArray(_coconut_union_SumEncoding, _coconut.collections.namedtuple("TwoElemArray", ()), _coconut.union_variant):  #166 (line in Coconut source)
    __slots__ = ()  #166 (line in Coconut source)
    _coconut_is_data = True  #166 (line in Coconut source)
    __match_args__ = ()  #166 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #166 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #166 (line in Coconut source)
    def __eq__(self, other):  #166 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #166 (line in Coconut source)
    def __hash__(self):  #166 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #166 (line in Coconut source)
    if not TYPE_CHECKING:  #166 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #166 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #166 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #166 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #166 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #166 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #166 (line in Coconut source)



#: defaultTaggedObject :: SumEncoding
if TYPE_CHECKING:  #153 (line in Coconut source)
    SumEncoding = TaggedObject | UntaggedValue | ObjectWithSingleField | TwoElemArray  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    _coconut_union_SumEncoding.__union_variants__ = (TaggedObject, UntaggedValue, ObjectWithSingleField, TwoElemArray)  #153 (line in Coconut source)
    _coconut_union_SumEncoding.__union__ = _coconut_union_SumEncoding  #153 (line in Coconut source)
    SumEncoding = _coconut_union_SumEncoding  #153 (line in Coconut source)

defaultTaggedObject: SumEncoding = TaggedObject("tag", "contents")  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


class Options(_coconut.typing.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]'), ("constructorTagModifier", '_coconut.typing.Callable[[str], str]'), ("allNullaryToStringTag", 'bool'), ("omitNothingFields", 'bool'), ("allowOmittedFields", 'bool'), ("sumEncoding", 'SumEncoding'), ("unwrapUnaryRecords", 'bool'), ("tagSingleConstructors", 'bool'), ("rejectUnknownFields", 'bool')])):  #173 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String, ...}
    -- how a data type converts to and from JSON, with aeson's fields:
    --  change defaultOptions with _replace
    """  #188 (line in Coconut source)


#: defaultOptions :: Options
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #173 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]  #173 (line in Coconut source)
        allNullaryToStringTag: bool  #173 (line in Coconut source)
        omitNothingFields: bool  #173 (line in Coconut source)
        allowOmittedFields: bool  #173 (line in Coconut source)
        sumEncoding: SumEncoding  #173 (line in Coconut source)
        unwrapUnaryRecords: bool  #173 (line in Coconut source)
        tagSingleConstructors: bool  #173 (line in Coconut source)
        rejectUnknownFields: bool  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields,) = _coconut.data_field_getters(9)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    def __new__(cls, fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident, constructorTagModifier: _coconut.typing.Callable[[str], str]=ident, allNullaryToStringTag: bool=True, omitNothingFields: bool=False, allowOmittedFields: bool=True, sumEncoding: SumEncoding=defaultTaggedObject, unwrapUnaryRecords: bool=False, tagSingleConstructors: bool=False, rejectUnknownFields: bool=False):  #173 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #173 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0], "constructorTagModifier": __new__.__defaults__[1], "allNullaryToStringTag": __new__.__defaults__[2], "omitNothingFields": __new__.__defaults__[3], "allowOmittedFields": __new__.__defaults__[4], "sumEncoding": __new__.__defaults__[5], "unwrapUnaryRecords": __new__.__defaults__[6], "tagSingleConstructors": __new__.__defaults__[7], "rejectUnknownFields": __new__.__defaults__[8]}  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields'))  #173 (line in Coconut source)

defaultOptions = Options()  #192 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def camelTo2(sep: str, name: str) -> str:  #195 (line in Coconut source)
    """
    camelTo2 :: Char -> String -> String
    -- camelTo2("_", "CamelAPICase") == "camel_api_case"
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(((_re.sub)(r"([a-z0-9])([A-Z])", r"\1{_coconut_format_0}\2".format(_coconut_format_0=(sep)), (_re.sub)(r"([^\W_])([A-Z][a-z])", r"\1{_coconut_format_0}\2".format(_coconut_format_0=(sep)), name))).lower)()  #200 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(camelTo2)  #195 (line in Coconut source)


def _all_nullary(base: T.Any) -> bool:  #211 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #211 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def toJSON(x: T.Any) -> Value:  #215 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #215 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #218 (line in Coconut source)
    def toJSON(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #215 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #215 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #215 (line in Coconut source)
        while True:  #215 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #215 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #215 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #215 (line in Coconut source)
            if not _coconut_match_check_0:  #220 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
                if TYPE_CHECKING:  #220 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #220 (line in Coconut source)
                    x = _coconut_sentinel  #220 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #220 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Value):  #220 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_0 = True  #220 (line in Coconut source)
                if _coconut_match_check_0:  #220 (line in Coconut source)
                    x = _coconut_match_set_name_x  #220 (line in Coconut source)

                    return x  #220 (line in Coconut source)

            if not _coconut_match_check_0:  #221 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
                if TYPE_CHECKING:  #221 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #221 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #221 (line in Coconut source)
                    x = _coconut_sentinel  #221 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #221 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #221 (line in Coconut source)
                    if not _coconut_match_kwargs:  #221 (line in Coconut source)
                        _coconut_match_check_0 = True  #221 (line in Coconut source)
                if _coconut_match_check_0:  #221 (line in Coconut source)
                    x = _coconut_match_set_name_x  #221 (line in Coconut source)
                    if (defines)(x, "__toJSON__"):  #221 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toJSON__"))()  #221 (line in Coconut source)
                    else:  #221 (line in Coconut source)
                        _coconut_match_check_0 = False  #221 (line in Coconut source)

            if not _coconut_match_check_0:  #222 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #222 (line in Coconut source)
                if TYPE_CHECKING:  #222 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #222 (line in Coconut source)
                if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_0 = True  #222 (line in Coconut source)
                if _coconut_match_check_0:  #222 (line in Coconut source)

                    return Null()  #222 (line in Coconut source)

            if not _coconut_match_check_0:  #223 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
                if TYPE_CHECKING:  #223 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #223 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #223 (line in Coconut source)
                    x = _coconut_sentinel  #223 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #223 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, bool):  #223 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_0 = True  #223 (line in Coconut source)
                if _coconut_match_check_0:  #223 (line in Coconut source)
                    x = _coconut_match_set_name_x  #223 (line in Coconut source)

                    return Bool(x)  #223 (line in Coconut source)

            if not _coconut_match_check_0:  #224 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
                if TYPE_CHECKING:  #224 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #224 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #224 (line in Coconut source)
                    x = _coconut_sentinel  #224 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #224 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, (int, float)):  #224 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_0 = True  #224 (line in Coconut source)
                if _coconut_match_check_0:  #224 (line in Coconut source)
                    x = _coconut_match_set_name_x  #224 (line in Coconut source)

                    return Number(x)  #224 (line in Coconut source)

            if not _coconut_match_check_0:  #225 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
                if TYPE_CHECKING:  #225 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #225 (line in Coconut source)
                    x = _coconut_sentinel  #225 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #225 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, str):  #225 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_0 = True  #225 (line in Coconut source)
                if _coconut_match_check_0:  #225 (line in Coconut source)
                    x = _coconut_match_set_name_x  #225 (line in Coconut source)

                    return String(x)  #225 (line in Coconut source)

            if not _coconut_match_check_0:  #226 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #226 (line in Coconut source)
                if TYPE_CHECKING:  #226 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #226 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #226 (line in Coconut source)
                    y = _coconut_sentinel  #226 (line in Coconut source)
                if _coconut_match_args_len == 1:  #226 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #226 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Just):  #226 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  #226 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #226 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_6[0]  #226 (line in Coconut source)
                            if not _coconut_match_kwargs:  #226 (line in Coconut source)
                                _coconut_match_check_0 = True  #226 (line in Coconut source)
                if _coconut_match_check_0:  #226 (line in Coconut source)
                    y = _coconut_match_set_name_y  #226 (line in Coconut source)

                    try:  #226 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #226 (line in Coconut source)
                    except _coconut.NameError:  #226 (line in Coconut source)
                        _coconut_tre_check_0 = False  #226 (line in Coconut source)
                    if _coconut_tre_check_0:  #226 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #226 (line in Coconut source)
                        continue  #226 (line in Coconut source)
                    else:  #226 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(y)  #226 (line in Coconut source)


            if not _coconut_match_check_0:  #227 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
                if TYPE_CHECKING:  #227 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #227 (line in Coconut source)
                if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #227 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Nothing):  #227 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  #227 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #227 (line in Coconut source)
                            if not _coconut_match_kwargs:  #227 (line in Coconut source)
                                _coconut_match_check_0 = True  #227 (line in Coconut source)
                if _coconut_match_check_0:  #227 (line in Coconut source)

                    return Null()  #227 (line in Coconut source)

            if not _coconut_match_check_0:  #228 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
                if TYPE_CHECKING:  #228 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #228 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #228 (line in Coconut source)
                    l = _coconut_sentinel  #228 (line in Coconut source)
                if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #228 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Left):  #228 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Left, 'Left', 1)  #228 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #228 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_10[0]  #228 (line in Coconut source)
                            if not _coconut_match_kwargs:  #228 (line in Coconut source)
                                _coconut_match_check_0 = True  #228 (line in Coconut source)
                if _coconut_match_check_0:  #228 (line in Coconut source)
                    l = _coconut_match_set_name_l  #228 (line in Coconut source)

                    return Object(_coconut_frozendict({"Left": toJSON(l)}))  #228 (line in Coconut source)

            if not _coconut_match_check_0:  #229 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #229 (line in Coconut source)
                if TYPE_CHECKING:  #229 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #229 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #229 (line in Coconut source)
                    r = _coconut_sentinel  #229 (line in Coconut source)
                if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #229 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Right):  #229 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  #229 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #229 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_12[0]  #229 (line in Coconut source)
                            if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                _coconut_match_check_0 = True  #229 (line in Coconut source)
                if _coconut_match_check_0:  #229 (line in Coconut source)
                    r = _coconut_match_set_name_r  #229 (line in Coconut source)

                    return Object(_coconut_frozendict({"Right": toJSON(r)}))  #229 (line in Coconut source)

            if not _coconut_match_check_0:  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
                if TYPE_CHECKING:  #230 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #230 (line in Coconut source)
                    x = _coconut_sentinel  #230 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #230 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, Wrapper):  #230 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_0 = True  #230 (line in Coconut source)
                if _coconut_match_check_0:  #230 (line in Coconut source)
                    x = _coconut_match_set_name_x  #230 (line in Coconut source)

                    try:  #230 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #230 (line in Coconut source)
                    except _coconut.NameError:  #230 (line in Coconut source)
                        _coconut_tre_check_0 = False  #230 (line in Coconut source)
                    if _coconut_tre_check_0:  #230 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #230 (line in Coconut source)
                        continue  #230 (line in Coconut source)
                    else:  #230 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(x.unwrap())  #230 (line in Coconut source)


            if not _coconut_match_check_0:  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
                if TYPE_CHECKING:  #231 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #231 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #231 (line in Coconut source)
                    x = _coconut_sentinel  #231 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #231 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_0 = True  #231 (line in Coconut source)
                if _coconut_match_check_0:  #231 (line in Coconut source)
                    x = _coconut_match_set_name_x  #231 (line in Coconut source)
                    if (hasattr)(x, "_fields"):  #231 (line in Coconut source)

                        return _coconut_tail_call_of(genericToJSON)(defaultOptions, x)  #231 (line in Coconut source)
                    else:  #231 (line in Coconut source)
                        _coconut_match_check_0 = False  #231 (line in Coconut source)

            if not _coconut_match_check_0:  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
                if TYPE_CHECKING:  #232 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #232 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #232 (line in Coconut source)
                    x = _coconut_sentinel  #232 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #232 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, _abc.Mapping):  #232 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_0 = True  #232 (line in Coconut source)
                if _coconut_match_check_0:  #232 (line in Coconut source)
                    x = _coconut_match_set_name_x  #232 (line in Coconut source)

                    return _coconut_tail_call_of(_mapping_to_json)(x)  #232 (line in Coconut source)

            if not _coconut_match_check_0:  #233 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
                if TYPE_CHECKING:  #233 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #233 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #233 (line in Coconut source)
                    x = _coconut_sentinel  #233 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #233 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, (frozenset, set)):  #233 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_0 = True  #233 (line in Coconut source)
                if _coconut_match_check_0:  #233 (line in Coconut source)
                    x = _coconut_match_set_name_x  #233 (line in Coconut source)

                    return Array(tuple(map(toJSON, _sorted_if_possible(x))))  #233 (line in Coconut source)

            if not _coconut_match_check_0:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
                if TYPE_CHECKING:  #234 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #234 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #234 (line in Coconut source)
                    x = _coconut_sentinel  #234 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #234 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, _abc.Iterable):  #234 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_0 = True  #234 (line in Coconut source)
                if _coconut_match_check_0:  #234 (line in Coconut source)
                    x = _coconut_match_set_name_x  #234 (line in Coconut source)
                    if not (isinstance)(x, (bytes, bytearray)):  #234 (line in Coconut source)

                        return Array(tuple(map(toJSON, x)))  #234 (line in Coconut source)
                    else:  #234 (line in Coconut source)
                        _coconut_match_check_0 = False  #234 (line in Coconut source)

            if not _coconut_match_check_0:  #235 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #235 (line in Coconut source)
                if TYPE_CHECKING:  #235 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #235 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #235 (line in Coconut source)
                    x = _coconut_sentinel  #235 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #235 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #235 (line in Coconut source)
                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                        _coconut_match_check_0 = True  #235 (line in Coconut source)
                if _coconut_match_check_0:  #235 (line in Coconut source)
                    x = _coconut_match_set_name_x  #235 (line in Coconut source)

                    raise TypeError("no ToJSON instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #236 (line in Coconut source)



            if _coconut_match_check_0 is False:  #215 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON:', _coconut_match_args)  #215 (line in Coconut source)
            return None  #215 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #215 (line in Coconut source)



def omitField(x: T.Any) -> bool:  #239 (line in Coconut source)
    """
    omitField :: ToJSON a => a -> Bool
    -- whether omitNothingFields and pairOmit leave x out
    """  #243 (line in Coconut source)
    return x is None or (isinstance)(x, Nothing)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omitField)  #239 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #247 (line in Coconut source)
    return sorted(xs) if all(((isinstance)(x, (int, float, str)) for x in xs)) else list(xs)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #247 (line in Coconut source)


def genericToJSON(opts: Options, x: T.Any) -> Value:  #251 (line in Coconut source)
    """
    genericToJSON :: (Generic a, GToJSON (Rep a)) => Options -> a -> Value
    -- the Value for a data type (or a variant of a union), as opts say
    """  #255 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #257 (line in Coconut source)
    _coconut_where_name_0 = opts.constructorTagModifier(type(x).__name__)  #258 (line in Coconut source)


    return _encode_variant(opts, _coconut_where_name_0, x) if _coconut_where_base_0 is not None or opts.tagSingleConstructors else _encode_fields(opts, x)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToJSON)  #251 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _encode_fields(opts: Options, x: T.Any) -> Value:  #256 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(x._fields) == 1 and _variant_base(type(x)) is None:  #261 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(getattr(x, x._fields[0]))  #261 (line in Coconut source)
    return Object(_coconut_frozendict({opts.fieldLabelModifier(name): toJSON(getattr(x, name)) for name in x._fields if not (opts.omitNothingFields and omitField(getattr(x, name)))}))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_fields)  #261 (line in Coconut source)


def _encode_variant(opts: Options, name: str, x: T.Any) -> Value:  #273 (line in Coconut source)
    if opts.allNullaryToStringTag and _all_nullary((type(x) if (__coconut_none_coalesce_0__ := _variant_base(type(x))) is None else __coconut_none_coalesce_0__)) and not x._fields:  #274 (line in Coconut source)
        return String(name)  #275 (line in Coconut source)
    fields = _encode_fields(opts, x)  #276 (line in Coconut source)
    _coconut_case_match_to_0 = opts.sumEncoding  #277 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #278 (line in Coconut source)
    if TYPE_CHECKING:  #278 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #278 (line in Coconut source)
        _coconut_match_set_name_tag = _coconut_sentinel  #278 (line in Coconut source)
        tag = _coconut_sentinel  #278 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, TaggedObject):  #278 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is TaggedObject and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, TaggedObject, 'TaggedObject', 2)  #278 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #278 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_match_temp_19[0]  #278 (line in Coconut source)
            _coconut_case_match_check_0 = True  #278 (line in Coconut source)
    if _coconut_case_match_check_0:  #278 (line in Coconut source)
        tag = _coconut_match_set_name_tag  #278 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #278 (line in Coconut source)
        return Object(_coconut_frozendict({tag: String(name)}) | T.cast(T.Any, fields).items)  #278 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #279 (line in Coconut source)
        if TYPE_CHECKING:  #279 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #279 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, UntaggedValue):  #279 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is UntaggedValue and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, UntaggedValue, 'UntaggedValue', 0)  #279 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #279 (line in Coconut source)
                _coconut_case_match_check_0 = True  #279 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #279 (line in Coconut source)
            return fields if x._fields else String(name)  #279 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #280 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ObjectWithSingleField):  #280 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ObjectWithSingleField and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #280 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #280 (line in Coconut source)
                _coconut_case_match_check_0 = True  #280 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #280 (line in Coconut source)
            return Object(_coconut_frozendict({name: fields if x._fields else emptyArray}))  #280 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #281 (line in Coconut source)
        if TYPE_CHECKING:  #281 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #281 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, TwoElemArray):  #281 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is TwoElemArray and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, TwoElemArray, 'TwoElemArray', 0)  #281 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #281 (line in Coconut source)
                _coconut_case_match_check_0 = True  #281 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #281 (line in Coconut source)
            return Array((String(name), fields if x._fields else emptyArray))  #281 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #277 (line in Coconut source)
        if TYPE_CHECKING:  #277 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #277 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, TaggedObject) or _coconut.isinstance(_coconut_case_match_to_0, UntaggedValue) or _coconut.isinstance(_coconut_case_match_to_0, ObjectWithSingleField) or _coconut.isinstance(_coconut_case_match_to_0, TwoElemArray):  #277 (line in Coconut source)
                _coconut.match_already_handled()  #277 (line in Coconut source)
            else:  #277 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #277 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #277 (line in Coconut source)

    raise _coconut_MatchError('return match opts.sumEncoding:', _coconut_case_match_to_0)  #277 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_variant)  #273 (line in Coconut source)


if TYPE_CHECKING:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    def toJSONKey(x: T.Any) -> Maybe[str]:  #284 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #284 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #284 (line in Coconut source)
else:  #284 (line in Coconut source)
    @_coconut_tco  #284 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Maybe[str]'})  #291 (line in Coconut source)
    def toJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #284 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #284 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #284 (line in Coconut source)
        while True:  #284 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #284 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #284 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #284 (line in Coconut source)
            if not _coconut_match_check_1:  #293 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #293 (line in Coconut source)
                if TYPE_CHECKING:  #293 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #293 (line in Coconut source)
                    x = _coconut_sentinel  #293 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #293 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #293 (line in Coconut source)
                    if not _coconut_match_kwargs:  #293 (line in Coconut source)
                        _coconut_match_check_1 = True  #293 (line in Coconut source)
                if _coconut_match_check_1:  #293 (line in Coconut source)
                    x = _coconut_match_set_name_x  #293 (line in Coconut source)
                    if (defines)(x, "__toJSONKey__"):  #293 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(method(x, "__toJSONKey__")())  #293 (line in Coconut source)
                    else:  #293 (line in Coconut source)
                        _coconut_match_check_1 = False  #293 (line in Coconut source)

            if not _coconut_match_check_1:  #294 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
                if TYPE_CHECKING:  #294 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #294 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #294 (line in Coconut source)
                    x = _coconut_sentinel  #294 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #294 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_24, str):  #294 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_1 = True  #294 (line in Coconut source)
                if _coconut_match_check_1:  #294 (line in Coconut source)
                    x = _coconut_match_set_name_x  #294 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #294 (line in Coconut source)

            if not _coconut_match_check_1:  #295 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #295 (line in Coconut source)
                if TYPE_CHECKING:  #295 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #295 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #295 (line in Coconut source)
                    x = _coconut_sentinel  #295 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #295 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, bool):  #295 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #295 (line in Coconut source)
                        if not _coconut_match_kwargs:  #295 (line in Coconut source)
                            _coconut_match_check_1 = True  #295 (line in Coconut source)
                if _coconut_match_check_1:  #295 (line in Coconut source)
                    x = _coconut_match_set_name_x  #295 (line in Coconut source)

                    return _coconut_tail_call_of(Just)("true" if x else "false")  #295 (line in Coconut source)

            if not _coconut_match_check_1:  #296 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #296 (line in Coconut source)
                if TYPE_CHECKING:  #296 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #296 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #296 (line in Coconut source)
                    x = _coconut_sentinel  #296 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #296 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_26, (int, float)):  #296 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26  #296 (line in Coconut source)
                        if not _coconut_match_kwargs:  #296 (line in Coconut source)
                            _coconut_match_check_1 = True  #296 (line in Coconut source)
                if _coconut_match_check_1:  #296 (line in Coconut source)
                    x = _coconut_match_set_name_x  #296 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(repr(x))  #296 (line in Coconut source)

            if not _coconut_match_check_1:  #297 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #297 (line in Coconut source)
                if TYPE_CHECKING:  #297 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #297 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #297 (line in Coconut source)
                    x = _coconut_sentinel  #297 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #297 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_27, Wrapper):  #297 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_1 = True  #297 (line in Coconut source)
                if _coconut_match_check_1:  #297 (line in Coconut source)
                    x = _coconut_match_set_name_x  #297 (line in Coconut source)

                    try:  #297 (line in Coconut source)
                        _coconut_tre_check_0 = toJSONKey is _coconut_recursive_func_1  #297 (line in Coconut source)
                    except _coconut.NameError:  #297 (line in Coconut source)
                        _coconut_tre_check_0 = False  #297 (line in Coconut source)
                    if _coconut_tre_check_0:  #297 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x.unwrap())  #297 (line in Coconut source)
                        continue  #297 (line in Coconut source)
                    else:  #297 (line in Coconut source)
                        return _coconut_tail_call_of(toJSONKey)(x.unwrap())  #297 (line in Coconut source)


            if not _coconut_match_check_1:  #298 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
                if TYPE_CHECKING:  #298 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #298 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #298 (line in Coconut source)
                    x = _coconut_sentinel  #298 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #298 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #298 (line in Coconut source)
                    if not _coconut_match_kwargs:  #298 (line in Coconut source)
                        _coconut_match_check_1 = True  #298 (line in Coconut source)
                if _coconut_match_check_1:  #298 (line in Coconut source)
                    x = _coconut_match_set_name_x  #298 (line in Coconut source)
                    if _variant_base(type(x)) is not None and _all_nullary(_variant_base(type(x))):  #298 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(type(x).__name__)  #298 (line in Coconut source)
                    else:  #298 (line in Coconut source)
                        _coconut_match_check_1 = False  #298 (line in Coconut source)

            if not _coconut_match_check_1:  #299 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #299 (line in Coconut source)
                if TYPE_CHECKING:  #299 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #299 (line in Coconut source)
                if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                    if not _coconut_match_kwargs:  #299 (line in Coconut source)
                        _coconut_match_check_1 = True  #299 (line in Coconut source)
                if _coconut_match_check_1:  #299 (line in Coconut source)

                    return nothing  #299 (line in Coconut source)



            if _coconut_match_check_1 is False:  #284 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSONKey:', _coconut_match_args)  #284 (line in Coconut source)
            return None  #284 (line in Coconut source)

    _coconut_recursive_func_1 = toJSONKey  #284 (line in Coconut source)



def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #302 (line in Coconut source)
    _coconut_where_keys_0 = ((tuple)((map)(toJSONKey, m.keys())))  #307 (line in Coconut source)


    return (Object(_coconut_frozendict({T.cast(T.Any, k).x: toJSON(v) for k, v in zip(_coconut_where_keys_0, m.values())})) if all(((isinstance)(k, Just) for k in _coconut_where_keys_0)) else Array(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items()))))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #302 (line in Coconut source)


def _plain(v: Value) -> T.Any:  #314 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #315 (line in Coconut source)
    _coconut_case_match_to_1 = v  #316 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #317 (line in Coconut source)
    if TYPE_CHECKING:  #317 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #317 (line in Coconut source)
        _coconut_match_set_name_items = _coconut_sentinel  #317 (line in Coconut source)
        items = _coconut_sentinel  #317 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Object):  #317 (line in Coconut source)
        _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Object and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Object, 'Object', 1)  #317 (line in Coconut source)
        if _coconut_match_temp_29 is not None:  #317 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_29[0]  #317 (line in Coconut source)
            _coconut_case_match_check_1 = True  #317 (line in Coconut source)
    if _coconut_case_match_check_1:  #317 (line in Coconut source)
        items = _coconut_match_set_name_items  #317 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #317 (line in Coconut source)
        return {k: _plain(item) for k, item in items.items()}  #318 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #319 (line in Coconut source)
        if TYPE_CHECKING:  #319 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #319 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #319 (line in Coconut source)
            elems = _coconut_sentinel  #319 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Array):  #319 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Array and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Array, 'Array', 1)  #319 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #319 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_30[0]  #319 (line in Coconut source)
                _coconut_case_match_check_1 = True  #319 (line in Coconut source)
        if _coconut_case_match_check_1:  #319 (line in Coconut source)
            elems = _coconut_match_set_name_elems  #319 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #319 (line in Coconut source)
            return [_plain(e) for e in elems]  #320 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #321 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #321 (line in Coconut source)
            text = _coconut_sentinel  #321 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, String):  #321 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is String and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, String, 'String', 1)  #321 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #321 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_31[0]  #321 (line in Coconut source)
                _coconut_case_match_check_1 = True  #321 (line in Coconut source)
        if _coconut_case_match_check_1:  #321 (line in Coconut source)
            text = _coconut_match_set_name_text  #321 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #321 (line in Coconut source)
            return text  #322 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #323 (line in Coconut source)
        if TYPE_CHECKING:  #323 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #323 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #323 (line in Coconut source)
            n = _coconut_sentinel  #323 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Number):  #323 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Number and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Number, 'Number', 1)  #323 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #323 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_32[0]  #323 (line in Coconut source)
                _coconut_case_match_check_1 = True  #323 (line in Coconut source)
        if _coconut_case_match_check_1:  #323 (line in Coconut source)
            n = _coconut_match_set_name_n  #323 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #323 (line in Coconut source)
            return n  #324 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #325 (line in Coconut source)
        if TYPE_CHECKING:  #325 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #325 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #325 (line in Coconut source)
            b = _coconut_sentinel  #325 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Bool):  #325 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Bool and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Bool, 'Bool', 1)  #325 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #325 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_33[0]  #325 (line in Coconut source)
                _coconut_case_match_check_1 = True  #325 (line in Coconut source)
        if _coconut_case_match_check_1:  #325 (line in Coconut source)
            b = _coconut_match_set_name_b  #325 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #325 (line in Coconut source)
            return b  #326 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #327 (line in Coconut source)
        return None  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #314 (line in Coconut source)


def _from_plain(x: T.Any) -> Value:  #331 (line in Coconut source)
    """The Value for json.loads's result."""  #332 (line in Coconut source)
    _coconut_case_match_to_2 = x  #333 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #334 (line in Coconut source)
    if TYPE_CHECKING:  #334 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #334 (line in Coconut source)
    if _coconut_case_match_to_2 is None:  #334 (line in Coconut source)
        _coconut_case_match_check_2 = True  #334 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #334 (line in Coconut source)
        return Null()  #335 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #336 (line in Coconut source)
        if TYPE_CHECKING:  #336 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #336 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_2, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_2, bool, 'bool', 0) is not None)):  #336 (line in Coconut source)
            _coconut_case_match_check_2 = True  #336 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #336 (line in Coconut source)
            return Bool(x)  #337 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #338 (line in Coconut source)
        if TYPE_CHECKING:  #338 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #338 (line in Coconut source)
        _coconut_case_match_check_2 = True  #338 (line in Coconut source)
        if _coconut_case_match_check_2:  #338 (line in Coconut source)
            _coconut_case_match_check_2 = False  #338 (line in Coconut source)
            if not _coconut_case_match_check_2:  #338 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_2, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_2, int, 'int', 0) is not None)):  #338 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #338 (line in Coconut source)

            if not _coconut_case_match_check_2:  #338 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_2, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_2, float, 'float', 0) is not None)):  #338 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #338 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #338 (line in Coconut source)
            return Number(x)  #339 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #340 (line in Coconut source)
        if TYPE_CHECKING:  #340 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #340 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_2, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_2, str, 'str', 0) is not None)):  #340 (line in Coconut source)
            _coconut_case_match_check_2 = True  #340 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #340 (line in Coconut source)
            return String(x)  #341 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #342 (line in Coconut source)
        if TYPE_CHECKING:  #342 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #342 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_2, list)) and ((list is _coconut.list or _coconut_match_fields(_coconut_case_match_to_2, list, 'list', 0) is not None)):  #342 (line in Coconut source)
            _coconut_case_match_check_2 = True  #342 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #342 (line in Coconut source)
            return Array(tuple(map(_from_plain, x)))  #343 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #344 (line in Coconut source)
        return Object(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #331 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #348 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(_json.dumps(_plain(toJSON(x)), separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode)("utf-8")  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #348 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #357 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(_json.dumps(_plain(toJSON(x)), indent=indent, ensure_ascii=False, allow_nan=False).encode)("utf-8")  #362 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #357 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #368 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #371 (line in Coconut source)
    __slots__ = ()  #368 (line in Coconut source)
    if TYPE_CHECKING:  #368 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Error], _coconut.typing.Type[Success]], ...]]'  #368 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #368 (line in Coconut source)
    else:  #368 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #368 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #368 (line in Coconut source)
class Error(_coconut_union_Result, _coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.union_variant):  #372 (line in Coconut source)
    __slots__ = ()  #372 (line in Coconut source)
    _coconut_is_data = True  #372 (line in Coconut source)
    __match_args__ = ('msg',)  #372 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #372 (line in Coconut source)
    def __eq__(self, other):  #372 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #372 (line in Coconut source)
    def __hash__(self):  #372 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        msg: str  #372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #372 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #372 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #372 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #372 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("x", 'T.Any')]), _coconut.union_variant):  #373 (line in Coconut source)
    __slots__ = ()  #373 (line in Coconut source)
    _coconut_is_data = True  #373 (line in Coconut source)
    __match_args__ = ('x',)  #373 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #373 (line in Coconut source)
    def __eq__(self, other):  #373 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #373 (line in Coconut source)
    def __hash__(self):  #373 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #373 (line in Coconut source)
    if not TYPE_CHECKING:  #373 (line in Coconut source)
        x: T.Any  #373 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #373 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #373 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #373 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #373 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #373 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #373 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #373 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #373 (line in Coconut source)


if TYPE_CHECKING:  #368 (line in Coconut source)
    Result = Error | Success  #368 (line in Coconut source)
else:  #368 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #368 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #368 (line in Coconut source)
    Result = _coconut_union_Result  #368 (line in Coconut source)

def _type_name(tp: T.Any) -> str:  #376 (line in Coconut source)
    return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #376 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #380 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(tp_name), _coconut_format_1=(expected), _coconut_format_2=(_value_type_name(v))))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #380 (line in Coconut source)


def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #384 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #385 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #387 (line in Coconut source)


    return (Right([r.x for r in _coconut_where_items_1]) if (__coconut_none_coalesce_1__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None else __coconut_none_coalesce_1__)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #384 (line in Coconut source)


def _key_path(key: str) -> str:  #390 (line in Coconut source)
    return "." + key if key.isidentifier() else "[" + repr(key) + "]"  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_path)  #390 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #394 (line in Coconut source)
# prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #396 (line in Coconut source)
        return _coconut_tail_call_of(Left)(path + _path_sep(result.x))  #396 (line in Coconut source)
    return result  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #394 (line in Coconut source)


def _path_sep(msg: str) -> str:  #399 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #399 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #403 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #405 (line in Coconut source)


    return _coconut_where_origin_0 is Maybe or _coconut_where_origin_0 is Just or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #403 (line in Coconut source)


def _is_value_type(origin: T.Any) -> bool:  #408 (line in Coconut source)
    return origin is Value or (isinstance)(origin, type) and (issubclass)(origin, Value)  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_value_type)  #408 (line in Coconut source)


def _is_array_type(origin: T.Any) -> bool:  #412 (line in Coconut source)
    return origin is tuple or origin in _SEQUENCES or origin in _SETS  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array_type)  #412 (line in Coconut source)


def _parse(tp: T.Any, v: Value) -> Either:  #416 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #417 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_0 = type_parts(tp)  #419 (line in Coconut source)


    return _parse_as(_coconut_where_origin_1, _coconut_where_args_0, tp, v)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #416 (line in Coconut source)


if TYPE_CHECKING:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    def _parse_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, v: Value) -> Either:  #422 (line in Coconut source)
        """_parse, given tp's origin and args."""  #422 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #422 (line in Coconut source)
else:  #422 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, v', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "v": 'Value', "return": 'Either'})  #423 (line in Coconut source)
    def _parse_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #422 (line in Coconut source)
        """_parse, given tp's origin and args."""  #422 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #422 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #422 (line in Coconut source)

        if TYPE_CHECKING:  #422 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #422 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #422 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #422 (line in Coconut source)
        if not _coconut_match_check_2:  #425 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #425 (line in Coconut source)
            if TYPE_CHECKING:  #425 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #425 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #425 (line in Coconut source)
                origin = _coconut_sentinel  #425 (line in Coconut source)
                v = _coconut_sentinel  #425 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #425 (line in Coconut source)
                if (_is_value_type)(_coconut_match_args[0]):  #425 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #425 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #425 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_34  #425 (line in Coconut source)
                    if not _coconut_match_kwargs:  #425 (line in Coconut source)
                        _coconut_match_check_2 = True  #425 (line in Coconut source)
            if _coconut_match_check_2:  #425 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #425 (line in Coconut source)
                v = _coconut_match_set_name_v  #425 (line in Coconut source)

                if (isinstance)(v, origin):  #425 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(v)  #425 (line in Coconut source)
                return _coconut_tail_call_of(_mismatch)(_type_name(origin), origin.__name__, v)  #425 (line in Coconut source)

        if not _coconut_match_check_2:  #428 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #428 (line in Coconut source)
            if TYPE_CHECKING:  #428 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #428 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #428 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #428 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #428 (line in Coconut source)
                origin = _coconut_sentinel  #428 (line in Coconut source)
                args = _coconut_sentinel  #428 (line in Coconut source)
                v = _coconut_sentinel  #428 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #428 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #428 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #428 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #428 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_35  #428 (line in Coconut source)
                if not _coconut_match_kwargs:  #428 (line in Coconut source)
                    _coconut_match_check_2 = True  #428 (line in Coconut source)
            if _coconut_match_check_2:  #428 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #428 (line in Coconut source)
                args = _coconut_match_set_name_args  #428 (line in Coconut source)
                v = _coconut_match_set_name_v  #428 (line in Coconut source)
                if (defines)(origin, "__parseJSON__"):  #428 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseJSON__"))(v, *args)  #428 (line in Coconut source)
                else:  #428 (line in Coconut source)
                    _coconut_match_check_2 = False  #428 (line in Coconut source)

        if not _coconut_match_check_2:  #429 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #429 (line in Coconut source)
            if TYPE_CHECKING:  #429 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #429 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #429 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #429 (line in Coconut source)
                origin = _coconut_sentinel  #429 (line in Coconut source)
                v = _coconut_sentinel  #429 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #429 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #429 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #429 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_36  #429 (line in Coconut source)
                if not _coconut_match_kwargs:  #429 (line in Coconut source)
                    _coconut_match_check_2 = True  #429 (line in Coconut source)
            if _coconut_match_check_2:  #429 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #429 (line in Coconut source)
                v = _coconut_match_set_name_v  #429 (line in Coconut source)
                if origin is T.Any or origin is object:  #429 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_plain(v))  #429 (line in Coconut source)
                else:  #429 (line in Coconut source)
                    _coconut_match_check_2 = False  #429 (line in Coconut source)

        if not _coconut_match_check_2:  #430 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #430 (line in Coconut source)
            if TYPE_CHECKING:  #430 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #430 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #430 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #430 (line in Coconut source)
                origin = _coconut_sentinel  #430 (line in Coconut source)
                tp = _coconut_sentinel  #430 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #430 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #430 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #430 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[3]  #430 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Null):  #430 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Null and _coconut.len(_coconut_match_temp_37) == 0 else _coconut_match_data_fields(_coconut_match_temp_37, Null, 'Null', 0)  #430 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #430 (line in Coconut source)
                        if not _coconut_match_kwargs:  #430 (line in Coconut source)
                            _coconut_match_check_2 = True  #430 (line in Coconut source)
            if _coconut_match_check_2:  #430 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #430 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #430 (line in Coconut source)
                if origin is type(None) or tp is None:  #430 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #430 (line in Coconut source)
                else:  #430 (line in Coconut source)
                    _coconut_match_check_2 = False  #430 (line in Coconut source)

        if not _coconut_match_check_2:  #431 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #431 (line in Coconut source)
            if TYPE_CHECKING:  #431 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #431 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #431 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #431 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #431 (line in Coconut source)
                origin = _coconut_sentinel  #431 (line in Coconut source)
                tp = _coconut_sentinel  #431 (line in Coconut source)
                v = _coconut_sentinel  #431 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #431 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #431 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #431 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #431 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_39  #431 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_40  #431 (line in Coconut source)
                if not _coconut_match_kwargs:  #431 (line in Coconut source)
                    _coconut_match_check_2 = True  #431 (line in Coconut source)
            if _coconut_match_check_2:  #431 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #431 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #431 (line in Coconut source)
                v = _coconut_match_set_name_v  #431 (line in Coconut source)
                if origin is type(None) or tp is None:  #431 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("()", "Null", v)  #431 (line in Coconut source)
                else:  #431 (line in Coconut source)
                    _coconut_match_check_2 = False  #431 (line in Coconut source)

        if not _coconut_match_check_2:  #432 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #432 (line in Coconut source)
            if TYPE_CHECKING:  #432 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #432 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #432 (line in Coconut source)
                b = _coconut_sentinel  #432 (line in Coconut source)
            if _coconut_match_args_len == 4:  #432 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #432 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[3]  #432 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Bool):  #432 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Bool and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, Bool, 'Bool', 1)  #432 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #432 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_42[0]  #432 (line in Coconut source)
                            if not _coconut_match_kwargs:  #432 (line in Coconut source)
                                _coconut_match_check_2 = True  #432 (line in Coconut source)
            if _coconut_match_check_2:  #432 (line in Coconut source)
                b = _coconut_match_set_name_b  #432 (line in Coconut source)

                return _coconut_tail_call_of(Right)(b)  #432 (line in Coconut source)

        if not _coconut_match_check_2:  #433 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #433 (line in Coconut source)
            if TYPE_CHECKING:  #433 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #433 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #433 (line in Coconut source)
                v = _coconut_sentinel  #433 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #433 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #433 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #433 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_43  #433 (line in Coconut source)
                    if not _coconut_match_kwargs:  #433 (line in Coconut source)
                        _coconut_match_check_2 = True  #433 (line in Coconut source)
            if _coconut_match_check_2:  #433 (line in Coconut source)
                v = _coconut_match_set_name_v  #433 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Bool", "Bool", v)  #433 (line in Coconut source)

        if not _coconut_match_check_2:  #434 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #434 (line in Coconut source)
            if TYPE_CHECKING:  #434 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #434 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #434 (line in Coconut source)
                n = _coconut_sentinel  #434 (line in Coconut source)
            if _coconut_match_args_len == 4:  #434 (line in Coconut source)
                if _coconut_match_args[0] == int:  #434 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[3]  #434 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_44, Number):  #434 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is Number and _coconut.len(_coconut_match_temp_44) == 1 else _coconut_match_data_fields(_coconut_match_temp_44, Number, 'Number', 1)  #434 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #434 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_45[0]  #434 (line in Coconut source)
                            if not _coconut_match_kwargs:  #434 (line in Coconut source)
                                _coconut_match_check_2 = True  #434 (line in Coconut source)
            if _coconut_match_check_2:  #434 (line in Coconut source)
                n = _coconut_match_set_name_n  #434 (line in Coconut source)
                if (isinstance)(n, int) or n == int(n):  #434 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(int(n))  #434 (line in Coconut source)
                else:  #434 (line in Coconut source)
                    _coconut_match_check_2 = False  #434 (line in Coconut source)

        if not _coconut_match_check_2:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #435 (line in Coconut source)
            if TYPE_CHECKING:  #435 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #435 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #435 (line in Coconut source)
                m = _coconut_sentinel  #435 (line in Coconut source)
            if _coconut_match_args_len == 4:  #435 (line in Coconut source)
                if _coconut_match_args[0] == int:  #435 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[3]  #435 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, Number):  #435 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Number and _coconut.len(_coconut_match_temp_46) == 1 else _coconut_match_data_fields(_coconut_match_temp_46, Number, 'Number', 1)  #435 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #435 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_47[0]  #435 (line in Coconut source)
                            if not _coconut_match_kwargs:  #435 (line in Coconut source)
                                _coconut_match_check_2 = True  #435 (line in Coconut source)
            if _coconut_match_check_2:  #435 (line in Coconut source)
                m = _coconut_match_set_name_m  #435 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing Int failed, unexpected floating number {_coconut_format_0}".format(_coconut_format_0=(m)))  #435 (line in Coconut source)

        if not _coconut_match_check_2:  #436 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #436 (line in Coconut source)
            if TYPE_CHECKING:  #436 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #436 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #436 (line in Coconut source)
                v = _coconut_sentinel  #436 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #436 (line in Coconut source)
                if _coconut_match_args[0] == int:  #436 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #436 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_48  #436 (line in Coconut source)
                    if not _coconut_match_kwargs:  #436 (line in Coconut source)
                        _coconut_match_check_2 = True  #436 (line in Coconut source)
            if _coconut_match_check_2:  #436 (line in Coconut source)
                v = _coconut_match_set_name_v  #436 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Int", "Number", v)  #436 (line in Coconut source)

        if not _coconut_match_check_2:  #437 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #437 (line in Coconut source)
            if TYPE_CHECKING:  #437 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #437 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #437 (line in Coconut source)
                f = _coconut_sentinel  #437 (line in Coconut source)
            if _coconut_match_args_len == 4:  #437 (line in Coconut source)
                if _coconut_match_args[0] == float:  #437 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[3]  #437 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_49, Number):  #437 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Number and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Number, 'Number', 1)  #437 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #437 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_50[0]  #437 (line in Coconut source)
                            if not _coconut_match_kwargs:  #437 (line in Coconut source)
                                _coconut_match_check_2 = True  #437 (line in Coconut source)
            if _coconut_match_check_2:  #437 (line in Coconut source)
                f = _coconut_match_set_name_f  #437 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(f))  #437 (line in Coconut source)

        if not _coconut_match_check_2:  #438 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #438 (line in Coconut source)
            if TYPE_CHECKING:  #438 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #438 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #438 (line in Coconut source)
                v = _coconut_sentinel  #438 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #438 (line in Coconut source)
                if _coconut_match_args[0] == float:  #438 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #438 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_51  #438 (line in Coconut source)
                    if not _coconut_match_kwargs:  #438 (line in Coconut source)
                        _coconut_match_check_2 = True  #438 (line in Coconut source)
            if _coconut_match_check_2:  #438 (line in Coconut source)
                v = _coconut_match_set_name_v  #438 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #438 (line in Coconut source)

        if not _coconut_match_check_2:  #439 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #439 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #439 (line in Coconut source)
                text = _coconut_sentinel  #439 (line in Coconut source)
            if _coconut_match_args_len == 4:  #439 (line in Coconut source)
                if _coconut_match_args[0] == str:  #439 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[3]  #439 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, String):  #439 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is String and _coconut.len(_coconut_match_temp_52) == 1 else _coconut_match_data_fields(_coconut_match_temp_52, String, 'String', 1)  #439 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #439 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_53[0]  #439 (line in Coconut source)
                            if not _coconut_match_kwargs:  #439 (line in Coconut source)
                                _coconut_match_check_2 = True  #439 (line in Coconut source)
            if _coconut_match_check_2:  #439 (line in Coconut source)
                text = _coconut_match_set_name_text  #439 (line in Coconut source)

                return _coconut_tail_call_of(Right)(text)  #439 (line in Coconut source)

        if not _coconut_match_check_2:  #440 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #440 (line in Coconut source)
            if TYPE_CHECKING:  #440 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #440 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #440 (line in Coconut source)
                v = _coconut_sentinel  #440 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #440 (line in Coconut source)
                if _coconut_match_args[0] == str:  #440 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #440 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_54  #440 (line in Coconut source)
                    if not _coconut_match_kwargs:  #440 (line in Coconut source)
                        _coconut_match_check_2 = True  #440 (line in Coconut source)
            if _coconut_match_check_2:  #440 (line in Coconut source)
                v = _coconut_match_set_name_v  #440 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #440 (line in Coconut source)

        if not _coconut_match_check_2:  #441 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #441 (line in Coconut source)
            if TYPE_CHECKING:  #441 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #441 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #441 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #441 (line in Coconut source)
                origin = _coconut_sentinel  #441 (line in Coconut source)
                v = _coconut_sentinel  #441 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #441 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #441 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #441 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_55  #441 (line in Coconut source)
                if not _coconut_match_kwargs:  #441 (line in Coconut source)
                    _coconut_match_check_2 = True  #441 (line in Coconut source)
            if _coconut_match_check_2:  #441 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #441 (line in Coconut source)
                v = _coconut_match_set_name_v  #441 (line in Coconut source)
                if (_is_subclass)(origin, int):  #441 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_int_type)(origin, v)  #441 (line in Coconut source)
                else:  #441 (line in Coconut source)
                    _coconut_match_check_2 = False  #441 (line in Coconut source)

        if not _coconut_match_check_2:  #442 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #442 (line in Coconut source)
            if TYPE_CHECKING:  #442 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #442 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #442 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #442 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #442 (line in Coconut source)
                args = _coconut_sentinel  #442 (line in Coconut source)
                tp = _coconut_sentinel  #442 (line in Coconut source)
                v = _coconut_sentinel  #442 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #442 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #442 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #442 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #442 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #442 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_56  #442 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_57  #442 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_58  #442 (line in Coconut source)
                    if not _coconut_match_kwargs:  #442 (line in Coconut source)
                        _coconut_match_check_2 = True  #442 (line in Coconut source)
            if _coconut_match_check_2:  #442 (line in Coconut source)
                args = _coconut_match_set_name_args  #442 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #442 (line in Coconut source)
                v = _coconut_match_set_name_v  #442 (line in Coconut source)

                return _coconut_tail_call_of(_parse_union)(tp, args, v)  #442 (line in Coconut source)

        if not _coconut_match_check_2:  #443 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #443 (line in Coconut source)
            if TYPE_CHECKING:  #443 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #443 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #443 (line in Coconut source)
                origin = _coconut_sentinel  #443 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #443 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #443 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[3]  #443 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, Null):  #443 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is Null and _coconut.len(_coconut_match_temp_59) == 0 else _coconut_match_data_fields(_coconut_match_temp_59, Null, 'Null', 0)  #443 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #443 (line in Coconut source)
                        if not _coconut_match_kwargs:  #443 (line in Coconut source)
                            _coconut_match_check_2 = True  #443 (line in Coconut source)
            if _coconut_match_check_2:  #443 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #443 (line in Coconut source)
                if origin is Maybe or origin is Just:  #443 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #443 (line in Coconut source)
                else:  #443 (line in Coconut source)
                    _coconut_match_check_2 = False  #443 (line in Coconut source)

        if not _coconut_match_check_2:  #444 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #444 (line in Coconut source)
            if TYPE_CHECKING:  #444 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #444 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #444 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #444 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #444 (line in Coconut source)
                origin = _coconut_sentinel  #444 (line in Coconut source)
                args = _coconut_sentinel  #444 (line in Coconut source)
                v = _coconut_sentinel  #444 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #444 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #444 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #444 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #444 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_61  #444 (line in Coconut source)
                if not _coconut_match_kwargs:  #444 (line in Coconut source)
                    _coconut_match_check_2 = True  #444 (line in Coconut source)
            if _coconut_match_check_2:  #444 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #444 (line in Coconut source)
                args = _coconut_match_set_name_args  #444 (line in Coconut source)
                v = _coconut_match_set_name_v  #444 (line in Coconut source)
                if origin is Maybe or origin is Just:  #444 (line in Coconut source)

                    return (fmap)(Just, _parse(args[0] if args else T.Any, v))  #444 (line in Coconut source)
                else:  #444 (line in Coconut source)
                    _coconut_match_check_2 = False  #444 (line in Coconut source)

        if not _coconut_match_check_2:  #447 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #447 (line in Coconut source)
            if TYPE_CHECKING:  #447 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #447 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #447 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #447 (line in Coconut source)
                args = _coconut_sentinel  #447 (line in Coconut source)
                items = _coconut_sentinel  #447 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #447 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #447 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #447 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[3]  #447 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Object):  #447 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is Object and _coconut.len(_coconut_match_temp_62) == 1 else _coconut_match_data_fields(_coconut_match_temp_62, Object, 'Object', 1)  #447 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #447 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_63[0]  #447 (line in Coconut source)
                            if not _coconut_match_kwargs:  #447 (line in Coconut source)
                                _coconut_match_check_2 = True  #447 (line in Coconut source)
            if _coconut_match_check_2:  #447 (line in Coconut source)
                args = _coconut_match_set_name_args  #447 (line in Coconut source)
                items = _coconut_match_set_name_items  #447 (line in Coconut source)
                if len(items) == 1 and ("Left" in items or "Right" in items):  #447 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_either)(args, items)  #447 (line in Coconut source)
                else:  #447 (line in Coconut source)
                    _coconut_match_check_2 = False  #447 (line in Coconut source)

        if not _coconut_match_check_2:  #450 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #450 (line in Coconut source)
            if TYPE_CHECKING:  #450 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #450 (line in Coconut source)
            if _coconut_match_args_len == 4:  #450 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #450 (line in Coconut source)
                    if not _coconut_match_kwargs:  #450 (line in Coconut source)
                        _coconut_match_check_2 = True  #450 (line in Coconut source)
            if _coconut_match_check_2:  #450 (line in Coconut source)

                return _coconut_tail_call_of(Left)('parsing Either failed, expected an object with a single property "Left" or "Right"')  #450 (line in Coconut source)

        if not _coconut_match_check_2:  #453 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #453 (line in Coconut source)
            if TYPE_CHECKING:  #453 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #453 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #453 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #453 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #453 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #453 (line in Coconut source)
                origin = _coconut_sentinel  #453 (line in Coconut source)
                args = _coconut_sentinel  #453 (line in Coconut source)
                tp = _coconut_sentinel  #453 (line in Coconut source)
                elems = _coconut_sentinel  #453 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #453 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #453 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #453 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #453 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[2]  #453 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3]  #453 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Array):  #453 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Array and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, Array, 'Array', 1)  #453 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #453 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_65[0]  #453 (line in Coconut source)
                            if not _coconut_match_kwargs:  #453 (line in Coconut source)
                                _coconut_match_check_2 = True  #453 (line in Coconut source)
            if _coconut_match_check_2:  #453 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #453 (line in Coconut source)
                args = _coconut_match_set_name_args  #453 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #453 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #453 (line in Coconut source)

                return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #453 (line in Coconut source)

        if not _coconut_match_check_2:  #454 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #454 (line in Coconut source)
            if TYPE_CHECKING:  #454 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #454 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #454 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #454 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #454 (line in Coconut source)
                origin = _coconut_sentinel  #454 (line in Coconut source)
                tp = _coconut_sentinel  #454 (line in Coconut source)
                v = _coconut_sentinel  #454 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #454 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #454 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #454 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #454 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #454 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_66  #454 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_67  #454 (line in Coconut source)
                    if not _coconut_match_kwargs:  #454 (line in Coconut source)
                        _coconut_match_check_2 = True  #454 (line in Coconut source)
            if _coconut_match_check_2:  #454 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #454 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #454 (line in Coconut source)
                v = _coconut_match_set_name_v  #454 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #454 (line in Coconut source)

        if not _coconut_match_check_2:  #455 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #455 (line in Coconut source)
            if TYPE_CHECKING:  #455 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #455 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #455 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #455 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #455 (line in Coconut source)
                origin = _coconut_sentinel  #455 (line in Coconut source)
                args = _coconut_sentinel  #455 (line in Coconut source)
                items = _coconut_sentinel  #455 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #455 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #455 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #455 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[3]  #455 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, Object):  #455 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is Object and _coconut.len(_coconut_match_temp_68) == 1 else _coconut_match_data_fields(_coconut_match_temp_68, Object, 'Object', 1)  #455 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #455 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_69[0]  #455 (line in Coconut source)
                        if not _coconut_match_kwargs:  #455 (line in Coconut source)
                            _coconut_match_check_2 = True  #455 (line in Coconut source)
            if _coconut_match_check_2:  #455 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #455 (line in Coconut source)
                args = _coconut_match_set_name_args  #455 (line in Coconut source)
                items = _coconut_match_set_name_items  #455 (line in Coconut source)
                if origin in _MAPPINGS:  #455 (line in Coconut source)
# (keys that aren't text are written as an Array of pairs)
                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #455 (line in Coconut source)

                else:  #455 (line in Coconut source)
                    _coconut_match_check_2 = False  #455 (line in Coconut source)

        if not _coconut_match_check_2:  #457 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #457 (line in Coconut source)
            if TYPE_CHECKING:  #457 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #457 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #457 (line in Coconut source)
                _coconut_match_set_name_key_tp = _coconut_sentinel  #457 (line in Coconut source)
                _coconut_match_set_name_value_tp = _coconut_sentinel  #457 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #457 (line in Coconut source)
                origin = _coconut_sentinel  #457 (line in Coconut source)
                key_tp = _coconut_sentinel  #457 (line in Coconut source)
                value_tp = _coconut_sentinel  #457 (line in Coconut source)
                elems = _coconut_sentinel  #457 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #457 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #457 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #457 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[3]  #457 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_70, _coconut.list) or _coconut.isinstance(_coconut_match_temp_70, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_70) == 2) and (_coconut.isinstance(_coconut_match_temp_71, Array)):  #457 (line in Coconut source)
                    _coconut_match_set_name_key_tp = _coconut_match_temp_70[0]  #457 (line in Coconut source)
                    _coconut_match_set_name_value_tp = _coconut_match_temp_70[1]  #457 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Array and _coconut.len(_coconut_match_temp_71) == 1 else _coconut_match_data_fields(_coconut_match_temp_71, Array, 'Array', 1)  #457 (line in Coconut source)
                    if _coconut_match_temp_72 is not None:  #457 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_72[0]  #457 (line in Coconut source)
                        if not _coconut_match_kwargs:  #457 (line in Coconut source)
                            _coconut_match_check_2 = True  #457 (line in Coconut source)
            if _coconut_match_check_2:  #457 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #457 (line in Coconut source)
                key_tp = _coconut_match_set_name_key_tp  #457 (line in Coconut source)
                value_tp = _coconut_match_set_name_value_tp  #457 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #457 (line in Coconut source)
                if origin in _MAPPINGS and key_tp not in (str, int):  #457 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_70, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_70, _coconut.str_like_types)):  #457 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #457 (line in Coconut source)

                    return (fmap)(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(elems)))  #458 (line in Coconut source)
                else:  #457 (line in Coconut source)
                    _coconut_match_check_2 = False  #457 (line in Coconut source)

        if not _coconut_match_check_2:  #459 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #459 (line in Coconut source)
            if TYPE_CHECKING:  #459 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #459 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #459 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #459 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #459 (line in Coconut source)
                origin = _coconut_sentinel  #459 (line in Coconut source)
                tp = _coconut_sentinel  #459 (line in Coconut source)
                v = _coconut_sentinel  #459 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #459 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #459 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #459 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #459 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_73  #459 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_74  #459 (line in Coconut source)
                if not _coconut_match_kwargs:  #459 (line in Coconut source)
                    _coconut_match_check_2 = True  #459 (line in Coconut source)
            if _coconut_match_check_2:  #459 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #459 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #459 (line in Coconut source)
                v = _coconut_match_set_name_v  #459 (line in Coconut source)
                if origin in _MAPPINGS:  #459 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #459 (line in Coconut source)
                else:  #459 (line in Coconut source)
                    _coconut_match_check_2 = False  #459 (line in Coconut source)

        if not _coconut_match_check_2:  #460 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #460 (line in Coconut source)
            if TYPE_CHECKING:  #460 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #460 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #460 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #460 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #460 (line in Coconut source)
                origin = _coconut_sentinel  #460 (line in Coconut source)
                args = _coconut_sentinel  #460 (line in Coconut source)
                v = _coconut_sentinel  #460 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #460 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #460 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #460 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #460 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_75  #460 (line in Coconut source)
                if not _coconut_match_kwargs:  #460 (line in Coconut source)
                    _coconut_match_check_2 = True  #460 (line in Coconut source)
            if _coconut_match_check_2:  #460 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #460 (line in Coconut source)
                args = _coconut_match_set_name_args  #460 (line in Coconut source)
                v = _coconut_match_set_name_v  #460 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #460 (line in Coconut source)

                    return (fmap)(origin, _parse(_wrapped(origin, args), v))  #460 (line in Coconut source)
                else:  #460 (line in Coconut source)
                    _coconut_match_check_2 = False  #460 (line in Coconut source)

        if not _coconut_match_check_2:  #461 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #461 (line in Coconut source)
            if TYPE_CHECKING:  #461 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #461 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #461 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #461 (line in Coconut source)
                tp = _coconut_sentinel  #461 (line in Coconut source)
                v = _coconut_sentinel  #461 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #461 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #461 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #461 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_76  #461 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_77  #461 (line in Coconut source)
                if not _coconut_match_kwargs:  #461 (line in Coconut source)
                    _coconut_match_check_2 = True  #461 (line in Coconut source)
            if _coconut_match_check_2:  #461 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #461 (line in Coconut source)
                v = _coconut_match_set_name_v  #461 (line in Coconut source)
                if _is_data(tp):  #461 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseJSON)(defaultOptions, tp, v)  #461 (line in Coconut source)
                else:  #461 (line in Coconut source)
                    _coconut_match_check_2 = False  #461 (line in Coconut source)

        if not _coconut_match_check_2:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #462 (line in Coconut source)
            if TYPE_CHECKING:  #462 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #462 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #462 (line in Coconut source)
                tp = _coconut_sentinel  #462 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #462 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #462 (line in Coconut source)
                if not _coconut_match_kwargs:  #462 (line in Coconut source)
                    _coconut_match_check_2 = True  #462 (line in Coconut source)
            if _coconut_match_check_2:  #462 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #462 (line in Coconut source)

                raise TypeError("no FromJSON instance for " + _type_name(tp))  #463 (line in Coconut source)



        if _coconut_match_check_2 is False:  #422 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as:', _coconut_match_args)  #422 (line in Coconut source)




def _is_subclass(origin: T.Any, cls: type) -> bool:  #466 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, cls)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #466 (line in Coconut source)


def _wrapped(newtype: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #469 (line in Coconut source)
    """The type that a newtype wraps."""  #470 (line in Coconut source)
    return ((next)((iter)(field_types(newtype, args).values())))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #469 (line in Coconut source)


def _is_data(tp: T.Any) -> bool:  #478 (line in Coconut source)
    """Whether tp is a data type or a union."""  #479 (line in Coconut source)
    _coconut_where_origin_2 = type_parts(tp)[0]  #481 (line in Coconut source)


    return (hasattr)(_coconut_where_origin_2, "_fields") or (isinstance)(_coconut_where_origin_2, type) and bool(_cases(_coconut_where_origin_2))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #478 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def _exact(n: _coconut.typing.Union[int, float]) -> _Fraction:  #484 (line in Coconut source)
    """n as it's written, so that 0.1 is a tenth."""  #485 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(str(n))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exact)  #484 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def _parse_int_type(tp: T.Any, v: Value) -> Either:  #489 (line in Coconut source)
    """Natural, or one of the sized integers of Data.Int and Data.Word."""  #490 (line in Coconut source)
    return _coconut_tail_call_of(_parse(int, v).__bind__)(lambda n: (lambda x: (Right(x) if x is not None and int(x) == n else Left("parsing {_coconut_format_0} failed, value is out of range: {_coconut_format_1}".format(_coconut_format_0=(tp.__name__), _coconut_format_1=(n)))))((safe_call(tp, n)).result_or(None)))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_int_type)  #489 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #499 (line in Coconut source)
    if (__coconut_none_coalesce_2__ := next((r for r in (_parse(a, v) for a in args) if (isinstance)(r, Right)), None)) is None:  #500 (line in Coconut source)
        return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, no alternative matched {_coconut_format_1}".format(_coconut_format_0=(_type_name(tp)), _coconut_format_1=(_value_type_name(v))))  #500 (line in Coconut source)
    return __coconut_none_coalesce_2__  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #499 (line in Coconut source)


def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #505 (line in Coconut source)
    return ((fmap)(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"]))) if "Left" in items else (fmap)(Right, _at('.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"]))))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #505 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #512 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #513 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping, frozendict)  #514 (line in Coconut source)


if TYPE_CHECKING:  #517 (line in Coconut source)
    @_coconut_tco  #517 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #517 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #517 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #517 (line in Coconut source)
else:  #517 (line in Coconut source)
    @_coconut_tco  #517 (line in Coconut source)
    @_coconut_match_params('1 tp, origin, args, elems', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "elems": 'T.Tuple[Value, ...]', "return": 'Either'})  #518 (line in Coconut source)
    def _parse_array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #517 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #517 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #517 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #517 (line in Coconut source)

        if TYPE_CHECKING:  #517 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #517 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #517 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #517 (line in Coconut source)
        if not _coconut_match_check_3:  #521 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #521 (line in Coconut source)
            if TYPE_CHECKING:  #521 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #521 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #521 (line in Coconut source)
                elem_tp = _coconut_sentinel  #521 (line in Coconut source)
                elems = _coconut_sentinel  #521 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #521 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #521 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[2]  #521 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #521 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_78, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_78, _coconut.list) or _coconut.isinstance(_coconut_match_temp_78, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_78) == 2) and (_coconut_match_temp_78[1] == Ellipsis):  #521 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_78[0]  #521 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_79  #521 (line in Coconut source)
                        if not _coconut_match_kwargs:  #521 (line in Coconut source)
                            _coconut_match_check_3 = True  #521 (line in Coconut source)
            if _coconut_match_check_3:  #521 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #521 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #521 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_78, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_78, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_78, _coconut.str_like_types)):  #521 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_array:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #521 (line in Coconut source)

                return (fmap)(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #521 (line in Coconut source)

        if not _coconut_match_check_3:  #522 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #522 (line in Coconut source)
            if TYPE_CHECKING:  #522 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #522 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #522 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #522 (line in Coconut source)
                args = _coconut_sentinel  #522 (line in Coconut source)
                elems = _coconut_sentinel  #522 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #522 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #522 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #522 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #522 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_80  #522 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_81  #522 (line in Coconut source)
                    if not _coconut_match_kwargs:  #522 (line in Coconut source)
                        _coconut_match_check_3 = True  #522 (line in Coconut source)
            if _coconut_match_check_3:  #522 (line in Coconut source)
                args = _coconut_match_set_name_args  #522 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #522 (line in Coconut source)
                if args and len(args) != len(elems):  #522 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0}-tuple failed, expected an array of length {_coconut_format_1}, but encountered an array of length {_coconut_format_2}".format(_coconut_format_0=(len(args)), _coconut_format_1=(len(args)), _coconut_format_2=(len(elems))))  #522 (line in Coconut source)
                else:  #522 (line in Coconut source)
                    _coconut_match_check_3 = False  #522 (line in Coconut source)

        if not _coconut_match_check_3:  #525 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #525 (line in Coconut source)
            if TYPE_CHECKING:  #525 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #525 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #525 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #525 (line in Coconut source)
                args = _coconut_sentinel  #525 (line in Coconut source)
                elems = _coconut_sentinel  #525 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #525 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #525 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #525 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #525 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_82  #525 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_83  #525 (line in Coconut source)
                    if not _coconut_match_kwargs:  #525 (line in Coconut source)
                        _coconut_match_check_3 = True  #525 (line in Coconut source)
            if _coconut_match_check_3:  #525 (line in Coconut source)
                args = _coconut_match_set_name_args  #525 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #525 (line in Coconut source)

                return (fmap)(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #525 (line in Coconut source)

        if not _coconut_match_check_3:  #526 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #526 (line in Coconut source)
            if TYPE_CHECKING:  #526 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #526 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #526 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #526 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #526 (line in Coconut source)
                origin = _coconut_sentinel  #526 (line in Coconut source)
                args = _coconut_sentinel  #526 (line in Coconut source)
                elems = _coconut_sentinel  #526 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #526 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #526 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #526 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #526 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_84  #526 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_85  #526 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_86  #526 (line in Coconut source)
                if not _coconut_match_kwargs:  #526 (line in Coconut source)
                    _coconut_match_check_3 = True  #526 (line in Coconut source)
            if _coconut_match_check_3:  #526 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #526 (line in Coconut source)
                args = _coconut_match_set_name_args  #526 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #526 (line in Coconut source)

                return (fmap)(origin if origin in (list, frozenset, set) else list if origin in _SEQUENCES else frozenset, _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #526 (line in Coconut source)



        if _coconut_match_check_3 is False:  #517 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array:', _coconut_match_args)  #517 (line in Coconut source)




@_coconut_tco  #531 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #531 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at("[{_coconut_format_0}]".format(_coconut_format_0=(i)), _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #531 (line in Coconut source)


if TYPE_CHECKING:  #535 (line in Coconut source)
    @_coconut_tco  #535 (line in Coconut source)
    def fromJSONKey(tp: T.Any, key: str) -> Either:  #535 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #535 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #535 (line in Coconut source)
else:  #535 (line in Coconut source)
    @_coconut_tco  #535 (line in Coconut source)
    @_coconut_match_params('0 tp, key', {"tp": 'T.Any', "key": 'str', "return": 'Either'})  #541 (line in Coconut source)
    def fromJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #535 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #535 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #535 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #535 (line in Coconut source)

        if TYPE_CHECKING:  #535 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #535 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #535 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #535 (line in Coconut source)
        if not _coconut_match_check_4:  #543 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #543 (line in Coconut source)
            if TYPE_CHECKING:  #543 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #543 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #543 (line in Coconut source)
                tp = _coconut_sentinel  #543 (line in Coconut source)
                key = _coconut_sentinel  #543 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #543 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #543 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #543 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_87  #543 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_88  #543 (line in Coconut source)
                if not _coconut_match_kwargs:  #543 (line in Coconut source)
                    _coconut_match_check_4 = True  #543 (line in Coconut source)
            if _coconut_match_check_4:  #543 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #543 (line in Coconut source)
                key = _coconut_match_set_name_key  #543 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__parseJSONKey__"):  #543 (line in Coconut source)

                    return _coconut_tail_call_of(method(type_parts(tp)[0], "__parseJSONKey__"))(key)  #543 (line in Coconut source)
                else:  #543 (line in Coconut source)
                    _coconut_match_check_4 = False  #543 (line in Coconut source)

        if not _coconut_match_check_4:  #546 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #546 (line in Coconut source)
            if TYPE_CHECKING:  #546 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #546 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #546 (line in Coconut source)
                key = _coconut_sentinel  #546 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #546 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #546 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #546 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_89  #546 (line in Coconut source)
                    if not _coconut_match_kwargs:  #546 (line in Coconut source)
                        _coconut_match_check_4 = True  #546 (line in Coconut source)
            if _coconut_match_check_4:  #546 (line in Coconut source)
                key = _coconut_match_set_name_key  #546 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(key, Left("parsing Bool failed, cannot parse key {_coconut_format_0!r} into Bool".format(_coconut_format_0=(key))))  #546 (line in Coconut source)

        if not _coconut_match_check_4:  #549 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #549 (line in Coconut source)
            if TYPE_CHECKING:  #549 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #549 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #549 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #549 (line in Coconut source)
                tp = _coconut_sentinel  #549 (line in Coconut source)
                key = _coconut_sentinel  #549 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #549 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #549 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #549 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_90  #549 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_91  #549 (line in Coconut source)
                if not _coconut_match_kwargs:  #549 (line in Coconut source)
                    _coconut_match_check_4 = True  #549 (line in Coconut source)
            if _coconut_match_check_4:  #549 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #549 (line in Coconut source)
                key = _coconut_match_set_name_key  #549 (line in Coconut source)
                if (_is_subclass)(tp, int) or tp is float:  #549 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right, safe_call(tp, key))).result_or)(Left("parsing {_coconut_format_0} failed, could not parse key {_coconut_format_1!r}".format(_coconut_format_0=(_haskell_names.get(tp, tp.__name__)), _coconut_format_1=(key))))  #549 (line in Coconut source)
                else:  #549 (line in Coconut source)
                    _coconut_match_check_4 = False  #549 (line in Coconut source)

        if not _coconut_match_check_4:  #554 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #554 (line in Coconut source)
            if TYPE_CHECKING:  #554 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #554 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #554 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #554 (line in Coconut source)
                tp = _coconut_sentinel  #554 (line in Coconut source)
                key = _coconut_sentinel  #554 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #554 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #554 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #554 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_92  #554 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_93  #554 (line in Coconut source)
                if not _coconut_match_kwargs:  #554 (line in Coconut source)
                    _coconut_match_check_4 = True  #554 (line in Coconut source)
            if _coconut_match_check_4:  #554 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #554 (line in Coconut source)
                key = _coconut_match_set_name_key  #554 (line in Coconut source)
                if (_is_subclass)(type_parts(tp)[0], Wrapper):  #554 (line in Coconut source)

                    return ((fmap)(type_parts(tp)[0], fromJSONKey(_wrapped(*type_parts(tp)), key)))  #554 (line in Coconut source)
                else:  #554 (line in Coconut source)
                    _coconut_match_check_4 = False  #554 (line in Coconut source)

        if not _coconut_match_check_4:  #557 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #557 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #557 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #557 (line in Coconut source)
                tp = _coconut_sentinel  #557 (line in Coconut source)
                key = _coconut_sentinel  #557 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #557 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #557 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #557 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_94  #557 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_95  #557 (line in Coconut source)
                if not _coconut_match_kwargs:  #557 (line in Coconut source)
                    _coconut_match_check_4 = True  #557 (line in Coconut source)
            if _coconut_match_check_4:  #557 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #557 (line in Coconut source)
                key = _coconut_match_set_name_key  #557 (line in Coconut source)
                if _is_data(tp):  #557 (line in Coconut source)

                    return _coconut_tail_call_of(_parse)(tp, String(key))  #557 (line in Coconut source)
                else:  #557 (line in Coconut source)
                    _coconut_match_check_4 = False  #557 (line in Coconut source)

        if not _coconut_match_check_4:  #558 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #558 (line in Coconut source)
            if TYPE_CHECKING:  #558 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #558 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #558 (line in Coconut source)
                key = _coconut_sentinel  #558 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #558 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #558 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_96  #558 (line in Coconut source)
                if not _coconut_match_kwargs:  #558 (line in Coconut source)
                    _coconut_match_check_4 = True  #558 (line in Coconut source)
            if _coconut_match_check_4:  #558 (line in Coconut source)
                key = _coconut_match_set_name_key  #558 (line in Coconut source)

                return _coconut_tail_call_of(Right)(key)  #558 (line in Coconut source)



        if _coconut_match_check_4 is False:  #535 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromJSONKey:', _coconut_match_args)  #535 (line in Coconut source)




_haskell_names = {int: "Int", float: "Double"}  #561 (line in Coconut source)


def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #564 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #569 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #570 (line in Coconut source)


    return (fmap)(dict, _sequence((_at(_key_path(k), (_both)(fromJSONKey(_coconut_where_key_tp_0, k), _parse(_coconut_where_value_tp_0, item))) for k, item in items.items())))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #564 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #573 (line in Coconut source)
    if (isinstance)(a, Left):  #574 (line in Coconut source)
        return a  #574 (line in Coconut source)
    if (isinstance)(b, Left):  #574 (line in Coconut source)
        return b  #574 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #573 (line in Coconut source)


def genericParseJSON(opts: Options, tp: T.Any, v: Value) -> Either:  #577 (line in Coconut source)
    """
    genericParseJSON :: (Generic a, GFromJSON (Rep a)) => Options -> Value -> Parser a
    -- parses a data type, or a union, as opts say
    """  #581 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_1 = type_parts(tp)  #587 (line in Coconut source)


    return (_parse_data(opts, _coconut_where_origin_3, _coconut_where_args_1, _coconut_where_origin_3, v) if (hasattr)(_coconut_where_origin_3, "_fields") and not opts.tagSingleConstructors else _parse_variant(opts, _coconut_where_origin_3, _coconut_where_args_1, _cases(_coconut_where_origin_3) or (_coconut_where_origin_3,), v))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseJSON)  #577 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def _parse_data(opts: Options, cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any, v: Value) -> Either:  #590 (line in Coconut source)
    """A data type (or a variant of the union owner) from an Object of its fields."""  #591 (line in Coconut source)
    types = field_types(cls, args, owner)  #592 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(types) == 1 and _variant_base(cls) is None:  #593 (line in Coconut source)
        return (fmap)(cls, _parse(types[cls._fields[0]], v))  #594 (line in Coconut source)
    if not (isinstance)(v, Object):  #595 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #596 (line in Coconut source)
    unknown = v.items.keys() - {*map(opts.fieldLabelModifier, types), _tag_field(opts.sumEncoding)}  #597 (line in Coconut source)
    if opts.rejectUnknownFields and unknown:  #598 (line in Coconut source)
        return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, unknown fields: {_coconut_format_1!r}".format(_coconut_format_0=(cls.__name__), _coconut_format_1=(sorted(unknown))))  #599 (line in Coconut source)
    fields = (_parse_field(opts, cls, tp, v.items, name) for name, tp in types.items())  #600 (line in Coconut source)
    return (fmap)(lambda values: cls(*values), _sequence(fields))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #590 (line in Coconut source)


def _tag_field(encoding: SumEncoding) -> _coconut.typing.Optional[str]:  #604 (line in Coconut source)
    return encoding.tagFieldName if (isinstance)(encoding, TaggedObject) else None  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_field)  #604 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def _parse_field(opts: Options, cls: T.Any, tp: T.Any, items: T.Mapping[str, Value], name: str) -> Either:  #607 (line in Coconut source)
    """The field called name (of type tp) of a cls, from the items of an Object."""  #608 (line in Coconut source)
    label = opts.fieldLabelModifier(name)  #609 (line in Coconut source)
    if label in items:  #610 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(label), _parse(tp, items[label]))  #611 (line in Coconut source)
    if name in cls._field_defaults:  #612 (line in Coconut source)
        return _coconut_tail_call_of(Right)(cls._field_defaults[name])  #613 (line in Coconut source)
    if opts.allowOmittedFields and _is_optional(tp):  #614 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(Just[T.Any], omittedField(tp)).x)  #615 (line in Coconut source)
    return _coconut_tail_call_of(Left)('parsing {_coconut_format_0} failed, key "{_coconut_format_1}" not found'.format(_coconut_format_0=(cls.__name__), _coconut_format_1=(label)))  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #607 (line in Coconut source)


@_coconut_tco  #619 (line in Coconut source)
def omittedField(tp: T.Any) -> Maybe:  #619 (line in Coconut source)
    """
    omittedField :: FromJSON a => Maybe a
    -- what a missing field of type tp is, if it can be missing
    """  #623 (line in Coconut source)
    if not _is_optional(tp):  #624 (line in Coconut source)
        return nothing  #624 (line in Coconut source)
    return _coconut_tail_call_of(Just)(nothing if type_parts(tp)[0] in (Maybe, Just) else None)  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omittedField)  #619 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def _parse_variant(opts: Options, base: T.Any, args: T.Tuple[T.Any, ...], classes: T.Tuple[T.Any, ...], v: Value) -> Either:  #627 (line in Coconut source)
    """A union, by the name of its variant, however opts say that's written."""  #630 (line in Coconut source)
    variants = {opts.constructorTagModifier(cls.__name__): cls for cls in classes}  #631 (line in Coconut source)
    if opts.allNullaryToStringTag and _all_nullary(base) and (isinstance)(v, String) and v.text in variants:  #632 (line in Coconut source)
        return _coconut_tail_call_of(Right)(variants[v.text]())  #633 (line in Coconut source)
    if (isinstance)(opts.sumEncoding, UntaggedValue):  #634 (line in Coconut source)
        return _coconut_tail_call_of(_parse_untagged)(opts, base, args, variants, v)  #635 (line in Coconut source)
    _coconut_case_match_to_3 = _untag(opts.sumEncoding, v)  #636 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #637 (line in Coconut source)
    if TYPE_CHECKING:  #637 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #637 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #637 (line in Coconut source)
        name = _coconut_sentinel  #637 (line in Coconut source)
        contents = _coconut_sentinel  #637 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #637 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_3[0]  #637 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_case_match_to_3[1]  #637 (line in Coconut source)
        _coconut_case_match_check_3 = True  #637 (line in Coconut source)
    if _coconut_case_match_check_3:  #637 (line in Coconut source)
        name = _coconut_match_set_name_name  #637 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #637 (line in Coconut source)
    if _coconut_case_match_check_3 and not (name in variants):  #637 (line in Coconut source)
        _coconut_case_match_check_3 = False  #637 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #637 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (name, contents) if name in variants:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #637 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #637 (line in Coconut source)
        if TYPE_CHECKING:  #637 (line in Coconut source)
            assert name in variants  #637 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(opts, variants[name], args, base, contents if variants[name]._fields else emptyObject)  #638 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #641 (line in Coconut source)
        return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected one of the tags {_coconut_format_1!r}".format(_coconut_format_0=(base.__name__), _coconut_format_1=(sorted(variants))))  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #627 (line in Coconut source)


if TYPE_CHECKING:  #645 (line in Coconut source)
    def _untag(encoding: SumEncoding, v: Value) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]:  #645 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #645 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #645 (line in Coconut source)
else:  #645 (line in Coconut source)
    @_coconut_match_params('2 encoding, v', {"encoding": 'SumEncoding', "v": 'Value', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]'})  #645 (line in Coconut source)
    def _untag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #645 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #645 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #645 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #645 (line in Coconut source)

        if TYPE_CHECKING:  #645 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #645 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #645 (line in Coconut source)
        if not _coconut_match_check_5:  #648 (line in Coconut source)
            if TYPE_CHECKING:  #648 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_sentinel  #648 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #648 (line in Coconut source)
                tag = _coconut_sentinel  #648 (line in Coconut source)
                items = _coconut_sentinel  #648 (line in Coconut source)
            if _coconut_match_args_len == 2:  #648 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[0]  #648 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1]  #648 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_97, TaggedObject)) and (_coconut.isinstance(_coconut_match_temp_98, Object)):  #648 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_temp_97 if _coconut_type(_coconut_match_temp_97) is TaggedObject and _coconut.len(_coconut_match_temp_97) == 2 else _coconut_match_data_fields(_coconut_match_temp_97, TaggedObject, 'TaggedObject', 2)  #648 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is Object and _coconut.len(_coconut_match_temp_98) == 1 else _coconut_match_data_fields(_coconut_match_temp_98, Object, 'Object', 1)  #648 (line in Coconut source)
                    if (_coconut_match_temp_99 is not None) and (_coconut_match_temp_100 is not None):  #648 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_99[0]  #648 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_100[0]  #648 (line in Coconut source)
                        if not _coconut_match_kwargs:  #648 (line in Coconut source)
                            _coconut_match_check_5 = True  #648 (line in Coconut source)
            if _coconut_match_check_5:  #648 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #648 (line in Coconut source)
                items = _coconut_match_set_name_items  #648 (line in Coconut source)
                if tag in items and (isinstance)(items[tag], String):  #648 (line in Coconut source)

                    return (items[tag].text, Object(items))  #649 (line in Coconut source)
                else:  #648 (line in Coconut source)
                    _coconut_match_check_5 = False  #648 (line in Coconut source)

        if not _coconut_match_check_5:  #650 (line in Coconut source)
            if TYPE_CHECKING:  #650 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #650 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #650 (line in Coconut source)
                items = _coconut_sentinel  #650 (line in Coconut source)
            if _coconut_match_args_len == 2:  #650 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0]  #650 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1]  #650 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_101, ObjectWithSingleField)) and (_coconut.isinstance(_coconut_match_temp_102, Object)):  #650 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_temp_101 if _coconut_type(_coconut_match_temp_101) is ObjectWithSingleField and _coconut.len(_coconut_match_temp_101) == 0 else _coconut_match_data_fields(_coconut_match_temp_101, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #650 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_temp_102 if _coconut_type(_coconut_match_temp_102) is Object and _coconut.len(_coconut_match_temp_102) == 1 else _coconut_match_data_fields(_coconut_match_temp_102, Object, 'Object', 1)  #650 (line in Coconut source)
                    if (_coconut_match_temp_103 is not None) and (_coconut_match_temp_104 is not None):  #650 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_104[0]  #650 (line in Coconut source)
                        if not _coconut_match_kwargs:  #650 (line in Coconut source)
                            _coconut_match_check_5 = True  #650 (line in Coconut source)
            if _coconut_match_check_5:  #650 (line in Coconut source)
                items = _coconut_match_set_name_items  #650 (line in Coconut source)
                if len(items) == 1:  #650 (line in Coconut source)

                    return tuple(items.items())[0]  #650 (line in Coconut source)
                else:  #650 (line in Coconut source)
                    _coconut_match_check_5 = False  #650 (line in Coconut source)

        if not _coconut_match_check_5:  #651 (line in Coconut source)
            if TYPE_CHECKING:  #651 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #651 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #651 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_sentinel  #651 (line in Coconut source)
                name = _coconut_sentinel  #651 (line in Coconut source)
                contents = _coconut_sentinel  #651 (line in Coconut source)
            if _coconut_match_args_len == 2:  #651 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0]  #651 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1]  #651 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_105, TwoElemArray)) and (_coconut.isinstance(_coconut_match_temp_106, Array)):  #651 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_temp_105 if _coconut_type(_coconut_match_temp_105) is TwoElemArray and _coconut.len(_coconut_match_temp_105) == 0 else _coconut_match_data_fields(_coconut_match_temp_105, TwoElemArray, 'TwoElemArray', 0)  #651 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_temp_106 if _coconut_type(_coconut_match_temp_106) is Array and _coconut.len(_coconut_match_temp_106) == 1 else _coconut_match_data_fields(_coconut_match_temp_106, Array, 'Array', 1)  #651 (line in Coconut source)
                    if (_coconut_match_temp_107 is not None) and (_coconut_match_temp_108 is not None):  #651 (line in Coconut source)
                        _coconut_match_temp_109 = _coconut_match_temp_108[0]  #651 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_109, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_109, _coconut.list) or _coconut.isinstance(_coconut_match_temp_109, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_109) == 2):  #651 (line in Coconut source)
                            _coconut_match_temp_110 = _coconut_match_temp_109[0]  #651 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_109[1]  #651 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_110, String):  #651 (line in Coconut source)
                                _coconut_match_temp_111 = _coconut_match_temp_110 if _coconut_type(_coconut_match_temp_110) is String and _coconut.len(_coconut_match_temp_110) == 1 else _coconut_match_data_fields(_coconut_match_temp_110, String, 'String', 1)  #651 (line in Coconut source)
                                if _coconut_match_temp_111 is not None:  #651 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_111[0]  #651 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #651 (line in Coconut source)
                                        _coconut_match_check_5 = True  #651 (line in Coconut source)
            if _coconut_match_check_5:  #651 (line in Coconut source)
                name = _coconut_match_set_name_name  #651 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #651 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_109, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_109, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_109, _coconut.str_like_types)):  #651 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _untag:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #651 (line in Coconut source)

                return (name, contents)  #651 (line in Coconut source)

        if not _coconut_match_check_5:  #652 (line in Coconut source)
            if TYPE_CHECKING:  #652 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #652 (line in Coconut source)
            if _coconut_match_args_len == 2:  #652 (line in Coconut source)
                if not _coconut_match_kwargs:  #652 (line in Coconut source)
                    _coconut_match_check_5 = True  #652 (line in Coconut source)
            if _coconut_match_check_5:  #652 (line in Coconut source)

                return None  #652 (line in Coconut source)



        if _coconut_match_check_5 is False:  #645 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _untag:', _coconut_match_args)  #645 (line in Coconut source)




def _parse_untagged(opts: Options, base: T.Any, args: T.Tuple[T.Any, ...], variants: T.Mapping[str, T.Any], v: Value) -> Either:  #655 (line in Coconut source)
    """The first variant that v can be."""  #658 (line in Coconut source)
    _coconut_where_results_0 = (_parse_data(opts, cls, args, base, v) if cls._fields else Right(cls()) if v == String(name) else Left(name) for name, cls in variants.items())  #660 (line in Coconut source)
    _coconut_where_successes_0 = (result for result in _coconut_where_results_0 if (isinstance)(result, Right))  #665 (line in Coconut source)


    return (Left("parsing {_coconut_format_0} failed, no variant matched {_coconut_format_1}".format(_coconut_format_0=(base.__name__), _coconut_format_1=(_value_type_name(v)))) if (__coconut_none_coalesce_3__ := next(_coconut_where_successes_0, None)) is None else __coconut_none_coalesce_3__)  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_untagged)  #655 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #671 (line in Coconut source)
class _Deriver(T.Protocol):  #668 (line in Coconut source)
    """A decorator that returns the type it's given."""  #669 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_0, /) -> _coconut_typevar_A_0:  #671 (line in Coconut source)
        ...  #671 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #671 (line in Coconut source)

def deriveJSON(opts: Options) -> _Deriver:  #674 (line in Coconut source)
    """
    deriveJSON :: Options -> Name -> Q [Dec]
    -- (from Data.Aeson.TH) a decorator for a data type, or a function to
    --  call on a union, that makes it convert to and from JSON as opts say:
    --      instance ToJSON a where toJSON = genericToJSON opts
    --      instance FromJSON a where parseJSON = genericParseJSON opts
    """  #681 (line in Coconut source)
    return _coconut_partial(_derive_json, opts)  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveJSON)  #674 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #685 (line in Coconut source)

def _derive_json(opts: Options, tp: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #685 (line in Coconut source)
    @instance(tp)  #686 (line in Coconut source)
    class _Derived():  #687 (line in Coconut source)
        @_coconut_tco  #688 (line in Coconut source)
        def __toJSON__(self) -> Value:  #688 (line in Coconut source)
            return _coconut_tail_call_of(genericToJSON)(opts, self)  #688 (line in Coconut source)


        @classmethod  #690 (line in Coconut source)
        @_coconut_tco  #691 (line in Coconut source)
        def __parseJSON__(cls, v: Value, *args: T.Any) -> Either:  #691 (line in Coconut source)
            return _coconut_tail_call_of(genericParseJSON)(opts, T.cast(T.Any, cls)[args] if args else cls, v)  #692 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Value": lambda: Value, "T": lambda: T, "Either": lambda: Either})  #692 (line in Coconut source)

    return tp  #694 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_json)  #685 (line in Coconut source)


@_coconut_tco  #697 (line in Coconut source)
def fromJSON(tp: T.Any, v: Value) -> Result:  #697 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #700 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #697 (line in Coconut source)


@_coconut_tco  #704 (line in Coconut source)
def parseJSON(tp: T.Any, v: Value) -> Either:  #704 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #708 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #704 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def _loads(s: _coconut.typing.Union[bytes, str]) -> Either[str, Value]:  #712 (line in Coconut source)
    """The Value for some JSON, or what's wrong with it."""  #713 (line in Coconut source)
    try:  #714 (line in Coconut source)
        plain = _json.loads(s, parse_constant=_no_constant)  #715 (line in Coconut source)
    except ValueError as err:  #716 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #717 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_from_plain(plain))  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loads)  #712 (line in Coconut source)


def _no_constant(name: str) -> T.NoReturn:  #721 (line in Coconut source)
    raise ValueError("{_coconut_format_0} isn't JSON".format(_coconut_format_0=(name)))  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_constant)  #721 (line in Coconut source)


@_coconut_tco  #725 (line in Coconut source)
def eitherDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Either:  #725 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #728 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_loads(s).__bind__(_coconut_partial(_parse, tp)))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #725 (line in Coconut source)


@_coconut_tco  #732 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #732 (line in Coconut source)
# aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #734 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #734 (line in Coconut source)
    return result  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #732 (line in Coconut source)


@_coconut_tco  #737 (line in Coconut source)
def decode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Maybe:  #737 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #740 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #737 (line in Coconut source)


decodeStrict = decode  #744 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #745 (line in Coconut source)
decodeStrictText = decode  #746 (line in Coconut source)
eitherDecodeStrictText = eitherDecode  #747 (line in Coconut source)
# (the versions with a prime parse eagerly, as these always do)
decode_ = decode  #749 (line in Coconut source)
eitherDecode_ = eitherDecode  #750 (line in Coconut source)
decodeStrict_ = decode  #751 (line in Coconut source)
eitherDecodeStrict_ = eitherDecode  #752 (line in Coconut source)


class AesonException(Exception):  #755 (line in Coconut source)
    """
    newtype AesonException = AesonException String
    -- what throwDecode throws
    """  #759 (line in Coconut source)


@_coconut_tco  #762 (line in Coconut source)
def throwDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> T.Any:  #762 (line in Coconut source)
    """
    throwDecode :: (FromJSON a, MonadThrow m) => ByteString -> m a
    """  #765 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: pure(r.x) if (isinstance)(r, Right) else throwM(AesonException(r.x)))))(eitherDecode(tp, s))  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwDecode)  #762 (line in Coconut source)


throwDecodeStrict = throwDecode  #769 (line in Coconut source)
throwDecodeStrictText = throwDecode  #770 (line in Coconut source)


@_coconut_tco  #773 (line in Coconut source)
def encodeFile(path: str, x: T.Any) -> IO[Unit]:  #773 (line in Coconut source)
    """
    encodeFile :: ToJSON a => FilePath -> a -> IO ()
    """  #776 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, encode(x)))  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #773 (line in Coconut source)


def _write_file(path: str, contents: bytes) -> Unit:  #780 (line in Coconut source)
    with open(path, "wb") as handle:  #781 (line in Coconut source)
        handle.write(contents)  #782 (line in Coconut source)
    return ()  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #780 (line in Coconut source)


def _read_file(path: str) -> bytes:  #786 (line in Coconut source)
    with open(path, "rb") as handle:  #787 (line in Coconut source)
        return handle.read()  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #786 (line in Coconut source)


@_coconut_tco  #791 (line in Coconut source)
def decodeFileStrict(tp: T.Any, path: str) -> IO[Maybe]:  #791 (line in Coconut source)
    """
    decodeFileStrict :: FromJSON a => FilePath -> IO (Maybe a)
    """  #794 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: decode(tp, _read_file(path)))  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileStrict)  #791 (line in Coconut source)


@_coconut_tco  #798 (line in Coconut source)
def eitherDecodeFileStrict(tp: T.Any, path: str) -> IO[Either]:  #798 (line in Coconut source)
    """
    eitherDecodeFileStrict :: FromJSON a => FilePath -> IO (Either String a)
    """  #801 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: eitherDecode(tp, _read_file(path)))  #802 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecodeFileStrict)  #798 (line in Coconut source)


decodeFileStrict_ = decodeFileStrict  #805 (line in Coconut source)
eitherDecodeFileStrict_ = eitherDecodeFileStrict  #806 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #812 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #812 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #815 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #812 (line in Coconut source)


@_coconut_tco  #819 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #819 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #822 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #819 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #826 (line in Coconut source)
    if (isinstance)(v, kind):  #827 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #827 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(name), _coconut_format_1=(kind.__name__), _coconut_format_2=(_value_type_name(v))))  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #826 (line in Coconut source)


@_coconut_tco  #832 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #832 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #835 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #832 (line in Coconut source)


@_coconut_tco  #839 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #839 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #842 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #839 (line in Coconut source)


@_coconut_tco  #846 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #846 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #849 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #846 (line in Coconut source)


@_coconut_tco  #853 (line in Coconut source)
def withScientific(name: str, func: _coconut.typing.Callable[[_coconut.typing.Union[int, float]], Either], v: Value) -> Either:  #853 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #856 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #853 (line in Coconut source)


@_coconut_tco  #860 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #860 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #863 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #860 (line in Coconut source)


@_coconut_tco  #867 (line in Coconut source)
def withEmbeddedJSON(name: str, func: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #867 (line in Coconut source)
    """
    withEmbeddedJSON :: String -> (Value -> Parser a) -> Value -> Parser a
    -- for a String that itself holds JSON
    """  #871 (line in Coconut source)
    return _coconut_tail_call_of(withText)(name, lambda s: _loads(s).__bind__(func), v)  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEmbeddedJSON)  #867 (line in Coconut source)


@_coconut_tco  #875 (line in Coconut source)
def typeMismatch(expected: str, v: Value) -> Either:  #875 (line in Coconut source)
    """
    typeMismatch :: String -> Value -> Parser a
    -- fails, saying what kind of JSON value was expected instead of v
    """  #879 (line in Coconut source)
    return _coconut_tail_call_of(Left)("expected {_coconut_format_0}, but encountered {_coconut_format_1}".format(_coconut_format_0=(expected), _coconut_format_1=(_value_type_name(v))))  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeMismatch)  #875 (line in Coconut source)


@_coconut_tco  #883 (line in Coconut source)
def unexpected(v: Value) -> Either:  #883 (line in Coconut source)
    """
    unexpected :: Value -> Parser a
    """  #886 (line in Coconut source)
    return _coconut_tail_call_of(Left)("unexpected {_coconut_format_0}".format(_coconut_format_0=(_value_type_name(v))))  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #883 (line in Coconut source)


@_coconut_tco  #890 (line in Coconut source)
def parseFail(msg: str) -> Either:  #890 (line in Coconut source)
    """
    parseFail :: String -> Parser a
    """  #893 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFail)  #890 (line in Coconut source)


def modifyFailure(func: _coconut.typing.Callable[[str], str], parser: Either) -> Either:  #897 (line in Coconut source)
    """
    modifyFailure :: (String -> String) -> Parser a -> Parser a
    -- changes the message of a failure (but not where it happened)
    """  #901 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_msg_0 = _split_path(parser.x) if (isinstance)(parser, Left) else ("", "")  #903 (line in Coconut source)


    return Left(_coconut_where_path_0 + (": " if _coconut_where_path_0 else "") + func(_coconut_where_msg_0)) if (isinstance)(parser, Left) else parser  #902 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyFailure)  #897 (line in Coconut source)


def _split_path(msg: str) -> (_coconut.typing.Tuple[str, str]):  #906 (line in Coconut source)
    """Where a failure happened, and its message."""  #907 (line in Coconut source)
    _coconut_where_found_0 = _re.match(r"((?:\.\w+|\[\d+\]|\['.*?'\])+): (.*)", msg, _re.DOTALL)  #909 (line in Coconut source)


    return (_coconut_where_found_0.group(1), _coconut_where_found_0.group(2)) if _coconut_where_found_0 else ("", msg)  #908 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path)  #906 (line in Coconut source)


@_coconut_tco  #908 (line in Coconut source)
def prependFailure(prefix: str, parser: Either) -> Either:  #912 (line in Coconut source)
    """
    prependFailure :: String -> Parser a -> Parser a
    """  #915 (line in Coconut source)
    return _coconut_tail_call_of(modifyFailure)((_coconut_left_section(_coconut.operator.add, prefix)), parser)  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependFailure)  #912 (line in Coconut source)


class _coconut_union_JSONPathElement(_coconut.union_base):  #919 (line in Coconut source)
    """
    data JSONPathElement = Key Key | Index Int
    """  #922 (line in Coconut source)
    __slots__ = ()  #919 (line in Coconut source)
    if TYPE_CHECKING:  #919 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Key], _coconut.typing.Type[Index]], ...]]'  #919 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_JSONPathElement]]'  #919 (line in Coconut source)
    else:  #919 (line in Coconut source)
        _coconut_union_variants = ('Key', 'Index')  #919 (line in Coconut source)
_coconut.class_named(_coconut_py_str('JSONPathElement'))(_coconut_union_JSONPathElement)  #919 (line in Coconut source)
class Key(_coconut_union_JSONPathElement, _coconut.typing.NamedTuple("Key", [("key", 'str')]), _coconut.union_variant):  #923 (line in Coconut source)
    __slots__ = ()  #923 (line in Coconut source)
    _coconut_is_data = True  #923 (line in Coconut source)
    __match_args__ = ('key',)  #923 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #923 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #923 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #923 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #923 (line in Coconut source)
    def __eq__(self, other):  #923 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #923 (line in Coconut source)
    def __hash__(self):  #923 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #923 (line in Coconut source)
    if not TYPE_CHECKING:  #923 (line in Coconut source)
        key: str  #923 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #923 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #923 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #923 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #923 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #923 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #923 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #923 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #923 (line in Coconut source)
class Index(_coconut_union_JSONPathElement, _coconut.typing.NamedTuple("Index", [("index", 'int')]), _coconut.union_variant):  #924 (line in Coconut source)
    __slots__ = ()  #924 (line in Coconut source)
    _coconut_is_data = True  #924 (line in Coconut source)
    __match_args__ = ('index',)  #924 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #924 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #924 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #924 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #924 (line in Coconut source)
    def __eq__(self, other):  #924 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #924 (line in Coconut source)
    def __hash__(self):  #924 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #924 (line in Coconut source)
    if not TYPE_CHECKING:  #924 (line in Coconut source)
        index: int  #924 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #924 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #924 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #924 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #924 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #924 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #924 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #924 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #924 (line in Coconut source)


if TYPE_CHECKING:  #919 (line in Coconut source)
    JSONPathElement = Key | Index  #919 (line in Coconut source)
else:  #919 (line in Coconut source)
    _coconut_union_JSONPathElement.__union_variants__ = (Key, Index)  #919 (line in Coconut source)
    _coconut_union_JSONPathElement.__union__ = _coconut_union_JSONPathElement  #919 (line in Coconut source)
    JSONPathElement = _coconut_union_JSONPathElement  #919 (line in Coconut source)

if TYPE_CHECKING:  #927 (line in Coconut source)
    @_coconut_tco  #927 (line in Coconut source)
    def _element_path(elem: JSONPathElement) -> str:  #927 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #927 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(elem: JSONPathElement) -> None:  #927 (line in Coconut source)
        if _coconut.isinstance(elem, Key) or _coconut.isinstance(elem, Index):  #927 (line in Coconut source)
            pass  #927 (line in Coconut source)
        else:  #927 (line in Coconut source)
            _coconut.match_must_be_total(elem)  #927 (line in Coconut source)

else:  #927 (line in Coconut source)
    @_coconut_tco  #927 (line in Coconut source)
    @_coconut_match_params('1 elem', {"elem": 'JSONPathElement', "return": 'str'})  #928 (line in Coconut source)
    def _element_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #927 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #927 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #927 (line in Coconut source)

        if TYPE_CHECKING:  #927 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #927 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #927 (line in Coconut source)
        if not _coconut_match_check_6:  #929 (line in Coconut source)
            if TYPE_CHECKING:  #929 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #929 (line in Coconut source)
                key = _coconut_sentinel  #929 (line in Coconut source)
            if _coconut_match_args_len == 1:  #929 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[0]  #929 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_112, Key):  #929 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_temp_112 if _coconut_type(_coconut_match_temp_112) is Key and _coconut.len(_coconut_match_temp_112) == 1 else _coconut_match_data_fields(_coconut_match_temp_112, Key, 'Key', 1)  #929 (line in Coconut source)
                    if _coconut_match_temp_113 is not None:  #929 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_113[0]  #929 (line in Coconut source)
                        if not _coconut_match_kwargs:  #929 (line in Coconut source)
                            _coconut_match_check_6 = True  #929 (line in Coconut source)
            if _coconut_match_check_6:  #929 (line in Coconut source)
                key = _coconut_match_set_name_key  #929 (line in Coconut source)

                return _coconut_tail_call_of(_key_path)(key)  #929 (line in Coconut source)

        if not _coconut_match_check_6:  #930 (line in Coconut source)
            if TYPE_CHECKING:  #930 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #930 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #930 (line in Coconut source)
                i = _coconut_sentinel  #930 (line in Coconut source)
            if _coconut_match_args_len == 1:  #930 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[0]  #930 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_114, Index):  #930 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_temp_114 if _coconut_type(_coconut_match_temp_114) is Index and _coconut.len(_coconut_match_temp_114) == 1 else _coconut_match_data_fields(_coconut_match_temp_114, Index, 'Index', 1)  #930 (line in Coconut source)
                    if _coconut_match_temp_115 is not None:  #930 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_115[0]  #930 (line in Coconut source)
                        if not _coconut_match_kwargs:  #930 (line in Coconut source)
                            _coconut_match_check_6 = True  #930 (line in Coconut source)
            if _coconut_match_check_6:  #930 (line in Coconut source)
                i = _coconut_match_set_name_i  #930 (line in Coconut source)

                return "[{_coconut_format_0}]".format(_coconut_format_0=(i))  #930 (line in Coconut source)



        if _coconut_match_check_6 is False:  #927 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _element_path:', _coconut_match_args)  #927 (line in Coconut source)




@_coconut_tco  #933 (line in Coconut source)
def withPath(parser: Either, elem: JSONPathElement) -> Either:  #933 (line in Coconut source)
    """
    (<?>) :: Parser a -> JSONPathElement -> Parser a
    -- adds where in a value parser was parsing to its error message
    """  #937 (line in Coconut source)
    return _coconut_tail_call_of(_at)(_element_path(elem), parser)  #938 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPath)  #933 (line in Coconut source)


_coconut_op_U3c_U3f_U3e = withPath  #942 (line in Coconut source)


@_coconut_tco  #945 (line in Coconut source)
def formatRelativePath(path: _coconut.typing.Iterable[JSONPathElement]) -> str:  #945 (line in Coconut source)
    """
    formatRelativePath :: JSONPath -> String
    """  #948 (line in Coconut source)
    return _coconut_tail_call_of(("".join))((map)(_element_path, path))  #949 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatRelativePath)  #945 (line in Coconut source)


def formatPath(path: _coconut.typing.Iterable[JSONPathElement]) -> str:  #956 (line in Coconut source)
    """
    formatPath :: JSONPath -> String
    -- formatPath([Key("a"), Index(0)]) == "$.a[0]"
    """  #960 (line in Coconut source)
    return "$" + formatRelativePath(path)  #961 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatPath)  #956 (line in Coconut source)


def formatError(path: _coconut.typing.Iterable[JSONPathElement], msg: str) -> str:  #964 (line in Coconut source)
    """
    formatError :: JSONPath -> String -> String
    """  #967 (line in Coconut source)
    return "Error in {_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(formatPath(path)), _coconut_format_1=(msg))  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatError)  #964 (line in Coconut source)


@_coconut_tco  #971 (line in Coconut source)
def explicitParseField(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #971 (line in Coconut source)
    """
    explicitParseField :: (Value -> Parser a) -> Object -> Key -> Parser a
    -- the key's value, parsed with parser
    """  #975 (line in Coconut source)
    if key in obj:  #976 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(key), parser(obj[key]))  #976 (line in Coconut source)
    return _coconut_tail_call_of(Left)('key "{_coconut_format_0}" not found'.format(_coconut_format_0=(key)))  #976 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseField)  #971 (line in Coconut source)


@_coconut_tco  #979 (line in Coconut source)
def explicitParseFieldMaybe(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #979 (line in Coconut source)
    """
    explicitParseFieldMaybe :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #983 (line in Coconut source)
    if (isinstance)(obj.get(key), Null):  #984 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #984 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(parser, obj, key)  #984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe)  #979 (line in Coconut source)


@_coconut_tco  #987 (line in Coconut source)
def explicitParseFieldMaybe_(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #987 (line in Coconut source)
    """
    explicitParseFieldMaybe' :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing
    """  #991 (line in Coconut source)
    if key in obj:  #992 (line in Coconut source)
        return (fmap)(Just, explicitParseField(parser, obj, key))  #992 (line in Coconut source)
    return _coconut_tail_call_of(Right)(nothing)  #992 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe_)  #987 (line in Coconut source)


@_coconut_tco  #995 (line in Coconut source)
def field(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #995 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #999 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseField)(_coconut_partial(_parse, tp), obj, key)  #1000 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #995 (line in Coconut source)


@_coconut_tco  #1003 (line in Coconut source)
def fieldMaybe(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #1003 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1007 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe)(_coconut_partial(_parse, tp), obj, key)  #1008 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #1003 (line in Coconut source)


@_coconut_tco  #1011 (line in Coconut source)
def fieldMaybe_(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #1011 (line in Coconut source)
    """
    (.:!) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing (a null has to parse as a tp)
    """  #1015 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(_coconut_partial(_parse, tp), obj, key)  #1016 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe_)  #1011 (line in Coconut source)


@_coconut_tco  #1019 (line in Coconut source)
def fieldOmit(obj: T.Mapping[str, Value], key: str, tp: T.Any) -> Either:  #1019 (line in Coconut source)
    """
    (.:?=) :: FromJSON a => Object -> Key -> Parser a
    -- the omittedField of tp if the key is missing or null
    """  #1023 (line in Coconut source)
    _coconut_case_match_to_4 = omittedField(tp)  #1024 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #1025 (line in Coconut source)
    if TYPE_CHECKING:  #1025 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #1025 (line in Coconut source)
        _coconut_match_set_name_default = _coconut_sentinel  #1025 (line in Coconut source)
        default = _coconut_sentinel  #1025 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just):  #1025 (line in Coconut source)
        _coconut_match_temp_116 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  #1025 (line in Coconut source)
        if _coconut_match_temp_116 is not None:  #1025 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_116[0]  #1025 (line in Coconut source)
            _coconut_case_match_check_4 = True  #1025 (line in Coconut source)
    if _coconut_case_match_check_4:  #1025 (line in Coconut source)
        default = _coconut_match_set_name_default  #1025 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #1025 (line in Coconut source)
        return (fmap)(lambda m: m.x if (isinstance)(m, Just) else default, fieldMaybe(obj, key, tp))  #1025 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #1026 (line in Coconut source)
        if TYPE_CHECKING:  #1026 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1026 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #1026 (line in Coconut source)
            _coconut_match_temp_117 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  #1026 (line in Coconut source)
            if _coconut_match_temp_117 is not None:  #1026 (line in Coconut source)
                _coconut_case_match_check_4 = True  #1026 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #1026 (line in Coconut source)
            return _coconut_tail_call_of(field)(obj, key, tp)  #1026 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #1024 (line in Coconut source)
        if TYPE_CHECKING:  #1024 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1024 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Just) or _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #1024 (line in Coconut source)
                _coconut.match_already_handled()  #1024 (line in Coconut source)
            else:  #1024 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #1024 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #1024 (line in Coconut source)

    raise _coconut_MatchError('match omittedField(tp):', _coconut_case_match_to_4)  #1024 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldOmit)  #1019 (line in Coconut source)


parseField = field  #1029 (line in Coconut source)
parseFieldMaybe = fieldMaybe  #1030 (line in Coconut source)
parseFieldMaybe_ = fieldMaybe_  #1031 (line in Coconut source)
parseFieldOmit = fieldOmit  #1032 (line in Coconut source)


@_coconut_tco  #1035 (line in Coconut source)
def parseIndexedJSON(parser: _coconut.typing.Callable[[Value], Either], i: int, v: Value) -> Either:  #1035 (line in Coconut source)
    """
    parseIndexedJSON :: (Value -> Parser a) -> Int -> Value -> Parser a
    -- parses an element of an Array, adding its index to an error
    """  #1039 (line in Coconut source)
    return _coconut_tail_call_of(_at)("[{_coconut_format_0}]".format(_coconut_format_0=(i)), parser(v))  #1040 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIndexedJSON)  #1035 (line in Coconut source)


@_coconut_tco  #1043 (line in Coconut source)
def listParser(parser: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1043 (line in Coconut source)
    """
    listParser :: (Value -> Parser a) -> Value -> Parser [a]
    """  #1046 (line in Coconut source)
    return _coconut_tail_call_of(withArray)("[]", lambda xs: _sequence((parseIndexedJSON(parser, i, x) for i, x in enumerate(xs))), v)  #1047 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(listParser)  #1043 (line in Coconut source)


def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #1053 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #1057 (line in Coconut source)
    return (fmap)(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #1058 (line in Coconut source)


# Instances for the prelude's own types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #1053 (line in Coconut source)


@_coconut_tco  #1064 (line in Coconut source)
def _parse_text(name: str, parser: _coconut.typing.Callable[[str], Maybe[T.Any]], text: str) -> Either:  #1064 (line in Coconut source)
    _coconut_case_match_to_5 = parser(text)  #1065 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1066 (line in Coconut source)
    if TYPE_CHECKING:  #1066 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1066 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1066 (line in Coconut source)
        x = _coconut_sentinel  #1066 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #1066 (line in Coconut source)
        _coconut_match_temp_118 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  #1066 (line in Coconut source)
        if _coconut_match_temp_118 is not None:  #1066 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_118[0]  #1066 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1066 (line in Coconut source)
    if _coconut_case_match_check_5:  #1066 (line in Coconut source)
        x = _coconut_match_set_name_x  #1066 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1066 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #1066 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1067 (line in Coconut source)
        if TYPE_CHECKING:  #1067 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1067 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1067 (line in Coconut source)
            _coconut_match_temp_119 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  #1067 (line in Coconut source)
            if _coconut_match_temp_119 is not None:  #1067 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1067 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1067 (line in Coconut source)
            return _coconut_tail_call_of(Left)("could not parse {_coconut_format_0}: {_coconut_format_1!r}".format(_coconut_format_0=(name), _coconut_format_1=(text)))  #1067 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1065 (line in Coconut source)
        if TYPE_CHECKING:  #1065 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1065 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Just) or _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1065 (line in Coconut source)
                _coconut.match_already_handled()  #1065 (line in Coconut source)
            else:  #1065 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1065 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1065 (line in Coconut source)

    raise _coconut_MatchError('match parser(text):', _coconut_case_match_to_5)  #1065 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_text)  #1064 (line in Coconut source)


@_coconut_tco  #1070 (line in Coconut source)
def _parse_iso(tp: T.Any, text: str) -> Maybe[T.Any]:  #1070 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(iso8601ParseM(tp, text), nothing)  #1070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_iso)  #1070 (line in Coconut source)


@instance(Day, TimeOfDay, LocalTime, Month, CalendarDiffDays, CalendarDiffTime)  #1073 (line in Coconut source)
class _ISO8601JSON():  #1074 (line in Coconut source)
    """The types that are written in their ISO 8601 formats."""  #1075 (line in Coconut source)

    @_coconut_tco  #1077 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1077 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1077 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1079 (line in Coconut source)
        return String(iso8601Show(self))  #1079 (line in Coconut source)


    @classmethod  #1081 (line in Coconut source)
    @_coconut_tco  #1082 (line in Coconut source)
    def __parseJSONKey__(cls, text: str) -> Either:  #1082 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(cls.__name__, _coconut_partial(_parse_iso, cls), text)  #1082 (line in Coconut source)


    @classmethod  #1084 (line in Coconut source)
    @_coconut_tco  #1085 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1085 (line in Coconut source)
        return _coconut_tail_call_of(withText)(cls.__name__, _coconut_partial(fromJSONKey, cls), v)  #1085 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1085 (line in Coconut source)

@_coconut_tco  #1088 (line in Coconut source)
def _parse_zoned(text: str) -> Maybe[ZonedTime]:  #1088 (line in Coconut source)
    """A time with an offset, which can be Z, and with a space for the T."""  #1089 (line in Coconut source)
    return _coconut_tail_call_of(_parse_iso)(ZonedTime, _re.sub("Z$", "+00:00", text.replace(" ", "T", 1)))  #1090 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_zoned)  #1088 (line in Coconut source)


@instance(ZonedTime)  #1093 (line in Coconut source)
class _ZonedTimeJSON():  #1094 (line in Coconut source)
    @_coconut_tco  #1095 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1095 (line in Coconut source)
        return _coconut_tail_call_of((_re.sub))(r"\+00:00$", "Z", iso8601Show(self))  #1095 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1097 (line in Coconut source)
        return String(_ZonedTimeJSON.__toJSONKey__(self))  #1097 (line in Coconut source)


    @staticmethod  #1099 (line in Coconut source)
    @_coconut_tco  #1100 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1100 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("ZonedTime", _parse_zoned, text)  #1100 (line in Coconut source)


    @staticmethod  #1102 (line in Coconut source)
    @_coconut_tco  #1103 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1103 (line in Coconut source)
        return _coconut_tail_call_of(withText)("ZonedTime", _coconut_partial(fromJSONKey, ZonedTime), v)  #1103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1103 (line in Coconut source)

@instance(UTCTime)  #1106 (line in Coconut source)
class _UTCTimeJSON():  #1107 (line in Coconut source)
    @_coconut_tco  #1108 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1108 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1108 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1110 (line in Coconut source)
        return String(iso8601Show(self))  #1110 (line in Coconut source)


    @staticmethod  #1112 (line in Coconut source)
    @_coconut_tco  #1113 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1113 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("UTCTime", lambda s: (fmap)(zonedTimeToUTC, _parse_zoned(s)), text)  #1114 (line in Coconut source)


    @staticmethod  #1116 (line in Coconut source)
    @_coconut_tco  #1117 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1117 (line in Coconut source)
        return _coconut_tail_call_of(withText)("UTCTime", _coconut_partial(fromJSONKey, UTCTime), v)  #1117 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1117 (line in Coconut source)

def _number(x: _Fraction) -> Value:  #1120 (line in Coconut source)
    """The Number nearest to x."""  #1121 (line in Coconut source)
    return Number(x.numerator if x.denominator == 1 else float(x))  #1122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #1120 (line in Coconut source)


@instance(DiffTime, NominalDiffTime)  #1125 (line in Coconut source)
class _DiffTimeJSON():  #1126 (line in Coconut source)
    """Lengths of time, as numbers of seconds."""  #1127 (line in Coconut source)

    @_coconut_tco  #1129 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1129 (line in Coconut source)
        return _coconut_tail_call_of(_number)(T.cast(DiffTime, self).seconds())  #1129 (line in Coconut source)


    @classmethod  #1131 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1132 (line in Coconut source)
        _coconut_where_to_diff_time_0: T.Any = secondsToDiffTime if (issubclass)(cls, DiffTime) else secondsToNominalDiffTime  #1134 (line in Coconut source)


        return withScientific(cls.__name__, _coconut_base_compose(_exact, (_coconut_where_to_diff_time_0, 0, False), (Right, 0, False)), v)  #1133 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1132 (line in Coconut source)

deriveJSON(defaultOptions._replace(constructorTagModifier=((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))))(DayOfWeek)  #1137 (line in Coconut source)


@instance(Fixed)  #1140 (line in Coconut source)
class _FixedJSON():  #1141 (line in Coconut source)
    @_coconut_tco  #1142 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1142 (line in Coconut source)
        return _coconut_tail_call_of(_number)(_Fraction(T.cast(Fixed, self)))  #1142 (line in Coconut source)


    @classmethod  #1144 (line in Coconut source)
    @_coconut_tco  #1145 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1145 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (cls, 0, False), (Right, 0, False)), v)  #1145 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1145 (line in Coconut source)

@instance(_Fraction)  #1148 (line in Coconut source)
class _RatioJSON():  #1149 (line in Coconut source)
    @_coconut_tco  #1150 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1150 (line in Coconut source)
        return _coconut_tail_call_of(object)(numerator=T.cast(_Fraction, self).numerator, denominator=T.cast(_Fraction, self).denominator)  #1151 (line in Coconut source)


    @staticmethod  #1153 (line in Coconut source)
    @_coconut_tco  #1154 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1154 (line in Coconut source)
        return _coconut_tail_call_of(withObject("Rational", lambda o: (_both)(field(o, "numerator", int), field(o, "denominator", int)), v).__bind__)(_ratio)  #1155 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1155 (line in Coconut source)

if TYPE_CHECKING:  #1160 (line in Coconut source)
    @_coconut_tco  #1160 (line in Coconut source)
    def _ratio(parts: (_coconut.typing.Tuple[int, int])) -> Either:  #1160 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1160 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(parts: (_coconut.typing.Tuple[int, int])) -> None:  #1160 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #1160 (line in Coconut source)
            pass  #1160 (line in Coconut source)
        else:  #1160 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1160 (line in Coconut source)

else:  #1160 (line in Coconut source)
    @_coconut_tco  #1160 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[int, int])', "return": 'Either'})  #1161 (line in Coconut source)
    def _ratio(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1160 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #1160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1160 (line in Coconut source)

        if TYPE_CHECKING:  #1160 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1160 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1160 (line in Coconut source)
        if not _coconut_match_check_7:  #1162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1162 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[0]  #1162 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_120, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_120, _coconut.list) or _coconut.isinstance(_coconut_match_temp_120, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_120) == 2) and (_coconut_match_temp_120[1] == 0):  #1162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1162 (line in Coconut source)
                        _coconut_match_check_7 = True  #1162 (line in Coconut source)
            if _coconut_match_check_7:  #1162 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_120, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_120, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_120, _coconut.str_like_types)):  #1162 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1162 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Ratio has zero denominator")  #1162 (line in Coconut source)

        if not _coconut_match_check_7:  #1163 (line in Coconut source)
            if TYPE_CHECKING:  #1163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1163 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #1163 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #1163 (line in Coconut source)
                n = _coconut_sentinel  #1163 (line in Coconut source)
                d = _coconut_sentinel  #1163 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1163 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0]  #1163 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_121, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_121, _coconut.list) or _coconut.isinstance(_coconut_match_temp_121, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_121) == 2):  #1163 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_121[0]  #1163 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_121[1]  #1163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1163 (line in Coconut source)
                        _coconut_match_check_7 = True  #1163 (line in Coconut source)
            if _coconut_match_check_7:  #1163 (line in Coconut source)
                n = _coconut_match_set_name_n  #1163 (line in Coconut source)
                d = _coconut_match_set_name_d  #1163 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_121, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_121, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_121, _coconut.str_like_types)):  #1163 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1163 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(n, d))  #1163 (line in Coconut source)



        if _coconut_match_check_7 is False:  #1160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ratio:', _coconut_match_args)  #1160 (line in Coconut source)




@instance(NonEmpty)  #1166 (line in Coconut source)
class _NonEmptyJSON():  #1167 (line in Coconut source)
    @_coconut_tco  # type: ignore  #1168 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1168 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)([self.head, *self.tail])  # type: ignore  #1168 (line in Coconut source)


    @staticmethod  #1170 (line in Coconut source)
    @_coconut_tco  #1171 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1171 (line in Coconut source)
        return _coconut_tail_call_of(_parse(T.List[tp], v).__bind__)(_nonempty)  #1171 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1171 (line in Coconut source)

if TYPE_CHECKING:  #1174 (line in Coconut source)
    @_coconut_tco  #1174 (line in Coconut source)
    def _nonempty(xs: T.List[T.Any]) -> Either:  #1174 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1174 (line in Coconut source)
else:  #1174 (line in Coconut source)
    @_coconut_tco  #1174 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Either'})  #1175 (line in Coconut source)
    def _nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1174 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #1174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1174 (line in Coconut source)

        if TYPE_CHECKING:  #1174 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1174 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1174 (line in Coconut source)
        if not _coconut_match_check_8:  #1176 (line in Coconut source)
            if TYPE_CHECKING:  #1176 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1176 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #1176 (line in Coconut source)
                x = _coconut_sentinel  #1176 (line in Coconut source)
                xs = _coconut_sentinel  #1176 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1176 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0]  #1176 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list) or _coconut.isinstance(_coconut_match_temp_122, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_122) >= 1):  #1176 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_122[0]  #1176 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut.list(_coconut_match_temp_122[1:])  #1176 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_123  #1176 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1176 (line in Coconut source)
                        _coconut_match_check_8 = True  #1176 (line in Coconut source)
            if _coconut_match_check_8:  #1176 (line in Coconut source)
                x = _coconut_match_set_name_x  #1176 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1176 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_122, _coconut.str_like_types)):  #1176 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _nonempty:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1176 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NonEmpty(x, xs))  #1176 (line in Coconut source)

        if not _coconut_match_check_8:  #1177 (line in Coconut source)
            if TYPE_CHECKING:  #1177 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1177 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1177 (line in Coconut source)
                if not _coconut_match_kwargs:  #1177 (line in Coconut source)
                    _coconut_match_check_8 = True  #1177 (line in Coconut source)
            if _coconut_match_check_8:  #1177 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing NonEmpty failed, unexpected empty list")  #1177 (line in Coconut source)



        if _coconut_match_check_8 is False:  #1174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonempty:', _coconut_match_args)  #1174 (line in Coconut source)




@instance(Seq)  #1180 (line in Coconut source)
class _SeqJSON():  #1181 (line in Coconut source)
    @_coconut_tco  #1182 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1182 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(T.cast(T.Any, self)))  #1182 (line in Coconut source)


    @staticmethod  #1184 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1185 (line in Coconut source)
        return (fmap)(lambda xs: Seq(*xs), _parse(T.List[tp], v))  #1185 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1185 (line in Coconut source)

@instance(Node)  #1188 (line in Coconut source)
class _TreeJSON():  #1189 (line in Coconut source)
    """A Tree, as [its label, [its subtrees]]."""  #1190 (line in Coconut source)

    @_coconut_tco  # type: ignore  #1192 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1192 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)((self.rootLabel, self.subForest))  # type: ignore  #1192 (line in Coconut source)


    @staticmethod  #1194 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1195 (line in Coconut source)
        if TYPE_CHECKING:  #1196 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1196 (line in Coconut source)
        else:  #1196 (line in Coconut source)
            @_coconut_tco  #1196 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1196 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1196 (line in Coconut source)
                _coconut_match_check_9 = False  #1196 (line in Coconut source)
                if TYPE_CHECKING:  #1196 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_sentinel  #1196 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_sentinel  #1196 (line in Coconut source)
                    label = _coconut_sentinel  #1196 (line in Coconut source)
                    forest = _coconut_sentinel  #1196 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1196 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #1196 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1196 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1196 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1196 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_args[0]  #1196 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_124, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_124, _coconut.list) or _coconut.isinstance(_coconut_match_temp_124, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_124) == 2):  #1196 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_124[0]  #1196 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_124[1]  #1196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1196 (line in Coconut source)
                            _coconut_match_check_9 = True  #1196 (line in Coconut source)
                if _coconut_match_check_9:  #1196 (line in Coconut source)
                    label = _coconut_match_set_name_label  #1196 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #1196 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_124, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_124, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_124, _coconut.str_like_types)):  #1196 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_parse(T.Tuple[tp, T.List[Node[tp]]], v) |> fmap$(def ((label, forest)) => Node(label, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1196 (line in Coconut source)
                if _coconut_match_check_9 is False:  #1196 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_parse(T.Tuple[tp, T.List[Node[tp]]], v) |> fmap$(def ((label, forest)) => Node(label, forest))', _coconut_match_args)  #1196 (line in Coconut source)
                return _coconut_tail_call_of(Node)(label, forest)  #1196 (line in Coconut source)

        return (fmap)(((lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), _parse(T.Tuple[tp, T.List[Node[tp]]], v))  #1196 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1196 (line in Coconut source)

@instance(These_)  #1199 (line in Coconut source)
class _TheseJSON():  #1200 (line in Coconut source)
    """{"This": x}, {"That": y}, or both."""  #1201 (line in Coconut source)

    @_coconut_tco  #1203 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1203 (line in Coconut source)
        _coconut_case_match_to_6 = T.cast(These_[T.Any, T.Any], self)  #1204 (line in Coconut source)
        _coconut_case_match_check_6 = False  # type: _coconut.bool  #1205 (line in Coconut source)
        if TYPE_CHECKING:  #1205 (line in Coconut source)
            _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1205 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1205 (line in Coconut source)
            x = _coconut_sentinel  #1205 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, This):  #1205 (line in Coconut source)
            _coconut_match_temp_125 = _coconut_match_fields(_coconut_case_match_to_6, This, 'This', 1)  #1205 (line in Coconut source)
            if _coconut_match_temp_125 is not None:  #1205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_125[0]  #1205 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1205 (line in Coconut source)
        if _coconut_case_match_check_6:  #1205 (line in Coconut source)
            x = _coconut_match_set_name_x  #1205 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1205 (line in Coconut source)
            return _coconut_tail_call_of(object)(This=x)  #1205 (line in Coconut source)
        if _coconut_case_match_check_6 is False:  #1206 (line in Coconut source)
            if TYPE_CHECKING:  #1206 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1206 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1206 (line in Coconut source)
                y = _coconut_sentinel  #1206 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, That):  #1206 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_fields(_coconut_case_match_to_6, That, 'That', 1)  #1206 (line in Coconut source)
                if _coconut_match_temp_126 is not None:  #1206 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_126[0]  #1206 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #1206 (line in Coconut source)
            if _coconut_case_match_check_6:  #1206 (line in Coconut source)
                y = _coconut_match_set_name_y  #1206 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #1206 (line in Coconut source)
                return _coconut_tail_call_of(object)(That=y)  #1206 (line in Coconut source)
        if _coconut_case_match_check_6 is False:  #1207 (line in Coconut source)
            if TYPE_CHECKING:  #1207 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1207 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1207 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1207 (line in Coconut source)
                x = _coconut_sentinel  #1207 (line in Coconut source)
                y = _coconut_sentinel  #1207 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, These):  #1207 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_fields(_coconut_case_match_to_6, These, 'These', 2)  #1207 (line in Coconut source)
                if _coconut_match_temp_127 is not None:  #1207 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_127[0]  #1207 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_127[1]  #1207 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #1207 (line in Coconut source)
            if _coconut_case_match_check_6:  #1207 (line in Coconut source)
                x = _coconut_match_set_name_x  #1207 (line in Coconut source)
                y = _coconut_match_set_name_y  #1207 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #1207 (line in Coconut source)
                return _coconut_tail_call_of(object)(This=x, That=y)  #1207 (line in Coconut source)

        if _coconut_case_match_check_6 is False:  #1204 (line in Coconut source)
            if TYPE_CHECKING:  #1204 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1204 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_6, This) or _coconut.isinstance(_coconut_case_match_to_6, That) or _coconut.isinstance(_coconut_case_match_to_6, These):  #1204 (line in Coconut source)
                    _coconut.match_already_handled()  #1204 (line in Coconut source)
                else:  #1204 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_6)  #1204 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_6)  #1204 (line in Coconut source)

        raise _coconut_MatchError('match T.cast(These_[T.Any, T.Any], self):', _coconut_case_match_to_6)  #1204 (line in Coconut source)


    @staticmethod  #1209 (line in Coconut source)
    @_coconut_tco  #1210 (line in Coconut source)
    def __parseJSON__(v: Value, a: T.Any=T.Any, b: T.Any=T.Any) -> Either:  #1210 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("These", _coconut_partial(_parse_these, a, b), v)  #1211 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1211 (line in Coconut source)

@_coconut_tco  #1214 (line in Coconut source)
def _parse_these(a: T.Any, b: T.Any, obj: T.Mapping[str, Value]) -> Either:  #1214 (line in Coconut source)
    _coconut_case_match_to_7 = (set(obj), field(obj, "This", a), field(obj, "That", b))  #1215 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #1216 (line in Coconut source)
    if TYPE_CHECKING:  #1216 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1216 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1216 (line in Coconut source)
        x = _coconut_sentinel  #1216 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_7) == 3) and (_coconut.isinstance(_coconut_case_match_to_7[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_7[0]) == 1) and ("This" in _coconut_case_match_to_7[0]):  #1216 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_7[1]  #1216 (line in Coconut source)
        _coconut_case_match_check_7 = True  #1216 (line in Coconut source)
    if _coconut_case_match_check_7:  #1216 (line in Coconut source)
        x = _coconut_match_set_name_x  #1216 (line in Coconut source)
    if _coconut_case_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_7, _coconut.str_like_types)):  #1216 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", *()}, x, _) = x |> fmap$(This)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1216 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #1216 (line in Coconut source)
        return (fmap)(This, x)  #1216 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #1217 (line in Coconut source)
        if not TYPE_CHECKING:  #1217 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_7) if (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence)) else -1  #1217 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1217 (line in Coconut source)
            if TYPE_CHECKING:  #1217 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1217 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1217 (line in Coconut source)
                y = _coconut_sentinel  #1217 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_7) == 3) and (_coconut.isinstance(_coconut_case_match_to_7[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_7[0]) == 1) and ("That" in _coconut_case_match_to_7[0]):  #1217 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_7[2]  #1217 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1217 (line in Coconut source)
            if _coconut_case_match_check_7:  #1217 (line in Coconut source)
                y = _coconut_match_set_name_y  #1217 (line in Coconut source)
            if _coconut_case_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_7, _coconut.str_like_types)):  #1217 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"That", *()}, _, y) = y |> fmap$(That)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1217 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1217 (line in Coconut source)
            return (fmap)(That, y)  #1217 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #1218 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1218 (line in Coconut source)
            if TYPE_CHECKING:  #1218 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1218 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1218 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1218 (line in Coconut source)
                x = _coconut_sentinel  #1218 (line in Coconut source)
                y = _coconut_sentinel  #1218 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_7) == 3) and (_coconut.isinstance(_coconut_case_match_to_7[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_7[0]) == 2) and ("This" in _coconut_case_match_to_7[0]) and ("That" in _coconut_case_match_to_7[0]):  #1218 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_7[1]  #1218 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_7[2]  #1218 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1218 (line in Coconut source)
            if _coconut_case_match_check_7:  #1218 (line in Coconut source)
                x = _coconut_match_set_name_x  #1218 (line in Coconut source)
                y = _coconut_match_set_name_y  #1218 (line in Coconut source)
            if _coconut_case_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_7, _coconut.str_like_types)):  #1218 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1218 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1218 (line in Coconut source)
            if TYPE_CHECKING:  #1219 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1219 (line in Coconut source)
            else:  #1219 (line in Coconut source)
                @_coconut_tco  #1219 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1219 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1219 (line in Coconut source)
                    _coconut_match_check_10 = False  #1219 (line in Coconut source)
                    if TYPE_CHECKING:  #1219 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #1219 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #1219 (line in Coconut source)
                        x = _coconut_sentinel  #1219 (line in Coconut source)
                        y = _coconut_sentinel  #1219 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1219 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1219 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #1219 (line in Coconut source)
                        _coconut_match_temp_128 = _coconut_match_args[0]  #1219 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_128, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_128, _coconut.list) or _coconut.isinstance(_coconut_match_temp_128, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_128) == 2):  #1219 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_128[0]  #1219 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_128[1]  #1219 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1219 (line in Coconut source)
                                _coconut_match_check_10 = True  #1219 (line in Coconut source)
                    if _coconut_match_check_10:  #1219 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1219 (line in Coconut source)
                        y = _coconut_match_set_name_y  #1219 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_128, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_128, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_128, _coconut.str_like_types)):  #1219 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1219 (line in Coconut source)
                    if _coconut_match_check_10 is False:  #1219 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))', _coconut_match_args)  #1219 (line in Coconut source)
                    return _coconut_tail_call_of(These)(x, y)  #1219 (line in Coconut source)

            return (fmap)(((lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (_both)(x, y))  #1218 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing These failed, expected 'This' or 'That' or both")  #1219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_these)  #1214 (line in Coconut source)


def _parse_version(text: str) -> Maybe[Version]:  #1222 (line in Coconut source)
    return (nothing if (__coconut_none_coalesce_4__ := next((Just(version) for version, rest in readP_to_S(parseVersion, text) if not rest), None)) is None else __coconut_none_coalesce_4__)  #1223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_version)  #1222 (line in Coconut source)


@instance(Version)  #1226 (line in Coconut source)
class _VersionJSON():  #1227 (line in Coconut source)
    @_coconut_tco  #1228 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1228 (line in Coconut source)
        return _coconut_tail_call_of(showVersion)(T.cast(Version, self))  #1228 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1230 (line in Coconut source)
        return String(showVersion(T.cast(Version, self)))  #1230 (line in Coconut source)


    @staticmethod  #1232 (line in Coconut source)
    @_coconut_tco  #1233 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1233 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("Version", _parse_version, text)  #1233 (line in Coconut source)


    @staticmethod  #1235 (line in Coconut source)
    @_coconut_tco  #1236 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1236 (line in Coconut source)
        return _coconut_tail_call_of(withText)("Version", _coconut_partial(fromJSONKey, Version), v)  #1236 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1236 (line in Coconut source)

__all__ = ["Value", "Object", "Array", "String", "Number", "Bool", "Null", "object", "pair", "emptyObject", "emptyArray", "toJSON", "encode", "encodePretty", "Result", "Error", "Success", "fromJSON", "parseJSON", "eitherDecode", "eitherDecodeStrict", "decode", "decodeStrict", "parseEither", "parseMaybe", "withObject", "withArray", "withText", "withScientific", "withBool", "field", "fieldMaybe", "_coconut_op_U2e_U21_U3d", "pairOmit", "explicitToField", "isEmptyArray", "SumEncoding", "TaggedObject", "UntaggedValue", "ObjectWithSingleField", "TwoElemArray", "defaultTaggedObject", "Options", "defaultOptions", "camelTo2", "omitField", "genericToJSON", "toJSONKey", "fromJSONKey", "genericParseJSON", "omittedField", "deriveJSON", "decodeStrictText", "eitherDecodeStrictText", "decode_", "eitherDecode_", "decodeStrict_", "eitherDecodeStrict_", "AesonException", "throwDecode", "throwDecodeStrict", "throwDecodeStrictText", "encodeFile", "decodeFileStrict", "eitherDecodeFileStrict", "decodeFileStrict_", "eitherDecodeFileStrict_", "withEmbeddedJSON", "typeMismatch", "unexpected", "parseFail", "modifyFailure", "prependFailure", "JSONPathElement", "Key", "Index", "withPath", "_coconut_op_U3c_U3f_U3e", "formatRelativePath", "formatPath", "formatError", "explicitParseField", "explicitParseFieldMaybe", "explicitParseFieldMaybe_", "fieldMaybe_", "fieldOmit", "parseField", "parseFieldMaybe", "parseFieldMaybe_", "parseFieldOmit", "parseIndexedJSON", "listParser"]  #1239 (line in Coconut source)
