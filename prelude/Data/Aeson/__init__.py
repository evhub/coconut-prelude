#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x46805c48

# Compiled with Coconut version 3.4.0-post_dev17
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
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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
from prelude.base.types import maybe  #57 (line in Coconut source)
from prelude.util import _union_of as _variant_base  #58 (line in Coconut source)
from prelude.util import _union_variants as _cases  #58 (line in Coconut source)
from prelude.util import type_parts  #58 (line in Coconut source)
from prelude.util import field_types  #58 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #59 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #60 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #61 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #62 (line in Coconut source)
from prelude.Data.Scientific import Generic  #62 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #62 (line in Coconut source)
from prelude.Data.Scientific import isInteger  #62 (line in Coconut source)
from prelude.Data.Scientific import _as_scientific  #62 (line in Coconut source)
from prelude.Data.Scientific import _from_text  #62 (line in Coconut source)
from prelude.Data.Scientific import _simplest  #62 (line in Coconut source)
from prelude.Data.Scientific import _terminating  #62 (line in Coconut source)
from prelude.Data.Sequence import Seq  #72 (line in Coconut source)
from prelude.Data.These import These_  #73 (line in Coconut source)
from prelude.Data.These import This  #73 (line in Coconut source)
from prelude.Data.These import That  #73 (line in Coconut source)
from prelude.Data.These import These  #73 (line in Coconut source)
from prelude.Data.Time import Day  #74 (line in Coconut source)
from prelude.Data.Time import DayOfWeek  #74 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #74 (line in Coconut source)
from prelude.Data.Time import LocalTime  #74 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #74 (line in Coconut source)
from prelude.Data.Time import UTCTime  #74 (line in Coconut source)
from prelude.Data.Time import DiffTime  #74 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #74 (line in Coconut source)
from prelude.Data.Time import CalendarDiffDays  #74 (line in Coconut source)
from prelude.Data.Time import CalendarDiffTime  #74 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #74 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #74 (line in Coconut source)
from prelude.Data.Time import secondsToNominalDiffTime  #74 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #89 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #90 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #90 (line in Coconut source)
from prelude.Data.Tree import Node  #91 (line in Coconut source)
from prelude.Data.Version import Version  #92 (line in Coconut source)
from prelude.Data.Version import showVersion  #92 (line in Coconut source)
from prelude.Data.Version import parseVersion  #92 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #93 (line in Coconut source)


# Values:


class _coconut_union_Value(_coconut.union_base):  #99 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int, a
    --  float, or (if a float would change or lose any of its digits) a Scientific
    """  #104 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Object], _coconut.typing.Type[Array], _coconut.typing.Type[String], _coconut.typing.Type[Number], _coconut.typing.Type[Bool], _coconut.typing.Type[Null]], ...]]'  #99 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'String', 'Number', 'Bool', 'Null')  #99 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #99 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.typing.NamedTuple("Object", [("items", 'T.Mapping[str, T.Any]')]), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('items',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        items: T.Mapping[str, T.Any]  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #105 (line in Coconut source)
class Array(_coconut_union_Value, _coconut.typing.NamedTuple("Array", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('elems',)  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        elems: T.Tuple[T.Any, ...]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elems',))  #106 (line in Coconut source)
class String(_coconut_union_Value, _coconut.typing.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('text',)  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        text: str  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #107 (line in Coconut source)
class Number(_coconut_union_Value, _coconut.typing.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float, Scientific]')]), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('n',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        n: _coconut.typing.Union[int, float, Scientific]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #108 (line in Coconut source)
class Bool(_coconut_union_Value, _coconut.typing.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('b',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        b: bool  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b',))  #109 (line in Coconut source)
class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ()  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)



if TYPE_CHECKING:  #99 (line in Coconut source)
    Value = Object | Array | String | Number | Bool | Null  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, String, Number, Bool, Null)  #99 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #99 (line in Coconut source)
    Value = _coconut_union_Value  #99 (line in Coconut source)

def _value_type_name(v: T.Any) -> str:  #113 (line in Coconut source)
    return type(v).__name__ if (isinstance)(v, Value) else "a non-Value"  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #113 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #116 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #121 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(kwargs.items())  #123 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #116 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #126 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #129 (line in Coconut source)
    return (key, toJSON(value))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #126 (line in Coconut source)


def pairOmit(key: str, value: T.Any) -> T.List[(_coconut.typing.Tuple[str, Value])]:  #133 (line in Coconut source)
    """
    (.?=) :: ToJSON v => Key -> v -> [Pair]
    -- no pairs at all if value is Nothing (or None), otherwise one:
    --  object([pair("a", 1), *pairOmit("b", b)])
    """  #138 (line in Coconut source)
    return [] if omitField(value) else [pair(key, value),]  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairOmit)  #133 (line in Coconut source)


def explicitToField(encoder: _coconut.typing.Callable[[T.Any], Value], key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #142 (line in Coconut source)
    """
    explicitToField :: (v -> Value) -> Key -> v -> Pair
    """  #145 (line in Coconut source)
    return (key, encoder(value))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitToField)  #142 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)
emptyArray: Value = Array(())  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


def isEmptyArray(v: Value) -> bool:  #153 (line in Coconut source)
    """
    isEmptyArray :: Value -> Bool
    """  #156 (line in Coconut source)
    return v == emptyArray  #157 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyArray)  #153 (line in Coconut source)


class _coconut_union_SumEncoding(_coconut.union_base):  #163 (line in Coconut source)
    """
    data SumEncoding
        = TaggedObject {tagFieldName :: String, contentsFieldName :: String}
        | UntaggedValue | ObjectWithSingleField | TwoElemArray
    -- how to write which variant of a union a value is: in a field beside
    --  the variant's own, not at all, as {name: fields}, or as [name, fields]
    --  (the fields of a data type always have names, so contentsFieldName
    --  goes unused)
    """  #172 (line in Coconut source)
    __slots__ = ()  #163 (line in Coconut source)
    if TYPE_CHECKING:  #163 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TaggedObject], _coconut.typing.Type[UntaggedValue], _coconut.typing.Type[ObjectWithSingleField], _coconut.typing.Type[TwoElemArray]], ...]]'  #163 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SumEncoding]]'  #163 (line in Coconut source)
    else:  #163 (line in Coconut source)
        _coconut_union_variants = ('TaggedObject', 'UntaggedValue', 'ObjectWithSingleField', 'TwoElemArray')  #163 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SumEncoding'))(_coconut_union_SumEncoding)  #163 (line in Coconut source)
class TaggedObject(_coconut_union_SumEncoding, _coconut.typing.NamedTuple("TaggedObject", [("tagFieldName", 'str'), ("contentsFieldName", 'str')]), _coconut.union_variant):  #173 (line in Coconut source)
    __slots__ = ()  #173 (line in Coconut source)
    _coconut_is_data = True  #173 (line in Coconut source)
    __match_args__ = ('tagFieldName', 'contentsFieldName')  #173 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #173 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #173 (line in Coconut source)
    def __eq__(self, other):  #173 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #173 (line in Coconut source)
    def __hash__(self):  #173 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        tagFieldName: str  #173 (line in Coconut source)
        contentsFieldName: str  #173 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #173 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #173 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #173 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #173 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #173 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tagFieldName, contentsFieldName,) = _coconut.data_field_getters(2)  #173 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #173 (line in Coconut source)
    def __new__(cls, tagFieldName: str="tag", contentsFieldName: str="contents"):  #173 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tagFieldName, contentsFieldName))  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #173 (line in Coconut source)
        _field_defaults = {"tagFieldName": __new__.__defaults__[0], "contentsFieldName": __new__.__defaults__[1]}  #173 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tagFieldName', 'contentsFieldName'))  #173 (line in Coconut source)
class UntaggedValue(_coconut_union_SumEncoding, _coconut.collections.namedtuple("UntaggedValue", ()), _coconut.union_variant):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ()  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)

class ObjectWithSingleField(_coconut_union_SumEncoding, _coconut.collections.namedtuple("ObjectWithSingleField", ()), _coconut.union_variant):  #175 (line in Coconut source)
    __slots__ = ()  #175 (line in Coconut source)
    _coconut_is_data = True  #175 (line in Coconut source)
    __match_args__ = ()  #175 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #175 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #175 (line in Coconut source)
    def __eq__(self, other):  #175 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #175 (line in Coconut source)
    def __hash__(self):  #175 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #175 (line in Coconut source)
    if not TYPE_CHECKING:  #175 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #175 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #175 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #175 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #175 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #175 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #175 (line in Coconut source)

class TwoElemArray(_coconut_union_SumEncoding, _coconut.collections.namedtuple("TwoElemArray", ()), _coconut.union_variant):  #176 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ()  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)



#: defaultTaggedObject :: SumEncoding
if TYPE_CHECKING:  #163 (line in Coconut source)
    SumEncoding = TaggedObject | UntaggedValue | ObjectWithSingleField | TwoElemArray  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    _coconut_union_SumEncoding.__union_variants__ = (TaggedObject, UntaggedValue, ObjectWithSingleField, TwoElemArray)  #163 (line in Coconut source)
    _coconut_union_SumEncoding.__union__ = _coconut_union_SumEncoding  #163 (line in Coconut source)
    SumEncoding = _coconut_union_SumEncoding  #163 (line in Coconut source)

defaultTaggedObject: SumEncoding = TaggedObject("tag", "contents")  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)


class Options(_coconut.typing.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]'), ("constructorTagModifier", '_coconut.typing.Callable[[str], str]'), ("allNullaryToStringTag", 'bool'), ("omitNothingFields", 'bool'), ("allowOmittedFields", 'bool'), ("sumEncoding", 'SumEncoding'), ("unwrapUnaryRecords", 'bool'), ("tagSingleConstructors", 'bool'), ("rejectUnknownFields", 'bool')])):  #183 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String, ...}
    -- how a data type converts to and from JSON, with aeson's fields:
    --  change defaultOptions with _replace
    """  #198 (line in Coconut source)


#: defaultOptions :: Options
    __slots__ = ()  #183 (line in Coconut source)
    _coconut_is_data = True  #183 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields')  #183 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #183 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #183 (line in Coconut source)
    def __eq__(self, other):  #183 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #183 (line in Coconut source)
    def __hash__(self):  #183 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #183 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]  #183 (line in Coconut source)
        allNullaryToStringTag: bool  #183 (line in Coconut source)
        omitNothingFields: bool  #183 (line in Coconut source)
        allowOmittedFields: bool  #183 (line in Coconut source)
        sumEncoding: SumEncoding  #183 (line in Coconut source)
        unwrapUnaryRecords: bool  #183 (line in Coconut source)
        tagSingleConstructors: bool  #183 (line in Coconut source)
        rejectUnknownFields: bool  #183 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #183 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #183 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #183 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #183 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #183 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields,) = _coconut.data_field_getters(9)  #183 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #183 (line in Coconut source)
    def __new__(cls,  #183 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident,  #184 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]=ident,  #185 (line in Coconut source)
        allNullaryToStringTag: bool=True,  #186 (line in Coconut source)
        omitNothingFields: bool=False,  #187 (line in Coconut source)
        allowOmittedFields: bool=True,  #188 (line in Coconut source)
        sumEncoding: SumEncoding=defaultTaggedObject,  #189 (line in Coconut source)
        unwrapUnaryRecords: bool=False,  #190 (line in Coconut source)
        tagSingleConstructors: bool=False,  #191 (line in Coconut source)
        rejectUnknownFields: bool=False):  #192 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields))  #183 (line in Coconut source)
    if not TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #183 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0], "constructorTagModifier": __new__.__defaults__[1], "allNullaryToStringTag": __new__.__defaults__[2], "omitNothingFields": __new__.__defaults__[3], "allowOmittedFields": __new__.__defaults__[4], "sumEncoding": __new__.__defaults__[5], "unwrapUnaryRecords": __new__.__defaults__[6], "tagSingleConstructors": __new__.__defaults__[7], "rejectUnknownFields": __new__.__defaults__[8]}  #183 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields'))  #183 (line in Coconut source)

defaultOptions = Options()  #202 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def camelTo2(sep: str, name: str) -> str:  #205 (line in Coconut source)
    """
    camelTo2 :: Char -> String -> String
    -- camelTo2("_", "CamelAPICase") == "camel_api_case"
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(((_re.sub)(r"([a-z0-9])([A-Z])", r"\1{_coconut_format_0}\2".format(_coconut_format_0=(sep)),  #210 (line in Coconut source)
        (_re.sub)(r"([^\W_])([A-Z][a-z])", r"\1{_coconut_format_0}\2".format(_coconut_format_0=(sep)), name)))  #212 (line in Coconut source)
        .lower)()  #214 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(camelTo2)  #205 (line in Coconut source)


def _all_nullary(base: T.Any) -> bool:  #221 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #221 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def toJSON(x: T.Any) -> Value:  #225 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #225 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #228 (line in Coconut source)
    def toJSON(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #225 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #225 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #225 (line in Coconut source)
        while True:  #225 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #225 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

            if TYPE_CHECKING:  #225 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #225 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #225 (line in Coconut source)
            if not _coconut_match_check_0:  #230 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
                if TYPE_CHECKING:  #230 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #230 (line in Coconut source)
                    x = _coconut_sentinel  #230 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #230 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Value):  #230 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_0 = True  #230 (line in Coconut source)
                if _coconut_match_check_0:  #230 (line in Coconut source)
                    x = _coconut_match_set_name_x  #230 (line in Coconut source)

                    return x  #230 (line in Coconut source)

            if not _coconut_match_check_0:  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
                if TYPE_CHECKING:  #231 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #231 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #231 (line in Coconut source)
                    x = _coconut_sentinel  #231 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #231 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_0 = True  #231 (line in Coconut source)
                if _coconut_match_check_0:  #231 (line in Coconut source)
                    x = _coconut_match_set_name_x  #231 (line in Coconut source)
                    if (defines)(x, "__toJSON__"):  #231 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toJSON__"))()  #231 (line in Coconut source)
                    else:  #231 (line in Coconut source)
                        _coconut_match_check_0 = False  #231 (line in Coconut source)

            if not _coconut_match_check_0:  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #232 (line in Coconut source)
                if TYPE_CHECKING:  #232 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #232 (line in Coconut source)
                if _coconut_match_args_len == 1:  #232 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_0 = True  #232 (line in Coconut source)
                if _coconut_match_check_0:  #232 (line in Coconut source)

                    return Null()  #232 (line in Coconut source)

            if not _coconut_match_check_0:  #233 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
                if TYPE_CHECKING:  #233 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #233 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #233 (line in Coconut source)
                    x = _coconut_sentinel  #233 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #233 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, bool):  #233 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_0 = True  #233 (line in Coconut source)
                if _coconut_match_check_0:  #233 (line in Coconut source)
                    x = _coconut_match_set_name_x  #233 (line in Coconut source)

                    return Bool(x)  #233 (line in Coconut source)

            if not _coconut_match_check_0:  #234 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
                if TYPE_CHECKING:  #234 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #234 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #234 (line in Coconut source)
                    x = _coconut_sentinel  #234 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #234 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, (int, float)):  #234 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_0 = True  #234 (line in Coconut source)
                if _coconut_match_check_0:  #234 (line in Coconut source)
                    x = _coconut_match_set_name_x  #234 (line in Coconut source)

                    return Number(x)  #234 (line in Coconut source)

            if not _coconut_match_check_0:  #235 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
                if TYPE_CHECKING:  #235 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #235 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #235 (line in Coconut source)
                    x = _coconut_sentinel  #235 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #235 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, str):  #235 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_0 = True  #235 (line in Coconut source)
                if _coconut_match_check_0:  #235 (line in Coconut source)
                    x = _coconut_match_set_name_x  #235 (line in Coconut source)

                    return String(x)  #235 (line in Coconut source)

            if not _coconut_match_check_0:  #236 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
                if TYPE_CHECKING:  #236 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #236 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #236 (line in Coconut source)
                    y = _coconut_sentinel  #236 (line in Coconut source)
                if _coconut_match_args_len == 1:  #236 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #236 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Just):  #236 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  #236 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #236 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_6[0]  #236 (line in Coconut source)
                            if not _coconut_match_kwargs:  #236 (line in Coconut source)
                                _coconut_match_check_0 = True  #236 (line in Coconut source)
                if _coconut_match_check_0:  #236 (line in Coconut source)
                    y = _coconut_match_set_name_y  #236 (line in Coconut source)

                    try:  #236 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #236 (line in Coconut source)
                    except _coconut.NameError:  #236 (line in Coconut source)
                        _coconut_tre_check_0 = False  #236 (line in Coconut source)
                    if _coconut_tre_check_0:  #236 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #236 (line in Coconut source)
                        continue  #236 (line in Coconut source)
                    else:  #236 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(y)  #236 (line in Coconut source)


            if not _coconut_match_check_0:  #237 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #237 (line in Coconut source)
                if TYPE_CHECKING:  #237 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #237 (line in Coconut source)
                if _coconut_match_args_len == 1:  #237 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #237 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Nothing):  #237 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  #237 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #237 (line in Coconut source)
                            if not _coconut_match_kwargs:  #237 (line in Coconut source)
                                _coconut_match_check_0 = True  #237 (line in Coconut source)
                if _coconut_match_check_0:  #237 (line in Coconut source)

                    return Null()  #237 (line in Coconut source)

            if not _coconut_match_check_0:  #238 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #238 (line in Coconut source)
                if TYPE_CHECKING:  #238 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #238 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #238 (line in Coconut source)
                    l = _coconut_sentinel  #238 (line in Coconut source)
                if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #238 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Left):  #238 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Left, 'Left', 1)  #238 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #238 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_10[0]  #238 (line in Coconut source)
                            if not _coconut_match_kwargs:  #238 (line in Coconut source)
                                _coconut_match_check_0 = True  #238 (line in Coconut source)
                if _coconut_match_check_0:  #238 (line in Coconut source)
                    l = _coconut_match_set_name_l  #238 (line in Coconut source)

                    return Object(_coconut_frozendict({"Left": toJSON(l)}))  #238 (line in Coconut source)

            if not _coconut_match_check_0:  #239 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #239 (line in Coconut source)
                if TYPE_CHECKING:  #239 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #239 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #239 (line in Coconut source)
                    r = _coconut_sentinel  #239 (line in Coconut source)
                if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #239 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Right):  #239 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Right, 'Right', 1)  #239 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #239 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_12[0]  #239 (line in Coconut source)
                            if not _coconut_match_kwargs:  #239 (line in Coconut source)
                                _coconut_match_check_0 = True  #239 (line in Coconut source)
                if _coconut_match_check_0:  #239 (line in Coconut source)
                    r = _coconut_match_set_name_r  #239 (line in Coconut source)

                    return Object(_coconut_frozendict({"Right": toJSON(r)}))  #239 (line in Coconut source)

            if not _coconut_match_check_0:  #240 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
                if TYPE_CHECKING:  #240 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #240 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #240 (line in Coconut source)
                    x = _coconut_sentinel  #240 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #240 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, Wrapper):  #240 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_0 = True  #240 (line in Coconut source)
                if _coconut_match_check_0:  #240 (line in Coconut source)
                    x = _coconut_match_set_name_x  #240 (line in Coconut source)

                    try:  #240 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #240 (line in Coconut source)
                    except _coconut.NameError:  #240 (line in Coconut source)
                        _coconut_tre_check_0 = False  #240 (line in Coconut source)
                    if _coconut_tre_check_0:  #240 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #240 (line in Coconut source)
                        continue  #240 (line in Coconut source)
                    else:  #240 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(x.unwrap())  #240 (line in Coconut source)


            if not _coconut_match_check_0:  #241 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #241 (line in Coconut source)
                if TYPE_CHECKING:  #241 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #241 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #241 (line in Coconut source)
                    x = _coconut_sentinel  #241 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #241 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_14  #241 (line in Coconut source)
                    if not _coconut_match_kwargs:  #241 (line in Coconut source)
                        _coconut_match_check_0 = True  #241 (line in Coconut source)
                if _coconut_match_check_0:  #241 (line in Coconut source)
                    x = _coconut_match_set_name_x  #241 (line in Coconut source)
                    if (hasattr)(x, "_fields"):  #241 (line in Coconut source)

                        return _coconut_tail_call_of(genericToJSON)(defaultOptions, x)  #241 (line in Coconut source)
                    else:  #241 (line in Coconut source)
                        _coconut_match_check_0 = False  #241 (line in Coconut source)

            if not _coconut_match_check_0:  #242 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #242 (line in Coconut source)
                if TYPE_CHECKING:  #242 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #242 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #242 (line in Coconut source)
                    x = _coconut_sentinel  #242 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #242 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, _abc.Mapping):  #242 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_0 = True  #242 (line in Coconut source)
                if _coconut_match_check_0:  #242 (line in Coconut source)
                    x = _coconut_match_set_name_x  #242 (line in Coconut source)

                    return _coconut_tail_call_of(_mapping_to_json)(x)  #242 (line in Coconut source)

            if not _coconut_match_check_0:  #243 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
                if TYPE_CHECKING:  #243 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #243 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #243 (line in Coconut source)
                    x = _coconut_sentinel  #243 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #243 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_16, (frozenset, set)):  #243 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_0 = True  #243 (line in Coconut source)
                if _coconut_match_check_0:  #243 (line in Coconut source)
                    x = _coconut_match_set_name_x  #243 (line in Coconut source)

                    return Array(tuple(map(toJSON, _sorted_if_possible(x))))  #243 (line in Coconut source)

            if not _coconut_match_check_0:  #244 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
                if TYPE_CHECKING:  #244 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #244 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #244 (line in Coconut source)
                    x = _coconut_sentinel  #244 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #244 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_17, _abc.Iterable):  #244 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_0 = True  #244 (line in Coconut source)
                if _coconut_match_check_0:  #244 (line in Coconut source)
                    x = _coconut_match_set_name_x  #244 (line in Coconut source)
                    if not (isinstance)(x, (bytes, bytearray)):  #244 (line in Coconut source)

                        return Array(tuple(map(toJSON, x)))  #244 (line in Coconut source)
                    else:  #244 (line in Coconut source)
                        _coconut_match_check_0 = False  #244 (line in Coconut source)

            if not _coconut_match_check_0:  #245 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #245 (line in Coconut source)
                if TYPE_CHECKING:  #245 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #245 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #245 (line in Coconut source)
                    x = _coconut_sentinel  #245 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #245 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18  #245 (line in Coconut source)
                    if not _coconut_match_kwargs:  #245 (line in Coconut source)
                        _coconut_match_check_0 = True  #245 (line in Coconut source)
                if _coconut_match_check_0:  #245 (line in Coconut source)
                    x = _coconut_match_set_name_x  #245 (line in Coconut source)

                    raise TypeError("no ToJSON instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #246 (line in Coconut source)



            if _coconut_match_check_0 is False:  #225 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON:', _coconut_match_args)  #225 (line in Coconut source)
            return None  #225 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #225 (line in Coconut source)



def omitField(x: T.Any) -> bool:  #249 (line in Coconut source)
    """
    omitField :: ToJSON a => a -> Bool
    -- whether omitNothingFields and pairOmit leave x out
    """  #253 (line in Coconut source)
    return x is None or (isinstance)(x, Nothing)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omitField)  #249 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #257 (line in Coconut source)
    return sorted(xs) if all(((isinstance)(x, (int, float, str, Scientific)) for x in xs)) else list(xs)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #257 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def genericToJSON(opts: Options, x: T.Any) -> Value:  #261 (line in Coconut source)
    """
    genericToJSON :: (Generic a, GToJSON (Rep a)) => Options -> a -> Value
    -- the Value for a data type (or a variant of a union), as opts say
    """  #265 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #267 (line in Coconut source)
    _coconut_where_name_0 = opts.constructorTagModifier(type(x).__name__)  #268 (line in Coconut source)


    if _coconut_where_base_0 is not None or opts.tagSingleConstructors:  #266 (line in Coconut source)
        return _coconut_tail_call_of(_encode_variant)(opts, _coconut_where_name_0, x)  #266 (line in Coconut source)
    return _coconut_tail_call_of(_encode_fields)(opts, x)  #266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToJSON)  #261 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _encode_fields(opts: Options, x: T.Any) -> Value:  #271 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(x._fields) == 1 and _variant_base(type(x)) is None:  #273 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(getattr(x, x._fields[0]))  #272 (line in Coconut source)
    return Object(  #274 (line in Coconut source)
                _coconut_frozendict({opts.fieldLabelModifier(name): toJSON(getattr(x, name)) for name in x._fields  #276 (line in Coconut source)
                if not (opts.omitNothingFields and omitField(getattr(x, name)))}))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_fields)  #271 (line in Coconut source)


def _encode_variant(opts: Options, name: str, x: T.Any) -> Value:  #283 (line in Coconut source)
    if opts.allNullaryToStringTag and _all_nullary((type(x) if (__coconut_none_coalesce_0__ := _variant_base(type(x))) is None else __coconut_none_coalesce_0__)) and not x._fields:  #284 (line in Coconut source)
        return String(name)  #285 (line in Coconut source)
    fields = _encode_fields(opts, x)  #286 (line in Coconut source)
    _coconut_case_match_to_0 = opts.sumEncoding  #287 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #288 (line in Coconut source)
    if TYPE_CHECKING:  #288 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #288 (line in Coconut source)
        _coconut_match_set_name_tag = _coconut_sentinel  #288 (line in Coconut source)
        tag = _coconut_sentinel  #288 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, TaggedObject):  #288 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is TaggedObject and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, TaggedObject, 'TaggedObject', 2)  #288 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #288 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_match_temp_19[0]  #288 (line in Coconut source)
            _coconut_case_match_check_0 = True  #288 (line in Coconut source)
    if _coconut_case_match_check_0:  #288 (line in Coconut source)
        tag = _coconut_match_set_name_tag  #288 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #288 (line in Coconut source)
        return Object(_coconut_frozendict({tag: String(name)}) | T.cast(T.Any, fields).items)  #288 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #289 (line in Coconut source)
        if TYPE_CHECKING:  #289 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #289 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, UntaggedValue):  #289 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is UntaggedValue and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, UntaggedValue, 'UntaggedValue', 0)  #289 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #289 (line in Coconut source)
                _coconut_case_match_check_0 = True  #289 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #289 (line in Coconut source)
            return fields if x._fields else String(name)  #289 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #290 (line in Coconut source)
        if TYPE_CHECKING:  #290 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #290 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, ObjectWithSingleField):  #290 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is ObjectWithSingleField and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #290 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #290 (line in Coconut source)
                _coconut_case_match_check_0 = True  #290 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #290 (line in Coconut source)
            return Object(_coconut_frozendict({name: fields if x._fields else emptyArray}))  #290 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #291 (line in Coconut source)
        if TYPE_CHECKING:  #291 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #291 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, TwoElemArray):  #291 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is TwoElemArray and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, TwoElemArray, 'TwoElemArray', 0)  #291 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #291 (line in Coconut source)
                _coconut_case_match_check_0 = True  #291 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #291 (line in Coconut source)
            return Array((String(name), fields if x._fields else emptyArray))  #291 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #287 (line in Coconut source)
        if TYPE_CHECKING:  #287 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #287 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, TaggedObject) or _coconut.isinstance(_coconut_case_match_to_0, UntaggedValue) or _coconut.isinstance(_coconut_case_match_to_0, ObjectWithSingleField) or _coconut.isinstance(_coconut_case_match_to_0, TwoElemArray):  #287 (line in Coconut source)
                _coconut.match_already_handled()  #287 (line in Coconut source)
            else:  #287 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #287 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #287 (line in Coconut source)

    raise _coconut_MatchError('return match opts.sumEncoding:', _coconut_case_match_to_0)  #287 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_variant)  #283 (line in Coconut source)


if TYPE_CHECKING:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    def toJSONKey(x: T.Any) -> Maybe[str]:  #294 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #294 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #294 (line in Coconut source)
else:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Maybe[str]'})  #301 (line in Coconut source)
    def toJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #294 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #294 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #294 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #294 (line in Coconut source)
        while True:  #294 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #294 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #294 (line in Coconut source)

            if TYPE_CHECKING:  #294 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #294 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #294 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #294 (line in Coconut source)
            if not _coconut_match_check_1:  #303 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
                if TYPE_CHECKING:  #303 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #303 (line in Coconut source)
                    x = _coconut_sentinel  #303 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #303 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_23  #303 (line in Coconut source)
                    if not _coconut_match_kwargs:  #303 (line in Coconut source)
                        _coconut_match_check_1 = True  #303 (line in Coconut source)
                if _coconut_match_check_1:  #303 (line in Coconut source)
                    x = _coconut_match_set_name_x  #303 (line in Coconut source)
                    if (defines)(x, "__toJSONKey__"):  #303 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(method(x, "__toJSONKey__")())  #303 (line in Coconut source)
                    else:  #303 (line in Coconut source)
                        _coconut_match_check_1 = False  #303 (line in Coconut source)

            if not _coconut_match_check_1:  #304 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
                if TYPE_CHECKING:  #304 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #304 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #304 (line in Coconut source)
                    x = _coconut_sentinel  #304 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #304 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_24, str):  #304 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #304 (line in Coconut source)
                            _coconut_match_check_1 = True  #304 (line in Coconut source)
                if _coconut_match_check_1:  #304 (line in Coconut source)
                    x = _coconut_match_set_name_x  #304 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #304 (line in Coconut source)

            if not _coconut_match_check_1:  #305 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
                if TYPE_CHECKING:  #305 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #305 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #305 (line in Coconut source)
                    x = _coconut_sentinel  #305 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #305 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, bool):  #305 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_1 = True  #305 (line in Coconut source)
                if _coconut_match_check_1:  #305 (line in Coconut source)
                    x = _coconut_match_set_name_x  #305 (line in Coconut source)

                    return _coconut_tail_call_of(Just)("true" if x else "false")  #305 (line in Coconut source)

            if not _coconut_match_check_1:  #306 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #306 (line in Coconut source)
                if TYPE_CHECKING:  #306 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #306 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #306 (line in Coconut source)
                    x = _coconut_sentinel  #306 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #306 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_26, (int, float)):  #306 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_26  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_1 = True  #306 (line in Coconut source)
                if _coconut_match_check_1:  #306 (line in Coconut source)
                    x = _coconut_match_set_name_x  #306 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(repr(x))  #306 (line in Coconut source)

            if not _coconut_match_check_1:  #307 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #307 (line in Coconut source)
                if TYPE_CHECKING:  #307 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #307 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #307 (line in Coconut source)
                    x = _coconut_sentinel  #307 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #307 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_27, Wrapper):  #307 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_1 = True  #307 (line in Coconut source)
                if _coconut_match_check_1:  #307 (line in Coconut source)
                    x = _coconut_match_set_name_x  #307 (line in Coconut source)

                    try:  #307 (line in Coconut source)
                        _coconut_tre_check_0 = toJSONKey is _coconut_recursive_func_1  #307 (line in Coconut source)
                    except _coconut.NameError:  #307 (line in Coconut source)
                        _coconut_tre_check_0 = False  #307 (line in Coconut source)
                    if _coconut_tre_check_0:  #307 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x.unwrap())  #307 (line in Coconut source)
                        continue  #307 (line in Coconut source)
                    else:  #307 (line in Coconut source)
                        return _coconut_tail_call_of(toJSONKey)(x.unwrap())  #307 (line in Coconut source)


            if not _coconut_match_check_1:  #308 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
                if TYPE_CHECKING:  #308 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #308 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #308 (line in Coconut source)
                    x = _coconut_sentinel  #308 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #308 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #308 (line in Coconut source)
                    if not _coconut_match_kwargs:  #308 (line in Coconut source)
                        _coconut_match_check_1 = True  #308 (line in Coconut source)
                if _coconut_match_check_1:  #308 (line in Coconut source)
                    x = _coconut_match_set_name_x  #308 (line in Coconut source)
                    if _variant_base(type(x)) is not None and _all_nullary(_variant_base(type(x))):  #308 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(type(x).__name__)  #308 (line in Coconut source)
                    else:  #308 (line in Coconut source)
                        _coconut_match_check_1 = False  #308 (line in Coconut source)

            if not _coconut_match_check_1:  #309 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #309 (line in Coconut source)
                if TYPE_CHECKING:  #309 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #309 (line in Coconut source)
                if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                    if not _coconut_match_kwargs:  #309 (line in Coconut source)
                        _coconut_match_check_1 = True  #309 (line in Coconut source)
                if _coconut_match_check_1:  #309 (line in Coconut source)

                    return nothing  #309 (line in Coconut source)



            if _coconut_match_check_1 is False:  #294 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSONKey:', _coconut_match_args)  #294 (line in Coconut source)
            return None  #294 (line in Coconut source)

    _coconut_recursive_func_1 = toJSONKey  #294 (line in Coconut source)



def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #312 (line in Coconut source)
    _coconut_where_keys_0 = (  #317 (line in Coconut source)
        (tuple)(  #320 (line in Coconut source)
        (map)(toJSONKey,  #319 (line in Coconut source)
        m.keys())))  #318 (line in Coconut source)


    return (Object(_coconut_frozendict({T.cast(T.Any, k).x: toJSON(v) for k, v in zip(_coconut_where_keys_0, m.values())}))  #313 (line in Coconut source)
        if all(((isinstance)(k, Just) for k in _coconut_where_keys_0))  #314 (line in Coconut source)
        else Array(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items()))))  #315 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #312 (line in Coconut source)


def _python_number(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float]:  #324 (line in Coconut source)
    return float(n) if (isinstance)(n, Scientific) else n  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_number)  #324 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _plain(v: Value, number: _coconut.typing.Callable[[T.Any], T.Any]=_python_number) -> T.Any:  #327 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #328 (line in Coconut source)
    _coconut_case_match_to_1 = v  #329 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #330 (line in Coconut source)
    if TYPE_CHECKING:  #330 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #330 (line in Coconut source)
        _coconut_match_set_name_items = _coconut_sentinel  #330 (line in Coconut source)
        items = _coconut_sentinel  #330 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Object):  #330 (line in Coconut source)
        _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Object and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Object, 'Object', 1)  #330 (line in Coconut source)
        if _coconut_match_temp_29 is not None:  #330 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_29[0]  #330 (line in Coconut source)
            _coconut_case_match_check_1 = True  #330 (line in Coconut source)
    if _coconut_case_match_check_1:  #330 (line in Coconut source)
        items = _coconut_match_set_name_items  #330 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #330 (line in Coconut source)
        return {k: _plain(item, number) for k, item in items.items()}  #331 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #332 (line in Coconut source)
        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #332 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #332 (line in Coconut source)
            elems = _coconut_sentinel  #332 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Array):  #332 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Array and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Array, 'Array', 1)  #332 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #332 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_30[0]  #332 (line in Coconut source)
                _coconut_case_match_check_1 = True  #332 (line in Coconut source)
        if _coconut_case_match_check_1:  #332 (line in Coconut source)
            elems = _coconut_match_set_name_elems  #332 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #332 (line in Coconut source)
            return [_plain(e, number) for e in elems]  #333 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #334 (line in Coconut source)
        if TYPE_CHECKING:  #334 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #334 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #334 (line in Coconut source)
            text = _coconut_sentinel  #334 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, String):  #334 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is String and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, String, 'String', 1)  #334 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #334 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_31[0]  #334 (line in Coconut source)
                _coconut_case_match_check_1 = True  #334 (line in Coconut source)
        if _coconut_case_match_check_1:  #334 (line in Coconut source)
            text = _coconut_match_set_name_text  #334 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #334 (line in Coconut source)
            return text  #335 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #336 (line in Coconut source)
        if TYPE_CHECKING:  #336 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #336 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #336 (line in Coconut source)
            n = _coconut_sentinel  #336 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Number):  #336 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Number and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Number, 'Number', 1)  #336 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #336 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_32[0]  #336 (line in Coconut source)
                _coconut_case_match_check_1 = True  #336 (line in Coconut source)
        if _coconut_case_match_check_1:  #336 (line in Coconut source)
            n = _coconut_match_set_name_n  #336 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #336 (line in Coconut source)
            return _coconut_tail_call_of(number)(n)  #337 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #338 (line in Coconut source)
        if TYPE_CHECKING:  #338 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #338 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #338 (line in Coconut source)
            b = _coconut_sentinel  #338 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Bool):  #338 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is Bool and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, Bool, 'Bool', 1)  #338 (line in Coconut source)
            if _coconut_match_temp_33 is not None:  #338 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_33[0]  #338 (line in Coconut source)
                _coconut_case_match_check_1 = True  #338 (line in Coconut source)
        if _coconut_case_match_check_1:  #338 (line in Coconut source)
            b = _coconut_match_set_name_b  #338 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #338 (line in Coconut source)
            return b  #339 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #340 (line in Coconut source)
        return None  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #327 (line in Coconut source)


def _from_plain(x: T.Any) -> Value:  #344 (line in Coconut source)
    """The Value for json.loads's result."""  #345 (line in Coconut source)
    _coconut_case_match_to_2 = x  #346 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #347 (line in Coconut source)
    if TYPE_CHECKING:  #347 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #347 (line in Coconut source)
    if _coconut_case_match_to_2 is None:  #347 (line in Coconut source)
        _coconut_case_match_check_2 = True  #347 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #347 (line in Coconut source)
        return Null()  #348 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #349 (line in Coconut source)
        if TYPE_CHECKING:  #349 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #349 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_2, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_2, bool, 'bool', 0) is not None)):  #349 (line in Coconut source)
            _coconut_case_match_check_2 = True  #349 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #349 (line in Coconut source)
            return Bool(x)  #350 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #351 (line in Coconut source)
        if TYPE_CHECKING:  #351 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #351 (line in Coconut source)
        _coconut_case_match_check_2 = True  #351 (line in Coconut source)
        if _coconut_case_match_check_2:  #351 (line in Coconut source)
            _coconut_case_match_check_2 = False  #351 (line in Coconut source)
            if not _coconut_case_match_check_2:  #351 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_2, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_2, int, 'int', 0) is not None)):  #351 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #351 (line in Coconut source)

            if not _coconut_case_match_check_2:  #351 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_2, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_2, float, 'float', 0) is not None)):  #351 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #351 (line in Coconut source)

            if not _coconut_case_match_check_2:  #351 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Scientific):  #351 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_2, Scientific, 'Scientific', 2)  #351 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #351 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #351 (line in Coconut source)


        if _coconut_case_match_check_2 is True:  #351 (line in Coconut source)
            return Number(x)  #352 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #353 (line in Coconut source)
        if TYPE_CHECKING:  #353 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #353 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_2, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_2, str, 'str', 0) is not None)):  #353 (line in Coconut source)
            _coconut_case_match_check_2 = True  #353 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #353 (line in Coconut source)
            return String(x)  #354 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #355 (line in Coconut source)
        if TYPE_CHECKING:  #355 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #355 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_2, list)) and ((list is _coconut.list or _coconut_match_fields(_coconut_case_match_to_2, list, 'list', 0) is not None)):  #355 (line in Coconut source)
            _coconut_case_match_check_2 = True  #355 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #355 (line in Coconut source)
            return Array(tuple(map(_from_plain, x)))  #356 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #357 (line in Coconut source)
        return Object(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #344 (line in Coconut source)


class _NeedsAllDigits(Exception):  #361 (line in Coconut source)
    """Raised for a Value with a number that json.dumps would write as a different one."""  #362 (line in Coconut source)


if TYPE_CHECKING:  #365 (line in Coconut source)
    @_coconut_tco  #365 (line in Coconut source)
    def _plainest(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float, Scientific]:  #365 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #365 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #365 (line in Coconut source)
else:  #365 (line in Coconut source)
    @_coconut_tco  #365 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": '_coconut.typing.Union[int, float, Scientific]'})  #366 (line in Coconut source)
    def _plainest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #365 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #365 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #365 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #365 (line in Coconut source)

        if TYPE_CHECKING:  #365 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #365 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #365 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #365 (line in Coconut source)
        if not _coconut_match_check_2:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #368 (line in Coconut source)
            if TYPE_CHECKING:  #368 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #368 (line in Coconut source)
                n = _coconut_sentinel  #368 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #368 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_35  #368 (line in Coconut source)
                if not _coconut_match_kwargs:  #368 (line in Coconut source)
                    _coconut_match_check_2 = True  #368 (line in Coconut source)
            if _coconut_match_check_2:  #368 (line in Coconut source)
                n = _coconut_match_set_name_n  #368 (line in Coconut source)
                if not (isinstance)(n, Scientific):  #368 (line in Coconut source)
# (up to the exponent that aeson writes an integer out in full for)
                    return n  #368 (line in Coconut source)

                else:  #368 (line in Coconut source)
                    _coconut_match_check_2 = False  #368 (line in Coconut source)

        if not _coconut_match_check_2:  #370 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #370 (line in Coconut source)
            if TYPE_CHECKING:  #370 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #370 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #370 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #370 (line in Coconut source)
                n = _coconut_sentinel  #370 (line in Coconut source)
                e = _coconut_sentinel  #370 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #370 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Scientific):  #370 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_36  #370 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Scientific, 'Scientific', 2)  #370 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #370 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_37[1]  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_2 = True  #370 (line in Coconut source)
            if _coconut_match_check_2:  #370 (line in Coconut source)
                n = _coconut_match_set_name_n  #370 (line in Coconut source)
                e = _coconut_match_set_name_e  #370 (line in Coconut source)
                if e <= 1024 and isInteger(n):  #370 (line in Coconut source)

                    return int(n)  #370 (line in Coconut source)
                else:  #370 (line in Coconut source)
                    _coconut_match_check_2 = False  #370 (line in Coconut source)

        if not _coconut_match_check_2:  #371 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #371 (line in Coconut source)
            if TYPE_CHECKING:  #371 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #371 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #371 (line in Coconut source)
                n = _coconut_sentinel  #371 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #371 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #371 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_38  #371 (line in Coconut source)
                if not _coconut_match_kwargs:  #371 (line in Coconut source)
                    _coconut_match_check_2 = True  #371 (line in Coconut source)
            if _coconut_match_check_2:  #371 (line in Coconut source)
                n = _coconut_match_set_name_n  #371 (line in Coconut source)

                return _coconut_tail_call_of(_simplest)(n)  #371 (line in Coconut source)



        if _coconut_match_check_2 is False:  #365 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plainest:', _coconut_match_args)  #365 (line in Coconut source)




def _dumpable(n: _coconut.typing.Union[int, float, Scientific]) -> T.Any:  #374 (line in Coconut source)
    """A number for json.dumps to write."""  #375 (line in Coconut source)
    plain = _plainest(n)  #376 (line in Coconut source)
    if (isinstance)(plain, Scientific):  #377 (line in Coconut source)
        raise _NeedsAllDigits()  #378 (line in Coconut source)
    return plain  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumpable)  #374 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def _dumps(v: Value, indent: _coconut.typing.Optional[int]) -> bytes:  #382 (line in Coconut source)
    try:  #383 (line in Coconut source)
        text = _json.dumps(_plain(v, _dumpable), **_style(indent))  #384 (line in Coconut source)
    except _NeedsAllDigits:  #385 (line in Coconut source)
        return _coconut_tail_call_of(_written(indent, "\n", v).encode)("utf-8")  #386 (line in Coconut source)
    return _coconut_tail_call_of(text.encode)("utf-8")  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumps)  #382 (line in Coconut source)


def _style(indent: _coconut.typing.Optional[int]) -> dict[str, T.Any]:  #390 (line in Coconut source)
    return {"indent": indent, "separators": (",", ":" if indent is None else ": "), "ensure_ascii": False, "allow_nan": False}  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style)  #390 (line in Coconut source)


if TYPE_CHECKING:  #394 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    def _written(indent: _coconut.typing.Optional[int], margin: str, v: Value) -> str:  #394 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #394 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #394 (line in Coconut source)
else:  #394 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    @_coconut_match_params('0 indent, margin, v', {"indent": '_coconut.typing.Optional[int]', "margin": 'str', "v": 'Value', "return": 'str'})  #395 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #394 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #394 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #394 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #394 (line in Coconut source)

        if TYPE_CHECKING:  #394 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #394 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #394 (line in Coconut source)
        if not _coconut_match_check_3:  #397 (line in Coconut source)
            if TYPE_CHECKING:  #397 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #397 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_sentinel  #397 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #397 (line in Coconut source)
                indent = _coconut_sentinel  #397 (line in Coconut source)
                margin = _coconut_sentinel  #397 (line in Coconut source)
                items = _coconut_sentinel  #397 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #397 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #397 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #397 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[2]  #397 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Object):  #397 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Object and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, Object, 'Object', 1)  #397 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #397 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_40[0]  #397 (line in Coconut source)
                        if not _coconut_match_kwargs:  #397 (line in Coconut source)
                            _coconut_match_check_3 = True  #397 (line in Coconut source)
            if _coconut_match_check_3:  #397 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #397 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #397 (line in Coconut source)
                items = _coconut_match_set_name_items  #397 (line in Coconut source)
                if items:  #397 (line in Coconut source)

                    colon = ":" if indent is None else ": "  #398 (line in Coconut source)
                    inner = margin + " " * ((0 if indent is None else indent))  #399 (line in Coconut source)
                    return _coconut_tail_call_of(_bracketed)("{", "}", indent, margin, [  #400 (line in Coconut source)
                        _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item) for k, item in items.items()])  #401 (line in Coconut source)
                else:  #397 (line in Coconut source)
                    _coconut_match_check_3 = False  #397 (line in Coconut source)

        if not _coconut_match_check_3:  #403 (line in Coconut source)
            if TYPE_CHECKING:  #403 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #403 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #403 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_sentinel  #403 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #403 (line in Coconut source)
                indent = _coconut_sentinel  #403 (line in Coconut source)
                margin = _coconut_sentinel  #403 (line in Coconut source)
                elems = _coconut_sentinel  #403 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #403 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #403 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #403 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2]  #403 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, Array):  #403 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Array and _coconut.len(_coconut_match_temp_41) == 1 else _coconut_match_data_fields(_coconut_match_temp_41, Array, 'Array', 1)  #403 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #403 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_42[0]  #403 (line in Coconut source)
                        if not _coconut_match_kwargs:  #403 (line in Coconut source)
                            _coconut_match_check_3 = True  #403 (line in Coconut source)
            if _coconut_match_check_3:  #403 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #403 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #403 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #403 (line in Coconut source)
                if elems:  #403 (line in Coconut source)

                    return _coconut_tail_call_of(_bracketed)("[", "]", indent, margin, [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #404 (line in Coconut source)
                else:  #403 (line in Coconut source)
                    _coconut_match_check_3 = False  #403 (line in Coconut source)

        if not _coconut_match_check_3:  #405 (line in Coconut source)
            if TYPE_CHECKING:  #405 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #405 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #405 (line in Coconut source)
                n = _coconut_sentinel  #405 (line in Coconut source)
            if _coconut_match_args_len == 3:  #405 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2]  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, Number):  #405 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Number and _coconut.len(_coconut_match_temp_43) == 1 else _coconut_match_data_fields(_coconut_match_temp_43, Number, 'Number', 1)  #405 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #405 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_44[0]  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_3 = True  #405 (line in Coconut source)
            if _coconut_match_check_3:  #405 (line in Coconut source)
                n = _coconut_match_set_name_n  #405 (line in Coconut source)
                if (isinstance)(_plainest(n), Scientific):  #406 (line in Coconut source)

                    return _coconut_tail_call_of(formatScientific)(Generic(), nothing, T.cast(T.Any, n))  #407 (line in Coconut source)
                else:  #406 (line in Coconut source)
                    _coconut_match_check_3 = False  #405 (line in Coconut source)

        if not _coconut_match_check_3:  #408 (line in Coconut source)
            if TYPE_CHECKING:  #408 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #408 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #408 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #408 (line in Coconut source)
                indent = _coconut_sentinel  #408 (line in Coconut source)
                v = _coconut_sentinel  #408 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("indent" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #408 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #408 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_45  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_3 = True  #408 (line in Coconut source)
            if _coconut_match_check_3:  #408 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #408 (line in Coconut source)
                v = _coconut_match_set_name_v  #408 (line in Coconut source)

                return _coconut_tail_call_of(_json.dumps)(_plain(v, _dumpable), **_style(indent))  #408 (line in Coconut source)



        if _coconut_match_check_3 is False:  #394 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written:', _coconut_match_args)  #394 (line in Coconut source)




def _bracketed(start: str, end: str, indent: _coconut.typing.Optional[int], margin: str, items: T.List[str]) -> str:  #411 (line in Coconut source)
    _coconut_where_gap_0 = "" if indent is None else margin + " " * indent  #413 (line in Coconut source)


    return start + ",{_coconut_format_0}".format(_coconut_format_0=(_coconut_where_gap_0)).join(["", *items])[1:] + ("" if indent is None else margin) + end  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #411 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #416 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), None)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #416 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #425 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), indent)  #430 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #425 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #436 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #439 (line in Coconut source)
    __slots__ = ()  #436 (line in Coconut source)
    if TYPE_CHECKING:  #436 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Error], _coconut.typing.Type[Success]], ...]]'  #436 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #436 (line in Coconut source)
    else:  #436 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #436 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #436 (line in Coconut source)
class Error(_coconut_union_Result, _coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.union_variant):  #440 (line in Coconut source)
    __slots__ = ()  #440 (line in Coconut source)
    _coconut_is_data = True  #440 (line in Coconut source)
    __match_args__ = ('msg',)  #440 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #440 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #440 (line in Coconut source)
    def __eq__(self, other):  #440 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #440 (line in Coconut source)
    def __hash__(self):  #440 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #440 (line in Coconut source)
    if not TYPE_CHECKING:  #440 (line in Coconut source)
        msg: str  #440 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #440 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #440 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #440 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #440 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #440 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #440 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #440 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #440 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("x", 'T.Any')]), _coconut.union_variant):  #441 (line in Coconut source)
    __slots__ = ()  #441 (line in Coconut source)
    _coconut_is_data = True  #441 (line in Coconut source)
    __match_args__ = ('x',)  #441 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #441 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #441 (line in Coconut source)
    def __eq__(self, other):  #441 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #441 (line in Coconut source)
    def __hash__(self):  #441 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #441 (line in Coconut source)
    if not TYPE_CHECKING:  #441 (line in Coconut source)
        x: T.Any  #441 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #441 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #441 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #441 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #441 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #441 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #441 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #441 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #441 (line in Coconut source)


if TYPE_CHECKING:  #436 (line in Coconut source)
    Result = Error | Success  #436 (line in Coconut source)
else:  #436 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #436 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #436 (line in Coconut source)
    Result = _coconut_union_Result  #436 (line in Coconut source)

@_coconut_tco  #444 (line in Coconut source)
def _type_name(tp: T.Any) -> str:  #444 (line in Coconut source)
    if TYPE_CHECKING:  #445 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #445 (line in Coconut source)
    else:  #445 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #445 (line in Coconut source)
        if _coconut_tail_operand_0:  #445 (line in Coconut source)
            return _coconut_tail_operand_0  #445 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)("typing.", "")  #445 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #444 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #448 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(tp_name), _coconut_format_1=(expected), _coconut_format_2=(_value_type_name(v))))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #448 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #452 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #453 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #455 (line in Coconut source)


    if (__coconut_none_coalesce_1__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None:  #454 (line in Coconut source)
        return _coconut_tail_call_of(Right)([r.x for r in _coconut_where_items_1])  #454 (line in Coconut source)
    return __coconut_none_coalesce_1__  #454 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #452 (line in Coconut source)


def _key_path(key: str) -> str:  #458 (line in Coconut source)
    return "." + key if key.isidentifier() else "[" + repr(key) + "]"  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_path)  #458 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #462 (line in Coconut source)
# prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #464 (line in Coconut source)
        return _coconut_tail_call_of(Left)(path + _path_sep(result.x))  #464 (line in Coconut source)
    return result  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #462 (line in Coconut source)


def _path_sep(msg: str) -> str:  #467 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #467 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #471 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #473 (line in Coconut source)


    return _coconut_where_origin_0 is Maybe or _coconut_where_origin_0 is Just or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp))  #472 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #471 (line in Coconut source)


def _is_value_type(origin: T.Any) -> bool:  #476 (line in Coconut source)
    return origin is Value or (isinstance)(origin, type) and (issubclass)(origin, Value)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_value_type)  #476 (line in Coconut source)


def _is_array_type(origin: T.Any) -> bool:  #480 (line in Coconut source)
    return origin is tuple or origin in _SEQUENCES or origin in _SETS  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array_type)  #480 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _parse(tp: T.Any, v: Value) -> Either:  #484 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #485 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_0 = type_parts(tp)  #487 (line in Coconut source)


    return _coconut_tail_call_of(_parse_as)(_coconut_where_origin_1, _coconut_where_args_0, tp, v)  #486 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #484 (line in Coconut source)


if TYPE_CHECKING:  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    def _parse_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, v: Value) -> Either:  #490 (line in Coconut source)
        """_parse, given tp's origin and args."""  #490 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #490 (line in Coconut source)
else:  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, v', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "v": 'Value', "return": 'Either'})  #491 (line in Coconut source)
    def _parse_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #490 (line in Coconut source)
        """_parse, given tp's origin and args."""  #490 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #490 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #490 (line in Coconut source)

        if TYPE_CHECKING:  #490 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #490 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #490 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #490 (line in Coconut source)
        if not _coconut_match_check_4:  #493 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #493 (line in Coconut source)
            if TYPE_CHECKING:  #493 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #493 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #493 (line in Coconut source)
                origin = _coconut_sentinel  #493 (line in Coconut source)
                v = _coconut_sentinel  #493 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #493 (line in Coconut source)
                if (_is_value_type)(_coconut_match_args[0]):  #493 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #493 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #493 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_46  #493 (line in Coconut source)
                    if not _coconut_match_kwargs:  #493 (line in Coconut source)
                        _coconut_match_check_4 = True  #493 (line in Coconut source)
            if _coconut_match_check_4:  #493 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #493 (line in Coconut source)
                v = _coconut_match_set_name_v  #493 (line in Coconut source)

                if (isinstance)(v, origin):  #494 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(v)  #494 (line in Coconut source)
                return _coconut_tail_call_of(_mismatch)(_type_name(origin), origin.__name__, v)  #494 (line in Coconut source)

        if not _coconut_match_check_4:  #496 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #496 (line in Coconut source)
            if TYPE_CHECKING:  #496 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #496 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #496 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #496 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #496 (line in Coconut source)
                origin = _coconut_sentinel  #496 (line in Coconut source)
                args = _coconut_sentinel  #496 (line in Coconut source)
                v = _coconut_sentinel  #496 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #496 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #496 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #496 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #496 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_47  #496 (line in Coconut source)
                if not _coconut_match_kwargs:  #496 (line in Coconut source)
                    _coconut_match_check_4 = True  #496 (line in Coconut source)
            if _coconut_match_check_4:  #496 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #496 (line in Coconut source)
                args = _coconut_match_set_name_args  #496 (line in Coconut source)
                v = _coconut_match_set_name_v  #496 (line in Coconut source)
                if (defines)(origin, "__parseJSON__"):  #496 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseJSON__"))(v, *args)  #496 (line in Coconut source)
                else:  #496 (line in Coconut source)
                    _coconut_match_check_4 = False  #496 (line in Coconut source)

        if not _coconut_match_check_4:  #497 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #497 (line in Coconut source)
            if TYPE_CHECKING:  #497 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #497 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #497 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #497 (line in Coconut source)
                origin = _coconut_sentinel  #497 (line in Coconut source)
                v = _coconut_sentinel  #497 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #497 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #497 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #497 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_48  #497 (line in Coconut source)
                if not _coconut_match_kwargs:  #497 (line in Coconut source)
                    _coconut_match_check_4 = True  #497 (line in Coconut source)
            if _coconut_match_check_4:  #497 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #497 (line in Coconut source)
                v = _coconut_match_set_name_v  #497 (line in Coconut source)
                if origin is T.Any or origin is object:  #497 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_plain(v))  #497 (line in Coconut source)
                else:  #497 (line in Coconut source)
                    _coconut_match_check_4 = False  #497 (line in Coconut source)

        if not _coconut_match_check_4:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #498 (line in Coconut source)
            if TYPE_CHECKING:  #498 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #498 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #498 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #498 (line in Coconut source)
                origin = _coconut_sentinel  #498 (line in Coconut source)
                tp = _coconut_sentinel  #498 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #498 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #498 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #498 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[3]  #498 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Null):  #498 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Null and _coconut.len(_coconut_match_temp_49) == 0 else _coconut_match_data_fields(_coconut_match_temp_49, Null, 'Null', 0)  #498 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #498 (line in Coconut source)
                        if not _coconut_match_kwargs:  #498 (line in Coconut source)
                            _coconut_match_check_4 = True  #498 (line in Coconut source)
            if _coconut_match_check_4:  #498 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #498 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #498 (line in Coconut source)
                if origin is type(None) or tp is None:  #498 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #498 (line in Coconut source)
                else:  #498 (line in Coconut source)
                    _coconut_match_check_4 = False  #498 (line in Coconut source)

        if not _coconut_match_check_4:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #499 (line in Coconut source)
            if TYPE_CHECKING:  #499 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #499 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #499 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #499 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #499 (line in Coconut source)
                origin = _coconut_sentinel  #499 (line in Coconut source)
                tp = _coconut_sentinel  #499 (line in Coconut source)
                v = _coconut_sentinel  #499 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #499 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #499 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #499 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #499 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_51  #499 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_52  #499 (line in Coconut source)
                if not _coconut_match_kwargs:  #499 (line in Coconut source)
                    _coconut_match_check_4 = True  #499 (line in Coconut source)
            if _coconut_match_check_4:  #499 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #499 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #499 (line in Coconut source)
                v = _coconut_match_set_name_v  #499 (line in Coconut source)
                if origin is type(None) or tp is None:  #499 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("()", "Null", v)  #499 (line in Coconut source)
                else:  #499 (line in Coconut source)
                    _coconut_match_check_4 = False  #499 (line in Coconut source)

        if not _coconut_match_check_4:  #500 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #500 (line in Coconut source)
            if TYPE_CHECKING:  #500 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #500 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #500 (line in Coconut source)
                b = _coconut_sentinel  #500 (line in Coconut source)
            if _coconut_match_args_len == 4:  #500 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #500 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[3]  #500 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, Bool):  #500 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Bool and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, Bool, 'Bool', 1)  #500 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #500 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_54[0]  #500 (line in Coconut source)
                            if not _coconut_match_kwargs:  #500 (line in Coconut source)
                                _coconut_match_check_4 = True  #500 (line in Coconut source)
            if _coconut_match_check_4:  #500 (line in Coconut source)
                b = _coconut_match_set_name_b  #500 (line in Coconut source)

                return _coconut_tail_call_of(Right)(b)  #500 (line in Coconut source)

        if not _coconut_match_check_4:  #501 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #501 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #501 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #501 (line in Coconut source)
                v = _coconut_sentinel  #501 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #501 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #501 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #501 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_55  #501 (line in Coconut source)
                    if not _coconut_match_kwargs:  #501 (line in Coconut source)
                        _coconut_match_check_4 = True  #501 (line in Coconut source)
            if _coconut_match_check_4:  #501 (line in Coconut source)
                v = _coconut_match_set_name_v  #501 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Bool", "Bool", v)  #501 (line in Coconut source)

        if not _coconut_match_check_4:  #502 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #502 (line in Coconut source)
            if TYPE_CHECKING:  #502 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #502 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #502 (line in Coconut source)
                n = _coconut_sentinel  #502 (line in Coconut source)
            if _coconut_match_args_len == 4:  #502 (line in Coconut source)
                if _coconut_match_args[0] == int:  #502 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[3]  #502 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, Number):  #502 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is Number and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, Number, 'Number', 1)  #502 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #502 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_57[0]  #502 (line in Coconut source)
                            if not _coconut_match_kwargs:  #502 (line in Coconut source)
                                _coconut_match_check_4 = True  #502 (line in Coconut source)
            if _coconut_match_check_4:  #502 (line in Coconut source)
                n = _coconut_match_set_name_n  #502 (line in Coconut source)
                if (isinstance)(n, Scientific):  #502 (line in Coconut source)

                    return _coconut_tail_call_of(_bounded(n).__bind__)(_parse_integral)  #502 (line in Coconut source)
                else:  #502 (line in Coconut source)
                    _coconut_match_check_4 = False  #502 (line in Coconut source)

        if not _coconut_match_check_4:  #503 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #503 (line in Coconut source)
            if TYPE_CHECKING:  #503 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #503 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #503 (line in Coconut source)
                n = _coconut_sentinel  #503 (line in Coconut source)
            if _coconut_match_args_len == 4:  #503 (line in Coconut source)
                if _coconut_match_args[0] == int:  #503 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[3]  #503 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, Number):  #503 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_temp_58 if _coconut_type(_coconut_match_temp_58) is Number and _coconut.len(_coconut_match_temp_58) == 1 else _coconut_match_data_fields(_coconut_match_temp_58, Number, 'Number', 1)  #503 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #503 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_59[0]  #503 (line in Coconut source)
                            if not _coconut_match_kwargs:  #503 (line in Coconut source)
                                _coconut_match_check_4 = True  #503 (line in Coconut source)
            if _coconut_match_check_4:  #503 (line in Coconut source)
                n = _coconut_match_set_name_n  #503 (line in Coconut source)
                if (isinstance)(n, int) or n.is_integer():  #503 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(int(n))  #503 (line in Coconut source)
                else:  #503 (line in Coconut source)
                    _coconut_match_check_4 = False  #503 (line in Coconut source)

        if not _coconut_match_check_4:  #504 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #504 (line in Coconut source)
            if TYPE_CHECKING:  #504 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #504 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #504 (line in Coconut source)
                m = _coconut_sentinel  #504 (line in Coconut source)
            if _coconut_match_args_len == 4:  #504 (line in Coconut source)
                if _coconut_match_args[0] == int:  #504 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[3]  #504 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, Number):  #504 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is Number and _coconut.len(_coconut_match_temp_60) == 1 else _coconut_match_data_fields(_coconut_match_temp_60, Number, 'Number', 1)  #504 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #504 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_61[0]  #504 (line in Coconut source)
                            if not _coconut_match_kwargs:  #504 (line in Coconut source)
                                _coconut_match_check_4 = True  #504 (line in Coconut source)
            if _coconut_match_check_4:  #504 (line in Coconut source)
                m = _coconut_match_set_name_m  #504 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing Int failed, unexpected floating number {_coconut_format_0}".format(_coconut_format_0=(m)))  #504 (line in Coconut source)

        if not _coconut_match_check_4:  #505 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #505 (line in Coconut source)
            if TYPE_CHECKING:  #505 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #505 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #505 (line in Coconut source)
                v = _coconut_sentinel  #505 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #505 (line in Coconut source)
                if _coconut_match_args[0] == int:  #505 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #505 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_62  #505 (line in Coconut source)
                    if not _coconut_match_kwargs:  #505 (line in Coconut source)
                        _coconut_match_check_4 = True  #505 (line in Coconut source)
            if _coconut_match_check_4:  #505 (line in Coconut source)
                v = _coconut_match_set_name_v  #505 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Int", "Number", v)  #505 (line in Coconut source)

        if not _coconut_match_check_4:  #506 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #506 (line in Coconut source)
            if TYPE_CHECKING:  #506 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #506 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #506 (line in Coconut source)
                f = _coconut_sentinel  #506 (line in Coconut source)
            if _coconut_match_args_len == 4:  #506 (line in Coconut source)
                if _coconut_match_args[0] == float:  #506 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[3]  #506 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, Number):  #506 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is Number and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, Number, 'Number', 1)  #506 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #506 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_64[0]  #506 (line in Coconut source)
                            if not _coconut_match_kwargs:  #506 (line in Coconut source)
                                _coconut_match_check_4 = True  #506 (line in Coconut source)
            if _coconut_match_check_4:  #506 (line in Coconut source)
                f = _coconut_match_set_name_f  #506 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(f))  #506 (line in Coconut source)

        if not _coconut_match_check_4:  #507 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #507 (line in Coconut source)
            if TYPE_CHECKING:  #507 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #507 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #507 (line in Coconut source)
                v = _coconut_sentinel  #507 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #507 (line in Coconut source)
                if _coconut_match_args[0] == float:  #507 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #507 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_65  #507 (line in Coconut source)
                    if not _coconut_match_kwargs:  #507 (line in Coconut source)
                        _coconut_match_check_4 = True  #507 (line in Coconut source)
            if _coconut_match_check_4:  #507 (line in Coconut source)
                v = _coconut_match_set_name_v  #507 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #507 (line in Coconut source)

        if not _coconut_match_check_4:  #508 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #508 (line in Coconut source)
            if TYPE_CHECKING:  #508 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #508 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #508 (line in Coconut source)
                text = _coconut_sentinel  #508 (line in Coconut source)
            if _coconut_match_args_len == 4:  #508 (line in Coconut source)
                if _coconut_match_args[0] == str:  #508 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[3]  #508 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, String):  #508 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is String and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, String, 'String', 1)  #508 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #508 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_67[0]  #508 (line in Coconut source)
                            if not _coconut_match_kwargs:  #508 (line in Coconut source)
                                _coconut_match_check_4 = True  #508 (line in Coconut source)
            if _coconut_match_check_4:  #508 (line in Coconut source)
                text = _coconut_match_set_name_text  #508 (line in Coconut source)

                return _coconut_tail_call_of(Right)(text)  #508 (line in Coconut source)

        if not _coconut_match_check_4:  #509 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #509 (line in Coconut source)
            if TYPE_CHECKING:  #509 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #509 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #509 (line in Coconut source)
                v = _coconut_sentinel  #509 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #509 (line in Coconut source)
                if _coconut_match_args[0] == str:  #509 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #509 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_68  #509 (line in Coconut source)
                    if not _coconut_match_kwargs:  #509 (line in Coconut source)
                        _coconut_match_check_4 = True  #509 (line in Coconut source)
            if _coconut_match_check_4:  #509 (line in Coconut source)
                v = _coconut_match_set_name_v  #509 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #509 (line in Coconut source)

        if not _coconut_match_check_4:  #510 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #510 (line in Coconut source)
            if TYPE_CHECKING:  #510 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #510 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #510 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #510 (line in Coconut source)
                origin = _coconut_sentinel  #510 (line in Coconut source)
                v = _coconut_sentinel  #510 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #510 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #510 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #510 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_69  #510 (line in Coconut source)
                if not _coconut_match_kwargs:  #510 (line in Coconut source)
                    _coconut_match_check_4 = True  #510 (line in Coconut source)
            if _coconut_match_check_4:  #510 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #510 (line in Coconut source)
                v = _coconut_match_set_name_v  #510 (line in Coconut source)
                if (_is_subclass)(origin, int):  #510 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_int_type)(origin, v)  #510 (line in Coconut source)
                else:  #510 (line in Coconut source)
                    _coconut_match_check_4 = False  #510 (line in Coconut source)

        if not _coconut_match_check_4:  #511 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #511 (line in Coconut source)
            if TYPE_CHECKING:  #511 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #511 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #511 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #511 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #511 (line in Coconut source)
                args = _coconut_sentinel  #511 (line in Coconut source)
                tp = _coconut_sentinel  #511 (line in Coconut source)
                v = _coconut_sentinel  #511 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #511 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #511 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #511 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #511 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #511 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_70  #511 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_71  #511 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_72  #511 (line in Coconut source)
                    if not _coconut_match_kwargs:  #511 (line in Coconut source)
                        _coconut_match_check_4 = True  #511 (line in Coconut source)
            if _coconut_match_check_4:  #511 (line in Coconut source)
                args = _coconut_match_set_name_args  #511 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #511 (line in Coconut source)
                v = _coconut_match_set_name_v  #511 (line in Coconut source)

                return _coconut_tail_call_of(_parse_union)(tp, args, v)  #511 (line in Coconut source)

        if not _coconut_match_check_4:  #512 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #512 (line in Coconut source)
            if TYPE_CHECKING:  #512 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #512 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #512 (line in Coconut source)
                origin = _coconut_sentinel  #512 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #512 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #512 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[3]  #512 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_73, Null):  #512 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Null and _coconut.len(_coconut_match_temp_73) == 0 else _coconut_match_data_fields(_coconut_match_temp_73, Null, 'Null', 0)  #512 (line in Coconut source)
                    if _coconut_match_temp_74 is not None:  #512 (line in Coconut source)
                        if not _coconut_match_kwargs:  #512 (line in Coconut source)
                            _coconut_match_check_4 = True  #512 (line in Coconut source)
            if _coconut_match_check_4:  #512 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #512 (line in Coconut source)
                if origin is Maybe or origin is Just:  #512 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #512 (line in Coconut source)
                else:  #512 (line in Coconut source)
                    _coconut_match_check_4 = False  #512 (line in Coconut source)

        if not _coconut_match_check_4:  #513 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #513 (line in Coconut source)
            if TYPE_CHECKING:  #513 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #513 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #513 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #513 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #513 (line in Coconut source)
                origin = _coconut_sentinel  #513 (line in Coconut source)
                args = _coconut_sentinel  #513 (line in Coconut source)
                v = _coconut_sentinel  #513 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #513 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #513 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #513 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #513 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_75  #513 (line in Coconut source)
                if not _coconut_match_kwargs:  #513 (line in Coconut source)
                    _coconut_match_check_4 = True  #513 (line in Coconut source)
            if _coconut_match_check_4:  #513 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #513 (line in Coconut source)
                args = _coconut_match_set_name_args  #513 (line in Coconut source)
                v = _coconut_match_set_name_v  #513 (line in Coconut source)
                if origin is Maybe or origin is Just:  #513 (line in Coconut source)

                    return (fmap)(Just, _parse(args[0] if args else T.Any, v))  #513 (line in Coconut source)
                else:  #513 (line in Coconut source)
                    _coconut_match_check_4 = False  #513 (line in Coconut source)

        if not _coconut_match_check_4:  #516 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #516 (line in Coconut source)
            if TYPE_CHECKING:  #516 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #516 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #516 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #516 (line in Coconut source)
                args = _coconut_sentinel  #516 (line in Coconut source)
                items = _coconut_sentinel  #516 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #516 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #516 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #516 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[3]  #516 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_76, Object):  #516 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is Object and _coconut.len(_coconut_match_temp_76) == 1 else _coconut_match_data_fields(_coconut_match_temp_76, Object, 'Object', 1)  #516 (line in Coconut source)
                        if _coconut_match_temp_77 is not None:  #516 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_77[0]  #516 (line in Coconut source)
                            if not _coconut_match_kwargs:  #516 (line in Coconut source)
                                _coconut_match_check_4 = True  #516 (line in Coconut source)
            if _coconut_match_check_4:  #516 (line in Coconut source)
                args = _coconut_match_set_name_args  #516 (line in Coconut source)
                items = _coconut_match_set_name_items  #516 (line in Coconut source)
                if len(items) == 1 and ("Left" in items or "Right" in items):  #516 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_either)(args, items)  #517 (line in Coconut source)
                else:  #516 (line in Coconut source)
                    _coconut_match_check_4 = False  #516 (line in Coconut source)

        if not _coconut_match_check_4:  #519 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #519 (line in Coconut source)
            if TYPE_CHECKING:  #519 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #519 (line in Coconut source)
            if _coconut_match_args_len == 4:  #519 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #519 (line in Coconut source)
                    if not _coconut_match_kwargs:  #519 (line in Coconut source)
                        _coconut_match_check_4 = True  #519 (line in Coconut source)
            if _coconut_match_check_4:  #519 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #519 (line in Coconut source)
                    'parsing Either failed, expected an object with a single property "Left" or "Right"')  #520 (line in Coconut source)

        if not _coconut_match_check_4:  #522 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #522 (line in Coconut source)
            if TYPE_CHECKING:  #522 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #522 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #522 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #522 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #522 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #522 (line in Coconut source)
                origin = _coconut_sentinel  #522 (line in Coconut source)
                args = _coconut_sentinel  #522 (line in Coconut source)
                tp = _coconut_sentinel  #522 (line in Coconut source)
                elems = _coconut_sentinel  #522 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #522 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #522 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #522 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #522 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[2]  #522 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[3]  #522 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_78, Array):  #522 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is Array and _coconut.len(_coconut_match_temp_78) == 1 else _coconut_match_data_fields(_coconut_match_temp_78, Array, 'Array', 1)  #522 (line in Coconut source)
                        if _coconut_match_temp_79 is not None:  #522 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_79[0]  #522 (line in Coconut source)
                            if not _coconut_match_kwargs:  #522 (line in Coconut source)
                                _coconut_match_check_4 = True  #522 (line in Coconut source)
            if _coconut_match_check_4:  #522 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #522 (line in Coconut source)
                args = _coconut_match_set_name_args  #522 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #522 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #522 (line in Coconut source)

                return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #522 (line in Coconut source)

        if not _coconut_match_check_4:  #523 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #523 (line in Coconut source)
            if TYPE_CHECKING:  #523 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #523 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #523 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #523 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #523 (line in Coconut source)
                origin = _coconut_sentinel  #523 (line in Coconut source)
                tp = _coconut_sentinel  #523 (line in Coconut source)
                v = _coconut_sentinel  #523 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #523 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #523 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #523 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #523 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #523 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_80  #523 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_81  #523 (line in Coconut source)
                    if not _coconut_match_kwargs:  #523 (line in Coconut source)
                        _coconut_match_check_4 = True  #523 (line in Coconut source)
            if _coconut_match_check_4:  #523 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #523 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #523 (line in Coconut source)
                v = _coconut_match_set_name_v  #523 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #523 (line in Coconut source)

        if not _coconut_match_check_4:  #524 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #524 (line in Coconut source)
            if TYPE_CHECKING:  #524 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #524 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #524 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #524 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #524 (line in Coconut source)
                origin = _coconut_sentinel  #524 (line in Coconut source)
                args = _coconut_sentinel  #524 (line in Coconut source)
                items = _coconut_sentinel  #524 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #524 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #524 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #524 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[3]  #524 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, Object):  #524 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_temp_82 if _coconut_type(_coconut_match_temp_82) is Object and _coconut.len(_coconut_match_temp_82) == 1 else _coconut_match_data_fields(_coconut_match_temp_82, Object, 'Object', 1)  #524 (line in Coconut source)
                    if _coconut_match_temp_83 is not None:  #524 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_83[0]  #524 (line in Coconut source)
                        if not _coconut_match_kwargs:  #524 (line in Coconut source)
                            _coconut_match_check_4 = True  #524 (line in Coconut source)
            if _coconut_match_check_4:  #524 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #524 (line in Coconut source)
                args = _coconut_match_set_name_args  #524 (line in Coconut source)
                items = _coconut_match_set_name_items  #524 (line in Coconut source)
                if origin in _MAPPINGS:  #524 (line in Coconut source)
# (keys that aren't text are written as an Array of pairs)
                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #524 (line in Coconut source)

                else:  #524 (line in Coconut source)
                    _coconut_match_check_4 = False  #524 (line in Coconut source)

        if not _coconut_match_check_4:  #526 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #526 (line in Coconut source)
            if TYPE_CHECKING:  #526 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #526 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #526 (line in Coconut source)
                _coconut_match_set_name_key_tp = _coconut_sentinel  #526 (line in Coconut source)
                _coconut_match_set_name_value_tp = _coconut_sentinel  #526 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #526 (line in Coconut source)
                origin = _coconut_sentinel  #526 (line in Coconut source)
                key_tp = _coconut_sentinel  #526 (line in Coconut source)
                value_tp = _coconut_sentinel  #526 (line in Coconut source)
                elems = _coconut_sentinel  #526 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #526 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #526 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1]  #526 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[3]  #526 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list) or _coconut.isinstance(_coconut_match_temp_84, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_84) == 2) and (_coconut.isinstance(_coconut_match_temp_85, Array)):  #526 (line in Coconut source)
                    _coconut_match_set_name_key_tp = _coconut_match_temp_84[0]  #526 (line in Coconut source)
                    _coconut_match_set_name_value_tp = _coconut_match_temp_84[1]  #526 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_temp_85 if _coconut_type(_coconut_match_temp_85) is Array and _coconut.len(_coconut_match_temp_85) == 1 else _coconut_match_data_fields(_coconut_match_temp_85, Array, 'Array', 1)  #526 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #526 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_86[0]  #526 (line in Coconut source)
                        if not _coconut_match_kwargs:  #526 (line in Coconut source)
                            _coconut_match_check_4 = True  #526 (line in Coconut source)
            if _coconut_match_check_4:  #526 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #526 (line in Coconut source)
                key_tp = _coconut_match_set_name_key_tp  #526 (line in Coconut source)
                value_tp = _coconut_match_set_name_value_tp  #526 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #526 (line in Coconut source)
                if origin in _MAPPINGS and key_tp not in (str, int):  #526 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_84, _coconut.str_like_types)):  #526 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #526 (line in Coconut source)

                    return (fmap)(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(elems)))  #527 (line in Coconut source)
                else:  #526 (line in Coconut source)
                    _coconut_match_check_4 = False  #526 (line in Coconut source)

        if not _coconut_match_check_4:  #528 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #528 (line in Coconut source)
            if TYPE_CHECKING:  #528 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #528 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #528 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #528 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #528 (line in Coconut source)
                origin = _coconut_sentinel  #528 (line in Coconut source)
                tp = _coconut_sentinel  #528 (line in Coconut source)
                v = _coconut_sentinel  #528 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #528 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #528 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #528 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #528 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_87  #528 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_88  #528 (line in Coconut source)
                if not _coconut_match_kwargs:  #528 (line in Coconut source)
                    _coconut_match_check_4 = True  #528 (line in Coconut source)
            if _coconut_match_check_4:  #528 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #528 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #528 (line in Coconut source)
                v = _coconut_match_set_name_v  #528 (line in Coconut source)
                if origin in _MAPPINGS:  #528 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #528 (line in Coconut source)
                else:  #528 (line in Coconut source)
                    _coconut_match_check_4 = False  #528 (line in Coconut source)

        if not _coconut_match_check_4:  #529 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #529 (line in Coconut source)
            if TYPE_CHECKING:  #529 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #529 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #529 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #529 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #529 (line in Coconut source)
                origin = _coconut_sentinel  #529 (line in Coconut source)
                args = _coconut_sentinel  #529 (line in Coconut source)
                v = _coconut_sentinel  #529 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #529 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #529 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #529 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #529 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_89  #529 (line in Coconut source)
                if not _coconut_match_kwargs:  #529 (line in Coconut source)
                    _coconut_match_check_4 = True  #529 (line in Coconut source)
            if _coconut_match_check_4:  #529 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #529 (line in Coconut source)
                args = _coconut_match_set_name_args  #529 (line in Coconut source)
                v = _coconut_match_set_name_v  #529 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #529 (line in Coconut source)

                    return (fmap)(origin, _parse(_wrapped(origin, args), v))  #529 (line in Coconut source)
                else:  #529 (line in Coconut source)
                    _coconut_match_check_4 = False  #529 (line in Coconut source)

        if not _coconut_match_check_4:  #530 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #530 (line in Coconut source)
            if TYPE_CHECKING:  #530 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #530 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #530 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #530 (line in Coconut source)
                tp = _coconut_sentinel  #530 (line in Coconut source)
                v = _coconut_sentinel  #530 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #530 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #530 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #530 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_90  #530 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_91  #530 (line in Coconut source)
                if not _coconut_match_kwargs:  #530 (line in Coconut source)
                    _coconut_match_check_4 = True  #530 (line in Coconut source)
            if _coconut_match_check_4:  #530 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #530 (line in Coconut source)
                v = _coconut_match_set_name_v  #530 (line in Coconut source)
                if _is_data(tp):  #530 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseJSON)(defaultOptions, tp, v)  #530 (line in Coconut source)
                else:  #530 (line in Coconut source)
                    _coconut_match_check_4 = False  #530 (line in Coconut source)

        if not _coconut_match_check_4:  #531 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #531 (line in Coconut source)
            if TYPE_CHECKING:  #531 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #531 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #531 (line in Coconut source)
                tp = _coconut_sentinel  #531 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #531 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #531 (line in Coconut source)
                if not _coconut_match_kwargs:  #531 (line in Coconut source)
                    _coconut_match_check_4 = True  #531 (line in Coconut source)
            if _coconut_match_check_4:  #531 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #531 (line in Coconut source)

                raise TypeError("no FromJSON instance for " + _type_name(tp))  #532 (line in Coconut source)



        if _coconut_match_check_4 is False:  #490 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as:', _coconut_match_args)  #490 (line in Coconut source)




def _is_subclass(origin: T.Any, cls: type) -> bool:  #535 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, cls)  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #535 (line in Coconut source)


def _wrapped(newtype: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #538 (line in Coconut source)
    """The type that a newtype wraps."""  #539 (line in Coconut source)
    return (  #540 (line in Coconut source)
        (next)(  #543 (line in Coconut source)
        (iter)(  #542 (line in Coconut source)
        field_types(newtype, args).values())))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #538 (line in Coconut source)


def _is_data(tp: T.Any) -> bool:  #547 (line in Coconut source)
    """Whether tp is a data type or a union."""  #548 (line in Coconut source)
    _coconut_where_origin_2 = type_parts(tp)[0]  #550 (line in Coconut source)


    return (hasattr)(_coconut_where_origin_2, "_fields") or (isinstance)(_coconut_where_origin_2, type) and bool(_cases(_coconut_where_origin_2))  #549 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #547 (line in Coconut source)


if TYPE_CHECKING:  #553 (line in Coconut source)
    @_coconut_tco  #553 (line in Coconut source)
    def _bounded(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _coconut.typing.Union[int, float, Scientific]]:  #553 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #553 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #553 (line in Coconut source)
else:  #553 (line in Coconut source)
    @_coconut_tco  #553 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _coconut.typing.Union[int, float, Scientific]]'})  #554 (line in Coconut source)
    def _bounded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #553 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #553 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #553 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #553 (line in Coconut source)

        if TYPE_CHECKING:  #553 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #553 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #553 (line in Coconut source)
        if not _coconut_match_check_5:  #556 (line in Coconut source)
            if TYPE_CHECKING:  #556 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #556 (line in Coconut source)
                e = _coconut_sentinel  #556 (line in Coconut source)
            if _coconut_match_args_len == 1:  #556 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0]  #556 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_92, Scientific):  #556 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_fields(_coconut_match_temp_92, Scientific, 'Scientific', 2)  #556 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #556 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_93[1]  #556 (line in Coconut source)
                        if not _coconut_match_kwargs:  #556 (line in Coconut source)
                            _coconut_match_check_5 = True  #556 (line in Coconut source)
            if _coconut_match_check_5:  #556 (line in Coconut source)
                e = _coconut_match_set_name_e  #556 (line in Coconut source)
                if abs(e) > 1024:  #556 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #556 (line in Coconut source)
                        "found a number with exponent {_coconut_format_0}, but it must not be greater than 1024 (or less than -1024)".format(_coconut_format_0=(e)))  #557 (line in Coconut source)
                else:  #556 (line in Coconut source)
                    _coconut_match_check_5 = False  #556 (line in Coconut source)

        if not _coconut_match_check_5:  #559 (line in Coconut source)
            if TYPE_CHECKING:  #559 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #559 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #559 (line in Coconut source)
                n = _coconut_sentinel  #559 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #559 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #559 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_94  #559 (line in Coconut source)
                if not _coconut_match_kwargs:  #559 (line in Coconut source)
                    _coconut_match_check_5 = True  #559 (line in Coconut source)
            if _coconut_match_check_5:  #559 (line in Coconut source)
                n = _coconut_match_set_name_n  #559 (line in Coconut source)

                return _coconut_tail_call_of(Right)(n)  #559 (line in Coconut source)



        if _coconut_match_check_5 is False:  #553 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounded:', _coconut_match_args)  #553 (line in Coconut source)




@_coconut_tco  #562 (line in Coconut source)
def _parse_integral(n: T.Any) -> Either:  #562 (line in Coconut source)
    if isInteger(n):  #563 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(n))  #563 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing Int failed, unexpected floating number {_coconut_format_0}".format(_coconut_format_0=(n)))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_integral)  #562 (line in Coconut source)


if TYPE_CHECKING:  #566 (line in Coconut source)
    @_coconut_tco  #566 (line in Coconut source)
    def _exact(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _Fraction]:  #566 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #566 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #566 (line in Coconut source)
else:  #566 (line in Coconut source)
    @_coconut_tco  #566 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _Fraction]'})  #567 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #566 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #566 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #566 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #566 (line in Coconut source)

        if TYPE_CHECKING:  #566 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #566 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #566 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #566 (line in Coconut source)
        if not _coconut_match_check_6:  #569 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #569 (line in Coconut source)
            if TYPE_CHECKING:  #569 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #569 (line in Coconut source)
                n = _coconut_sentinel  #569 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #569 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #569 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_95, Scientific):  #569 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_95  #569 (line in Coconut source)
                    if not _coconut_match_kwargs:  #569 (line in Coconut source)
                        _coconut_match_check_6 = True  #569 (line in Coconut source)
            if _coconut_match_check_6:  #569 (line in Coconut source)
                n = _coconut_match_set_name_n  #569 (line in Coconut source)

                return (fmap)(_Fraction, _bounded(n))  #569 (line in Coconut source)

        if not _coconut_match_check_6:  #570 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #570 (line in Coconut source)
            if TYPE_CHECKING:  #570 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #570 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #570 (line in Coconut source)
                n = _coconut_sentinel  #570 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #570 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #570 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_96  #570 (line in Coconut source)
                if not _coconut_match_kwargs:  #570 (line in Coconut source)
                    _coconut_match_check_6 = True  #570 (line in Coconut source)
            if _coconut_match_check_6:  #570 (line in Coconut source)
                n = _coconut_match_set_name_n  #570 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(str(n)))  #570 (line in Coconut source)



        if _coconut_match_check_6 is False:  #566 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact:', _coconut_match_args)  #566 (line in Coconut source)




@_coconut_tco  #573 (line in Coconut source)
def _parse_int_type(tp: T.Any, v: Value) -> Either:  #573 (line in Coconut source)
    """Natural, or one of the sized integers of Data.Int and Data.Word."""  #574 (line in Coconut source)
    return _coconut_tail_call_of(_parse(int, v).__bind__)(lambda n:  #575 (line in Coconut source)
        (lambda x: (  #576 (line in Coconut source)
            Right(x) if x is not None and int(x) == n  #577 (line in Coconut source)
            else Left("parsing {_coconut_format_0} failed, value is out of range: {_coconut_format_1}".format(_coconut_format_0=(tp.__name__), _coconut_format_1=(n)))))(  #578 (line in Coconut source)
        (safe_call(tp, n)).result_or(None)))  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_int_type)  #573 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #583 (line in Coconut source)
    if (__coconut_none_coalesce_2__ := next((r for r in (_parse(a, v) for a in args) if (isinstance)(r, Right)), None)) is None:  #584 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #584 (line in Coconut source)
            "parsing {_coconut_format_0} failed, no alternative matched {_coconut_format_1}".format(_coconut_format_0=(_type_name(tp)), _coconut_format_1=(_value_type_name(v))))  #585 (line in Coconut source)
    return __coconut_none_coalesce_2__  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #583 (line in Coconut source)


def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #589 (line in Coconut source)
    return ((fmap)(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"])))  #590 (line in Coconut source)
        if "Left" in items  #591 (line in Coconut source)
        else (fmap)(Right, _at('.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"]))))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #589 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #596 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #597 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping, frozendict)  #598 (line in Coconut source)


if TYPE_CHECKING:  #601 (line in Coconut source)
    @_coconut_tco  #601 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #601 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #601 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #601 (line in Coconut source)
else:  #601 (line in Coconut source)
    @_coconut_tco  #601 (line in Coconut source)
    @_coconut_match_params('1 tp, origin, args, elems', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "elems": 'T.Tuple[Value, ...]', "return": 'Either'})  #602 (line in Coconut source)
    def _parse_array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #601 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #601 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #601 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #601 (line in Coconut source)

        if TYPE_CHECKING:  #601 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #601 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #601 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #601 (line in Coconut source)
        if not _coconut_match_check_7:  #605 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #605 (line in Coconut source)
            if TYPE_CHECKING:  #605 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #605 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #605 (line in Coconut source)
                elem_tp = _coconut_sentinel  #605 (line in Coconut source)
                elems = _coconut_sentinel  #605 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #605 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #605 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_args[2]  #605 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #605 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list) or _coconut.isinstance(_coconut_match_temp_97, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_97) == 2) and (_coconut_match_temp_97[1] == Ellipsis):  #605 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_97[0]  #605 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_98  #605 (line in Coconut source)
                        if not _coconut_match_kwargs:  #605 (line in Coconut source)
                            _coconut_match_check_7 = True  #605 (line in Coconut source)
            if _coconut_match_check_7:  #605 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #605 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #605 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_97, _coconut.str_like_types)):  #605 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_array:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #605 (line in Coconut source)

                return (fmap)(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #605 (line in Coconut source)

        if not _coconut_match_check_7:  #606 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #606 (line in Coconut source)
            if TYPE_CHECKING:  #606 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #606 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #606 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #606 (line in Coconut source)
                args = _coconut_sentinel  #606 (line in Coconut source)
                elems = _coconut_sentinel  #606 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #606 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #606 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #606 (line in Coconut source)
                    _coconut_match_temp_100 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #606 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_99  #606 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_100  #606 (line in Coconut source)
                    if not _coconut_match_kwargs:  #606 (line in Coconut source)
                        _coconut_match_check_7 = True  #606 (line in Coconut source)
            if _coconut_match_check_7:  #606 (line in Coconut source)
                args = _coconut_match_set_name_args  #606 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #606 (line in Coconut source)
                if args and len(args) != len(elems):  #606 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #606 (line in Coconut source)
                        "parsing {_coconut_format_0}-tuple failed, expected an array of length {_coconut_format_1}, but encountered an array of length {_coconut_format_2}".format(_coconut_format_0=(len(args)), _coconut_format_1=(len(args)), _coconut_format_2=(len(elems))))  #607 (line in Coconut source)
                else:  #606 (line in Coconut source)
                    _coconut_match_check_7 = False  #606 (line in Coconut source)

        if not _coconut_match_check_7:  #609 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #609 (line in Coconut source)
            if TYPE_CHECKING:  #609 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #609 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #609 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #609 (line in Coconut source)
                args = _coconut_sentinel  #609 (line in Coconut source)
                elems = _coconut_sentinel  #609 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #609 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #609 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #609 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #609 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_101  #609 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_102  #609 (line in Coconut source)
                    if not _coconut_match_kwargs:  #609 (line in Coconut source)
                        _coconut_match_check_7 = True  #609 (line in Coconut source)
            if _coconut_match_check_7:  #609 (line in Coconut source)
                args = _coconut_match_set_name_args  #609 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #609 (line in Coconut source)

                return (fmap)(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #609 (line in Coconut source)

        if not _coconut_match_check_7:  #610 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #610 (line in Coconut source)
            if TYPE_CHECKING:  #610 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #610 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #610 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #610 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #610 (line in Coconut source)
                origin = _coconut_sentinel  #610 (line in Coconut source)
                args = _coconut_sentinel  #610 (line in Coconut source)
                elems = _coconut_sentinel  #610 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #610 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #610 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #610 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #610 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_103  #610 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_104  #610 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_105  #610 (line in Coconut source)
                if not _coconut_match_kwargs:  #610 (line in Coconut source)
                    _coconut_match_check_7 = True  #610 (line in Coconut source)
            if _coconut_match_check_7:  #610 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #610 (line in Coconut source)
                args = _coconut_match_set_name_args  #610 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #610 (line in Coconut source)

                return (fmap)(  #610 (line in Coconut source)
                    origin if origin in (list, frozenset, set) else list if origin in _SEQUENCES else frozenset,  #611 (line in Coconut source)
                    _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #610 (line in Coconut source)



        if _coconut_match_check_7 is False:  #601 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array:', _coconut_match_args)  #601 (line in Coconut source)




@_coconut_tco  #615 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #615 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at("[{_coconut_format_0}]".format(_coconut_format_0=(i)), _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #615 (line in Coconut source)


if TYPE_CHECKING:  #619 (line in Coconut source)
    @_coconut_tco  #619 (line in Coconut source)
    def fromJSONKey(tp: T.Any, key: str) -> Either:  #619 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #619 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #619 (line in Coconut source)
else:  #619 (line in Coconut source)
    @_coconut_tco  #619 (line in Coconut source)
    @_coconut_match_params('0 tp, key', {"tp": 'T.Any', "key": 'str', "return": 'Either'})  #625 (line in Coconut source)
    def fromJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #619 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #619 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #619 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #619 (line in Coconut source)

        if TYPE_CHECKING:  #619 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #619 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #619 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #619 (line in Coconut source)
        if not _coconut_match_check_8:  #627 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #627 (line in Coconut source)
            if TYPE_CHECKING:  #627 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #627 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #627 (line in Coconut source)
                tp = _coconut_sentinel  #627 (line in Coconut source)
                key = _coconut_sentinel  #627 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #627 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #627 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #627 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_106  #627 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_107  #627 (line in Coconut source)
                if not _coconut_match_kwargs:  #627 (line in Coconut source)
                    _coconut_match_check_8 = True  #627 (line in Coconut source)
            if _coconut_match_check_8:  #627 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #627 (line in Coconut source)
                key = _coconut_match_set_name_key  #627 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__parseJSONKey__"):  #628 (line in Coconut source)

                    return _coconut_tail_call_of(method(type_parts(tp)[0], "__parseJSONKey__"))(key)  #629 (line in Coconut source)
                else:  #628 (line in Coconut source)
                    _coconut_match_check_8 = False  #627 (line in Coconut source)

        if not _coconut_match_check_8:  #630 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #630 (line in Coconut source)
            if TYPE_CHECKING:  #630 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #630 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #630 (line in Coconut source)
                key = _coconut_sentinel  #630 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #630 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #630 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #630 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_108  #630 (line in Coconut source)
                    if not _coconut_match_kwargs:  #630 (line in Coconut source)
                        _coconut_match_check_8 = True  #630 (line in Coconut source)
            if _coconut_match_check_8:  #630 (line in Coconut source)
                key = _coconut_match_set_name_key  #630 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(  #630 (line in Coconut source)
                    key, Left("parsing Bool failed, cannot parse key {_coconut_format_0!r} into Bool".format(_coconut_format_0=(key))))  #631 (line in Coconut source)

        if not _coconut_match_check_8:  #633 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #633 (line in Coconut source)
            if TYPE_CHECKING:  #633 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #633 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #633 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #633 (line in Coconut source)
                tp = _coconut_sentinel  #633 (line in Coconut source)
                key = _coconut_sentinel  #633 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #633 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #633 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #633 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_109  #633 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_110  #633 (line in Coconut source)
                if not _coconut_match_kwargs:  #633 (line in Coconut source)
                    _coconut_match_check_8 = True  #633 (line in Coconut source)
            if _coconut_match_check_8:  #633 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #633 (line in Coconut source)
                key = _coconut_match_set_name_key  #633 (line in Coconut source)
                if (_is_subclass)(tp, int) or tp is float:  #633 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right,  #635 (line in Coconut source)
                        safe_call(tp, key)))  #634 (line in Coconut source)
                        .result_or)(Left("parsing {_coconut_format_0} failed, could not parse key {_coconut_format_1!r}".format(_coconut_format_0=(_haskell_names.get(tp, tp.__name__)), _coconut_format_1=(key))))  #636 (line in Coconut source)
                else:  #633 (line in Coconut source)
                    _coconut_match_check_8 = False  #633 (line in Coconut source)

        if not _coconut_match_check_8:  #638 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #638 (line in Coconut source)
            if TYPE_CHECKING:  #638 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #638 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #638 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #638 (line in Coconut source)
                tp = _coconut_sentinel  #638 (line in Coconut source)
                key = _coconut_sentinel  #638 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #638 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #638 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #638 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_111  #638 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_112  #638 (line in Coconut source)
                if not _coconut_match_kwargs:  #638 (line in Coconut source)
                    _coconut_match_check_8 = True  #638 (line in Coconut source)
            if _coconut_match_check_8:  #638 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #638 (line in Coconut source)
                key = _coconut_match_set_name_key  #638 (line in Coconut source)
                if (_is_subclass)(type_parts(tp)[0], Wrapper):  #638 (line in Coconut source)

                    return ((fmap)(type_parts(tp)[0], fromJSONKey(_wrapped(*type_parts(tp)), key)))  #639 (line in Coconut source)
                else:  #638 (line in Coconut source)
                    _coconut_match_check_8 = False  #638 (line in Coconut source)

        if not _coconut_match_check_8:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #641 (line in Coconut source)
            if TYPE_CHECKING:  #641 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #641 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #641 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #641 (line in Coconut source)
                tp = _coconut_sentinel  #641 (line in Coconut source)
                key = _coconut_sentinel  #641 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #641 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #641 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #641 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_113  #641 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_114  #641 (line in Coconut source)
                if not _coconut_match_kwargs:  #641 (line in Coconut source)
                    _coconut_match_check_8 = True  #641 (line in Coconut source)
            if _coconut_match_check_8:  #641 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #641 (line in Coconut source)
                key = _coconut_match_set_name_key  #641 (line in Coconut source)
                if _is_data(tp):  #641 (line in Coconut source)

                    return _coconut_tail_call_of(_parse)(tp, String(key))  #641 (line in Coconut source)
                else:  #641 (line in Coconut source)
                    _coconut_match_check_8 = False  #641 (line in Coconut source)

        if not _coconut_match_check_8:  #642 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #642 (line in Coconut source)
            if TYPE_CHECKING:  #642 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #642 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #642 (line in Coconut source)
                key = _coconut_sentinel  #642 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #642 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #642 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_115  #642 (line in Coconut source)
                if not _coconut_match_kwargs:  #642 (line in Coconut source)
                    _coconut_match_check_8 = True  #642 (line in Coconut source)
            if _coconut_match_check_8:  #642 (line in Coconut source)
                key = _coconut_match_set_name_key  #642 (line in Coconut source)

                return _coconut_tail_call_of(Right)(key)  #642 (line in Coconut source)



        if _coconut_match_check_8 is False:  #619 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromJSONKey:', _coconut_match_args)  #619 (line in Coconut source)




_haskell_names = {int: "Int", float: "Double"}  #645 (line in Coconut source)


def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #648 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #653 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #654 (line in Coconut source)


    return (fmap)(dict, _sequence(  #649 (line in Coconut source)
        (_at(_key_path(k), (_both)(fromJSONKey(_coconut_where_key_tp_0, k), _parse(_coconut_where_value_tp_0, item)))  #650 (line in Coconut source)
        for k, item in items.items())))  #651 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #648 (line in Coconut source)


@_coconut_tco  #657 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #657 (line in Coconut source)
    if (isinstance)(a, Left):  #658 (line in Coconut source)
        return a  #658 (line in Coconut source)
    if (isinstance)(b, Left):  #658 (line in Coconut source)
        return b  #658 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #657 (line in Coconut source)


@_coconut_tco  #661 (line in Coconut source)
def genericParseJSON(opts: Options, tp: T.Any, v: Value) -> Either:  #661 (line in Coconut source)
    """
    genericParseJSON :: (Generic a, GFromJSON (Rep a)) => Options -> Value -> Parser a
    -- parses a data type, or a union, as opts say
    """  #665 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_1 = type_parts(tp)  #671 (line in Coconut source)


    if (hasattr)(_coconut_where_origin_3, "_fields") and not opts.tagSingleConstructors:  #668 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(opts, _coconut_where_origin_3, _coconut_where_args_1, _coconut_where_origin_3, v)  #667 (line in Coconut source)
    return _coconut_tail_call_of(_parse_variant)(opts, _coconut_where_origin_3, _coconut_where_args_1, _cases(_coconut_where_origin_3) or (_coconut_where_origin_3,), v)  #669 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseJSON)  #661 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def _parse_data(opts: Options, cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any, v: Value) -> Either:  #674 (line in Coconut source)
    """A data type (or a variant of the union owner) from an Object of its fields."""  #675 (line in Coconut source)
    types = field_types(cls, args, owner)  #676 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(types) == 1 and _variant_base(cls) is None:  #677 (line in Coconut source)
        return (fmap)(cls, _parse(types[cls._fields[0]], v))  #678 (line in Coconut source)
    if not (isinstance)(v, Object):  #679 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #680 (line in Coconut source)
    unknown = v.items.keys() - {*map(opts.fieldLabelModifier, types), _tag_field(opts.sumEncoding)}  #681 (line in Coconut source)
    if opts.rejectUnknownFields and unknown:  #682 (line in Coconut source)
        return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, unknown fields: {_coconut_format_1!r}".format(_coconut_format_0=(cls.__name__), _coconut_format_1=(sorted(unknown))))  #683 (line in Coconut source)
    fields = (_parse_field(opts, cls, tp, v.items, name) for name, tp in types.items())  #684 (line in Coconut source)
    return (fmap)(lambda values: cls(*values), _sequence(fields))  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #674 (line in Coconut source)


def _tag_field(encoding: SumEncoding) -> _coconut.typing.Optional[str]:  #688 (line in Coconut source)
    return encoding.tagFieldName if (isinstance)(encoding, TaggedObject) else None  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_field)  #688 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def _parse_field(opts: Options, cls: T.Any, tp: T.Any, items: T.Mapping[str, Value], name: str) -> Either:  #691 (line in Coconut source)
    """The field called name (of type tp) of a cls, from the items of an Object."""  #692 (line in Coconut source)
    label = opts.fieldLabelModifier(name)  #693 (line in Coconut source)
    if label in items:  #694 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(label), _parse(tp, items[label]))  #695 (line in Coconut source)
    if name in cls._field_defaults:  #696 (line in Coconut source)
        return _coconut_tail_call_of(Right)(cls._field_defaults[name])  #697 (line in Coconut source)
    if opts.allowOmittedFields and _is_optional(tp):  #698 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(Just[T.Any], omittedField(tp)).x)  #699 (line in Coconut source)
    return _coconut_tail_call_of(Left)('parsing {_coconut_format_0} failed, key "{_coconut_format_1}" not found'.format(_coconut_format_0=(cls.__name__), _coconut_format_1=(label)))  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #691 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def omittedField(tp: T.Any) -> Maybe:  #703 (line in Coconut source)
    """
    omittedField :: FromJSON a => Maybe a
    -- what a missing field of type tp is, if it can be missing
    """  #707 (line in Coconut source)
    if not _is_optional(tp):  #708 (line in Coconut source)
        return nothing  #708 (line in Coconut source)
    return _coconut_tail_call_of(Just)(nothing if type_parts(tp)[0] in (Maybe, Just) else None)  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omittedField)  #703 (line in Coconut source)


@_coconut_tco  #711 (line in Coconut source)
def _parse_variant(  #711 (line in Coconut source)
    opts: Options, base: T.Any, args: T.Tuple[T.Any, ...], classes: T.Tuple[T.Any, ...], v: Value  #712 (line in Coconut source)
    ) -> Either:  #713 (line in Coconut source)
    """A union, by the name of its variant, however opts say that's written."""  #714 (line in Coconut source)
    variants = {opts.constructorTagModifier(cls.__name__): cls for cls in classes}  #715 (line in Coconut source)
    if opts.allNullaryToStringTag and _all_nullary(base) and (isinstance)(v, String) and v.text in variants:  #716 (line in Coconut source)
        return _coconut_tail_call_of(Right)(variants[v.text]())  #717 (line in Coconut source)
    if (isinstance)(opts.sumEncoding, UntaggedValue):  #718 (line in Coconut source)
        return _coconut_tail_call_of(_parse_untagged)(opts, base, args, variants, v)  #719 (line in Coconut source)
    _coconut_case_match_to_3 = _untag(opts.sumEncoding, v)  #720 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #721 (line in Coconut source)
    if TYPE_CHECKING:  #721 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #721 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #721 (line in Coconut source)
        name = _coconut_sentinel  #721 (line in Coconut source)
        contents = _coconut_sentinel  #721 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #721 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_3[0]  #721 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_case_match_to_3[1]  #721 (line in Coconut source)
        _coconut_case_match_check_3 = True  #721 (line in Coconut source)
    if _coconut_case_match_check_3:  #721 (line in Coconut source)
        name = _coconut_match_set_name_name  #721 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #721 (line in Coconut source)
    if _coconut_case_match_check_3 and not (name in variants):  #721 (line in Coconut source)
        _coconut_case_match_check_3 = False  #721 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #721 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (name, contents) if name in variants:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #721 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #721 (line in Coconut source)
        if TYPE_CHECKING:  #721 (line in Coconut source)
            assert name in variants  #721 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(  #722 (line in Coconut source)
            opts, variants[name], args, base, contents if variants[name]._fields else emptyObject)  #723 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #725 (line in Coconut source)
        return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected one of the tags {_coconut_format_1!r}".format(_coconut_format_0=(base.__name__), _coconut_format_1=(sorted(variants))))  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #711 (line in Coconut source)


if TYPE_CHECKING:  #729 (line in Coconut source)
    def _untag(encoding: SumEncoding, v: Value) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]:  #729 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #729 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #729 (line in Coconut source)
else:  #729 (line in Coconut source)
    @_coconut_match_params('2 encoding, v', {"encoding": 'SumEncoding', "v": 'Value', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]'})  #729 (line in Coconut source)
    def _untag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #729 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #729 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #729 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #729 (line in Coconut source)

        if TYPE_CHECKING:  #729 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #729 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #729 (line in Coconut source)
        if not _coconut_match_check_9:  #732 (line in Coconut source)
            if TYPE_CHECKING:  #732 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_sentinel  #732 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #732 (line in Coconut source)
                tag = _coconut_sentinel  #732 (line in Coconut source)
                items = _coconut_sentinel  #732 (line in Coconut source)
            if _coconut_match_args_len == 2:  #732 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[0]  #732 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[1]  #732 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_116, TaggedObject)) and (_coconut.isinstance(_coconut_match_temp_117, Object)):  #732 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_temp_116 if _coconut_type(_coconut_match_temp_116) is TaggedObject and _coconut.len(_coconut_match_temp_116) == 2 else _coconut_match_data_fields(_coconut_match_temp_116, TaggedObject, 'TaggedObject', 2)  #732 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_temp_117 if _coconut_type(_coconut_match_temp_117) is Object and _coconut.len(_coconut_match_temp_117) == 1 else _coconut_match_data_fields(_coconut_match_temp_117, Object, 'Object', 1)  #732 (line in Coconut source)
                    if (_coconut_match_temp_118 is not None) and (_coconut_match_temp_119 is not None):  #732 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_118[0]  #732 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_119[0]  #732 (line in Coconut source)
                        if not _coconut_match_kwargs:  #732 (line in Coconut source)
                            _coconut_match_check_9 = True  #732 (line in Coconut source)
            if _coconut_match_check_9:  #732 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #732 (line in Coconut source)
                items = _coconut_match_set_name_items  #732 (line in Coconut source)
                if tag in items and (isinstance)(items[tag], String):  #732 (line in Coconut source)

                    return (items[tag].text, Object(items))  #733 (line in Coconut source)
                else:  #732 (line in Coconut source)
                    _coconut_match_check_9 = False  #732 (line in Coconut source)

        if not _coconut_match_check_9:  #734 (line in Coconut source)
            if TYPE_CHECKING:  #734 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #734 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #734 (line in Coconut source)
                items = _coconut_sentinel  #734 (line in Coconut source)
            if _coconut_match_args_len == 2:  #734 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[0]  #734 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[1]  #734 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_120, ObjectWithSingleField)) and (_coconut.isinstance(_coconut_match_temp_121, Object)):  #734 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_temp_120 if _coconut_type(_coconut_match_temp_120) is ObjectWithSingleField and _coconut.len(_coconut_match_temp_120) == 0 else _coconut_match_data_fields(_coconut_match_temp_120, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #734 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_temp_121 if _coconut_type(_coconut_match_temp_121) is Object and _coconut.len(_coconut_match_temp_121) == 1 else _coconut_match_data_fields(_coconut_match_temp_121, Object, 'Object', 1)  #734 (line in Coconut source)
                    if (_coconut_match_temp_122 is not None) and (_coconut_match_temp_123 is not None):  #734 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_123[0]  #734 (line in Coconut source)
                        if not _coconut_match_kwargs:  #734 (line in Coconut source)
                            _coconut_match_check_9 = True  #734 (line in Coconut source)
            if _coconut_match_check_9:  #734 (line in Coconut source)
                items = _coconut_match_set_name_items  #734 (line in Coconut source)
                if len(items) == 1:  #734 (line in Coconut source)

                    return tuple(items.items())[0]  #734 (line in Coconut source)
                else:  #734 (line in Coconut source)
                    _coconut_match_check_9 = False  #734 (line in Coconut source)

        if not _coconut_match_check_9:  #735 (line in Coconut source)
            if TYPE_CHECKING:  #735 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #735 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #735 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_sentinel  #735 (line in Coconut source)
                name = _coconut_sentinel  #735 (line in Coconut source)
                contents = _coconut_sentinel  #735 (line in Coconut source)
            if _coconut_match_args_len == 2:  #735 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0]  #735 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[1]  #735 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_124, TwoElemArray)) and (_coconut.isinstance(_coconut_match_temp_125, Array)):  #735 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_temp_124 if _coconut_type(_coconut_match_temp_124) is TwoElemArray and _coconut.len(_coconut_match_temp_124) == 0 else _coconut_match_data_fields(_coconut_match_temp_124, TwoElemArray, 'TwoElemArray', 0)  #735 (line in Coconut source)
                    _coconut_match_temp_127 = _coconut_match_temp_125 if _coconut_type(_coconut_match_temp_125) is Array and _coconut.len(_coconut_match_temp_125) == 1 else _coconut_match_data_fields(_coconut_match_temp_125, Array, 'Array', 1)  #735 (line in Coconut source)
                    if (_coconut_match_temp_126 is not None) and (_coconut_match_temp_127 is not None):  #735 (line in Coconut source)
                        _coconut_match_temp_128 = _coconut_match_temp_127[0]  #735 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_128, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_128, _coconut.list) or _coconut.isinstance(_coconut_match_temp_128, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_128) == 2):  #735 (line in Coconut source)
                            _coconut_match_temp_129 = _coconut_match_temp_128[0]  #735 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_128[1]  #735 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_129, String):  #735 (line in Coconut source)
                                _coconut_match_temp_130 = _coconut_match_temp_129 if _coconut_type(_coconut_match_temp_129) is String and _coconut.len(_coconut_match_temp_129) == 1 else _coconut_match_data_fields(_coconut_match_temp_129, String, 'String', 1)  #735 (line in Coconut source)
                                if _coconut_match_temp_130 is not None:  #735 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_130[0]  #735 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #735 (line in Coconut source)
                                        _coconut_match_check_9 = True  #735 (line in Coconut source)
            if _coconut_match_check_9:  #735 (line in Coconut source)
                name = _coconut_match_set_name_name  #735 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #735 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_128, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_128, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_128, _coconut.str_like_types)):  #735 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _untag:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #735 (line in Coconut source)

                return (name, contents)  #735 (line in Coconut source)

        if not _coconut_match_check_9:  #736 (line in Coconut source)
            if TYPE_CHECKING:  #736 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #736 (line in Coconut source)
            if _coconut_match_args_len == 2:  #736 (line in Coconut source)
                if not _coconut_match_kwargs:  #736 (line in Coconut source)
                    _coconut_match_check_9 = True  #736 (line in Coconut source)
            if _coconut_match_check_9:  #736 (line in Coconut source)

                return None  #736 (line in Coconut source)



        if _coconut_match_check_9 is False:  #729 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _untag:', _coconut_match_args)  #729 (line in Coconut source)




@_coconut_tco  #739 (line in Coconut source)
def _parse_untagged(  #739 (line in Coconut source)
    opts: Options, base: T.Any, args: T.Tuple[T.Any, ...], variants: T.Mapping[str, T.Any], v: Value  #740 (line in Coconut source)
    ) -> Either:  #741 (line in Coconut source)
    """The first variant that v can be."""  #742 (line in Coconut source)
    _coconut_where_results_0 = (  #744 (line in Coconut source)
        _parse_data(opts, cls, args, base, v) if cls._fields  #745 (line in Coconut source)
        else Right(cls()) if v == String(name) else Left(name)  #746 (line in Coconut source)
        for name, cls in variants.items())  #747 (line in Coconut source)
    _coconut_where_successes_0 = (result for result in _coconut_where_results_0 if (isinstance)(result, Right))  #749 (line in Coconut source)


    if (__coconut_none_coalesce_3__ := next(_coconut_where_successes_0, None)) is None:  #743 (line in Coconut source)
        return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, no variant matched {_coconut_format_1}".format(_coconut_format_0=(base.__name__), _coconut_format_1=(_value_type_name(v))))  #743 (line in Coconut source)
    return __coconut_none_coalesce_3__  #743 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_untagged)  #739 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #755 (line in Coconut source)
class _Deriver(T.Protocol):  #752 (line in Coconut source)
    """A decorator that returns the type it's given."""  #753 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_0, /) -> _coconut_typevar_A_0:  #755 (line in Coconut source)
        ...  #755 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #755 (line in Coconut source)

def deriveJSON(opts: Options) -> _Deriver:  #758 (line in Coconut source)
    """
    deriveJSON :: Options -> Name -> Q [Dec]
    -- (from Data.Aeson.TH) a decorator for a data type, or a function to
    --  call on a union, that makes it convert to and from JSON as opts say:
    --      instance ToJSON a where toJSON = genericToJSON opts
    --      instance FromJSON a where parseJSON = genericParseJSON opts
    """  #765 (line in Coconut source)
    return _coconut_partial(_derive_json, opts)  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveJSON)  #758 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #769 (line in Coconut source)

def _derive_json(opts: Options, tp: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #769 (line in Coconut source)
    @instance(tp)  #770 (line in Coconut source)
    class _Derived():  #771 (line in Coconut source)
        @_coconut_tco  #772 (line in Coconut source)
        def __toJSON__(self) -> Value:  #772 (line in Coconut source)
            return _coconut_tail_call_of(genericToJSON)(opts, self)  #772 (line in Coconut source)


        @classmethod  #774 (line in Coconut source)
        @_coconut_tco  #775 (line in Coconut source)
        def __parseJSON__(cls, v: Value, *args: T.Any) -> Either:  #775 (line in Coconut source)
            return _coconut_tail_call_of(genericParseJSON)(opts, T.cast(T.Any, cls)[args] if args else cls, v)  #776 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Value": lambda: Value, "T": lambda: T, "Either": lambda: Either})  #776 (line in Coconut source)

    return tp  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_json)  #769 (line in Coconut source)


@_coconut_tco  #781 (line in Coconut source)
def fromJSON(tp: T.Any, v: Value) -> Result:  #781 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #784 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #781 (line in Coconut source)


@_coconut_tco  #788 (line in Coconut source)
def parseJSON(tp: T.Any, v: Value) -> Either:  #788 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #792 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #788 (line in Coconut source)


@_coconut_tco  #796 (line in Coconut source)
def _float_or_exact(s: str) -> _coconut.typing.Union[float, Scientific]:  #796 (line in Coconut source)
    """The number that s is, as a float if that has the same digits."""  #797 (line in Coconut source)
    near = float(s)  #798 (line in Coconut source)
# (every number of up to 15 digits does)
    if len(s) <= 16 and 1e-300 < abs(near) < 1e300:  #800 (line in Coconut source)
        return near  #801 (line in Coconut source)
    exact = T.cast(Just[Scientific], _from_text(s)).x  #802 (line in Coconut source)
    if near == 0 and not exact:  #803 (line in Coconut source)
        return near  #803 (line in Coconut source)
    return _coconut_tail_call_of(_simplest)(exact)  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_or_exact)  #796 (line in Coconut source)


@_coconut_tco  #806 (line in Coconut source)
def _loads(s: _coconut.typing.Union[bytes, str]) -> Either[str, Value]:  #806 (line in Coconut source)
    """The Value for some JSON, or what's wrong with it."""  #807 (line in Coconut source)
    try:  #808 (line in Coconut source)
        plain = _json.loads(s, parse_constant=_no_constant, parse_float=_float_or_exact)  #809 (line in Coconut source)
    except ValueError as err:  #810 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #811 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_from_plain(plain))  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loads)  #806 (line in Coconut source)


def _no_constant(name: str) -> T.NoReturn:  #815 (line in Coconut source)
    raise ValueError("{_coconut_format_0} isn't JSON".format(_coconut_format_0=(name)))  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_constant)  #815 (line in Coconut source)


@_coconut_tco  #819 (line in Coconut source)
def eitherDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Either:  #819 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #822 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_loads(s).__bind__(_coconut_partial(_parse, tp)))  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #819 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #826 (line in Coconut source)
# aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #828 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #828 (line in Coconut source)
    return result  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #826 (line in Coconut source)


@_coconut_tco  #831 (line in Coconut source)
def decode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Maybe:  #831 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #834 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #831 (line in Coconut source)


decodeStrict = decode  #838 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #839 (line in Coconut source)
decodeStrictText = decode  #840 (line in Coconut source)
eitherDecodeStrictText = eitherDecode  #841 (line in Coconut source)
# (the versions with a prime parse eagerly, as these always do)
decode_ = decode  #843 (line in Coconut source)
eitherDecode_ = eitherDecode  #844 (line in Coconut source)
decodeStrict_ = decode  #845 (line in Coconut source)
eitherDecodeStrict_ = eitherDecode  #846 (line in Coconut source)


class AesonException(Exception):  #849 (line in Coconut source)
    """
    newtype AesonException = AesonException String
    -- what throwDecode throws
    """  #853 (line in Coconut source)


@_coconut_tco  #856 (line in Coconut source)
def throwDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> T.Any:  #856 (line in Coconut source)
    """
    throwDecode :: (FromJSON a, MonadThrow m) => ByteString -> m a
    """  #859 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: pure(r.x) if (isinstance)(r, Right) else throwM(AesonException(r.x)))))(eitherDecode(tp, s))  #860 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwDecode)  #856 (line in Coconut source)


throwDecodeStrict = throwDecode  #863 (line in Coconut source)
throwDecodeStrictText = throwDecode  #864 (line in Coconut source)


@_coconut_tco  #867 (line in Coconut source)
def encodeFile(path: str, x: T.Any) -> IO[Unit]:  #867 (line in Coconut source)
    """
    encodeFile :: ToJSON a => FilePath -> a -> IO ()
    """  #870 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, encode(x)))  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #867 (line in Coconut source)


def _write_file(path: str, contents: bytes) -> Unit:  #874 (line in Coconut source)
    with open(path, "wb") as handle:  #875 (line in Coconut source)
        handle.write(contents)  #876 (line in Coconut source)
    return ()  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #874 (line in Coconut source)


def _read_file(path: str) -> bytes:  #880 (line in Coconut source)
    with open(path, "rb") as handle:  #881 (line in Coconut source)
        return handle.read()  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #880 (line in Coconut source)


@_coconut_tco  #885 (line in Coconut source)
def decodeFileStrict(tp: T.Any, path: str) -> IO[Maybe]:  #885 (line in Coconut source)
    """
    decodeFileStrict :: FromJSON a => FilePath -> IO (Maybe a)
    """  #888 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: decode(tp, _read_file(path)))  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileStrict)  #885 (line in Coconut source)


@_coconut_tco  #892 (line in Coconut source)
def eitherDecodeFileStrict(tp: T.Any, path: str) -> IO[Either]:  #892 (line in Coconut source)
    """
    eitherDecodeFileStrict :: FromJSON a => FilePath -> IO (Either String a)
    """  #895 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: eitherDecode(tp, _read_file(path)))  #896 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecodeFileStrict)  #892 (line in Coconut source)


decodeFileStrict_ = decodeFileStrict  #899 (line in Coconut source)
eitherDecodeFileStrict_ = eitherDecodeFileStrict  #900 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #906 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #906 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #909 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #910 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #906 (line in Coconut source)


@_coconut_tco  #913 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #913 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #916 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #917 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #913 (line in Coconut source)


@_coconut_tco  #920 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #920 (line in Coconut source)
    if (isinstance)(v, kind):  #921 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #921 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #921 (line in Coconut source)
        "parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(name), _coconut_format_1=(kind.__name__), _coconut_format_2=(_value_type_name(v))))  #922 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #920 (line in Coconut source)


@_coconut_tco  #926 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #926 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #929 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #926 (line in Coconut source)


@_coconut_tco  #933 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #933 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #936 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #933 (line in Coconut source)


@_coconut_tco  #940 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #940 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #943 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #944 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #940 (line in Coconut source)


@_coconut_tco  #947 (line in Coconut source)
def withScientific(name: str, func: _coconut.typing.Callable[[_coconut.typing.Union[int, float, Scientific]], Either], v: Value) -> Either:  #947 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #950 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #947 (line in Coconut source)


@_coconut_tco  #954 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #954 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #957 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #958 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #954 (line in Coconut source)


@_coconut_tco  #961 (line in Coconut source)
def withEmbeddedJSON(name: str, func: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #961 (line in Coconut source)
    """
    withEmbeddedJSON :: String -> (Value -> Parser a) -> Value -> Parser a
    -- for a String that itself holds JSON
    """  #965 (line in Coconut source)
    return _coconut_tail_call_of(withText)(name, lambda s: _loads(s).__bind__(func), v)  #966 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEmbeddedJSON)  #961 (line in Coconut source)


@_coconut_tco  #969 (line in Coconut source)
def typeMismatch(expected: str, v: Value) -> Either:  #969 (line in Coconut source)
    """
    typeMismatch :: String -> Value -> Parser a
    -- fails, saying what kind of JSON value was expected instead of v
    """  #973 (line in Coconut source)
    return _coconut_tail_call_of(Left)("expected {_coconut_format_0}, but encountered {_coconut_format_1}".format(_coconut_format_0=(expected), _coconut_format_1=(_value_type_name(v))))  #974 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeMismatch)  #969 (line in Coconut source)


@_coconut_tco  #977 (line in Coconut source)
def unexpected(v: Value) -> Either:  #977 (line in Coconut source)
    """
    unexpected :: Value -> Parser a
    """  #980 (line in Coconut source)
    return _coconut_tail_call_of(Left)("unexpected {_coconut_format_0}".format(_coconut_format_0=(_value_type_name(v))))  #981 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #977 (line in Coconut source)


@_coconut_tco  #984 (line in Coconut source)
def parseFail(msg: str) -> Either:  #984 (line in Coconut source)
    """
    parseFail :: String -> Parser a
    """  #987 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #988 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFail)  #984 (line in Coconut source)


@_coconut_tco  #991 (line in Coconut source)
def modifyFailure(func: _coconut.typing.Callable[[str], str], parser: Either) -> Either:  #991 (line in Coconut source)
    """
    modifyFailure :: (String -> String) -> Parser a -> Parser a
    -- changes the message of a failure (but not where it happened)
    """  #995 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_msg_0 = _split_path(parser.x) if (isinstance)(parser, Left) else ("", "")  #997 (line in Coconut source)


    if (isinstance)(parser, Left):  #996 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_path_0 + (": " if _coconut_where_path_0 else "") + func(_coconut_where_msg_0))  #996 (line in Coconut source)
    return parser  #996 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyFailure)  #991 (line in Coconut source)


def _split_path(msg: str) -> (_coconut.typing.Tuple[str, str]):  #1000 (line in Coconut source)
    """Where a failure happened, and its message."""  #1001 (line in Coconut source)
    _coconut_where_found_0 = _re.match(r"((?:\.\w+|\[\d+\]|\['.*?'\])+): (.*)", msg, _re.DOTALL)  #1003 (line in Coconut source)


    return (_coconut_where_found_0.group(1), _coconut_where_found_0.group(2)) if _coconut_where_found_0 else ("", msg)  #1002 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path)  #1000 (line in Coconut source)


@_coconut_tco  #1006 (line in Coconut source)
def prependFailure(prefix: str, parser: Either) -> Either:  #1006 (line in Coconut source)
    """
    prependFailure :: String -> Parser a -> Parser a
    """  #1009 (line in Coconut source)
    return _coconut_tail_call_of(modifyFailure)((_coconut_left_section(_coconut.operator.add, prefix)), parser)  #1010 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependFailure)  #1006 (line in Coconut source)


class _coconut_union_JSONPathElement(_coconut.union_base):  #1013 (line in Coconut source)
    """
    data JSONPathElement = Key Key | Index Int
    """  #1016 (line in Coconut source)
    __slots__ = ()  #1013 (line in Coconut source)
    if TYPE_CHECKING:  #1013 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Key], _coconut.typing.Type[Index]], ...]]'  #1013 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_JSONPathElement]]'  #1013 (line in Coconut source)
    else:  #1013 (line in Coconut source)
        _coconut_union_variants = ('Key', 'Index')  #1013 (line in Coconut source)
_coconut.class_named(_coconut_py_str('JSONPathElement'))(_coconut_union_JSONPathElement)  #1013 (line in Coconut source)
class Key(_coconut_union_JSONPathElement, _coconut.typing.NamedTuple("Key", [("key", 'str')]), _coconut.union_variant):  #1017 (line in Coconut source)
    __slots__ = ()  #1017 (line in Coconut source)
    _coconut_is_data = True  #1017 (line in Coconut source)
    __match_args__ = ('key',)  #1017 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1017 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1017 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1017 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1017 (line in Coconut source)
    def __eq__(self, other):  #1017 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1017 (line in Coconut source)
    def __hash__(self):  #1017 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1017 (line in Coconut source)
    if not TYPE_CHECKING:  #1017 (line in Coconut source)
        key: str  #1017 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1017 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1017 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1017 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1017 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1017 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #1017 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1017 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #1017 (line in Coconut source)
class Index(_coconut_union_JSONPathElement, _coconut.typing.NamedTuple("Index", [("index", 'int')]), _coconut.union_variant):  #1018 (line in Coconut source)
    __slots__ = ()  #1018 (line in Coconut source)
    _coconut_is_data = True  #1018 (line in Coconut source)
    __match_args__ = ('index',)  #1018 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1018 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1018 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1018 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1018 (line in Coconut source)
    def __eq__(self, other):  #1018 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1018 (line in Coconut source)
    def __hash__(self):  #1018 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1018 (line in Coconut source)
    if not TYPE_CHECKING:  #1018 (line in Coconut source)
        index: int  #1018 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1018 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1018 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1018 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1018 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1018 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #1018 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1018 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #1018 (line in Coconut source)


if TYPE_CHECKING:  #1013 (line in Coconut source)
    JSONPathElement = Key | Index  #1013 (line in Coconut source)
else:  #1013 (line in Coconut source)
    _coconut_union_JSONPathElement.__union_variants__ = (Key, Index)  #1013 (line in Coconut source)
    _coconut_union_JSONPathElement.__union__ = _coconut_union_JSONPathElement  #1013 (line in Coconut source)
    JSONPathElement = _coconut_union_JSONPathElement  #1013 (line in Coconut source)

if TYPE_CHECKING:  #1021 (line in Coconut source)
    @_coconut_tco  #1021 (line in Coconut source)
    def _element_path(elem: JSONPathElement) -> str:  #1021 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1021 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(elem: JSONPathElement) -> None:  #1021 (line in Coconut source)
        if _coconut.isinstance(elem, Key) or _coconut.isinstance(elem, Index):  #1021 (line in Coconut source)
            pass  #1021 (line in Coconut source)
        else:  #1021 (line in Coconut source)
            _coconut.match_must_be_total(elem)  #1021 (line in Coconut source)

else:  #1021 (line in Coconut source)
    @_coconut_tco  #1021 (line in Coconut source)
    @_coconut_match_params('1 elem', {"elem": 'JSONPathElement', "return": 'str'})  #1022 (line in Coconut source)
    def _element_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1021 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #1021 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1021 (line in Coconut source)

        if TYPE_CHECKING:  #1021 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1021 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1021 (line in Coconut source)
        if not _coconut_match_check_10:  #1023 (line in Coconut source)
            if TYPE_CHECKING:  #1023 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #1023 (line in Coconut source)
                key = _coconut_sentinel  #1023 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1023 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[0]  #1023 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_131, Key):  #1023 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_temp_131 if _coconut_type(_coconut_match_temp_131) is Key and _coconut.len(_coconut_match_temp_131) == 1 else _coconut_match_data_fields(_coconut_match_temp_131, Key, 'Key', 1)  #1023 (line in Coconut source)
                    if _coconut_match_temp_132 is not None:  #1023 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_132[0]  #1023 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1023 (line in Coconut source)
                            _coconut_match_check_10 = True  #1023 (line in Coconut source)
            if _coconut_match_check_10:  #1023 (line in Coconut source)
                key = _coconut_match_set_name_key  #1023 (line in Coconut source)

                return _coconut_tail_call_of(_key_path)(key)  #1023 (line in Coconut source)

        if not _coconut_match_check_10:  #1024 (line in Coconut source)
            if TYPE_CHECKING:  #1024 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1024 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #1024 (line in Coconut source)
                i = _coconut_sentinel  #1024 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1024 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[0]  #1024 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_133, Index):  #1024 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_match_temp_133 if _coconut_type(_coconut_match_temp_133) is Index and _coconut.len(_coconut_match_temp_133) == 1 else _coconut_match_data_fields(_coconut_match_temp_133, Index, 'Index', 1)  #1024 (line in Coconut source)
                    if _coconut_match_temp_134 is not None:  #1024 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_134[0]  #1024 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1024 (line in Coconut source)
                            _coconut_match_check_10 = True  #1024 (line in Coconut source)
            if _coconut_match_check_10:  #1024 (line in Coconut source)
                i = _coconut_match_set_name_i  #1024 (line in Coconut source)

                return "[{_coconut_format_0}]".format(_coconut_format_0=(i))  #1024 (line in Coconut source)



        if _coconut_match_check_10 is False:  #1021 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _element_path:', _coconut_match_args)  #1021 (line in Coconut source)




@_coconut_tco  #1027 (line in Coconut source)
def withPath(parser: Either, elem: JSONPathElement) -> Either:  #1027 (line in Coconut source)
    """
    (<?>) :: Parser a -> JSONPathElement -> Parser a
    -- adds where in a value parser was parsing to its error message
    """  #1031 (line in Coconut source)
    return _coconut_tail_call_of(_at)(_element_path(elem), parser)  #1032 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPath)  #1027 (line in Coconut source)


_coconut_op_U3c_U3f_U3e = withPath  #1036 (line in Coconut source)


@_coconut_tco  #1039 (line in Coconut source)
def formatRelativePath(path: _coconut.typing.Iterable[JSONPathElement]) -> str:  #1039 (line in Coconut source)
    """
    formatRelativePath :: JSONPath -> String
    """  #1042 (line in Coconut source)
    return _coconut_tail_call_of(("".join))(  #1043 (line in Coconut source)
        (map)(_element_path, path))  #1045 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatRelativePath)  #1039 (line in Coconut source)


def formatPath(path: _coconut.typing.Iterable[JSONPathElement]) -> str:  #1050 (line in Coconut source)
    """
    formatPath :: JSONPath -> String
    -- formatPath([Key("a"), Index(0)]) == "$.a[0]"
    """  #1054 (line in Coconut source)
    return "$" + formatRelativePath(path)  #1055 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatPath)  #1050 (line in Coconut source)


def formatError(path: _coconut.typing.Iterable[JSONPathElement], msg: str) -> str:  #1058 (line in Coconut source)
    """
    formatError :: JSONPath -> String -> String
    """  #1061 (line in Coconut source)
    return "Error in {_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(formatPath(path)), _coconut_format_1=(msg))  #1062 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatError)  #1058 (line in Coconut source)


@_coconut_tco  #1065 (line in Coconut source)
def explicitParseField(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1065 (line in Coconut source)
    """
    explicitParseField :: (Value -> Parser a) -> Object -> Key -> Parser a
    -- the key's value, parsed with parser
    """  #1069 (line in Coconut source)
    if key in obj:  #1070 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(key), parser(obj[key]))  #1070 (line in Coconut source)
    return _coconut_tail_call_of(Left)('key "{_coconut_format_0}" not found'.format(_coconut_format_0=(key)))  #1070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseField)  #1065 (line in Coconut source)


@_coconut_tco  #1073 (line in Coconut source)
def explicitParseFieldMaybe(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1073 (line in Coconut source)
    """
    explicitParseFieldMaybe :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1077 (line in Coconut source)
    if (isinstance)(obj.get(key), Null):  #1078 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #1078 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(parser, obj, key)  #1078 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe)  #1073 (line in Coconut source)


@_coconut_tco  #1081 (line in Coconut source)
def explicitParseFieldMaybe_(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1081 (line in Coconut source)
    """
    explicitParseFieldMaybe' :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing
    """  #1085 (line in Coconut source)
    if key in obj:  #1086 (line in Coconut source)
        return (fmap)(Just, explicitParseField(parser, obj, key))  #1086 (line in Coconut source)
    return _coconut_tail_call_of(Right)(nothing)  #1086 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe_)  #1081 (line in Coconut source)


@_coconut_tco  #1089 (line in Coconut source)
def field(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #1089 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #1093 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseField)(_coconut_partial(_parse, tp), obj, key)  #1094 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #1089 (line in Coconut source)


@_coconut_tco  #1097 (line in Coconut source)
def fieldMaybe(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #1097 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1101 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe)(_coconut_partial(_parse, tp), obj, key)  #1102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #1097 (line in Coconut source)


@_coconut_tco  #1105 (line in Coconut source)
def fieldMaybe_(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #1105 (line in Coconut source)
    """
    (.:!) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing (a null has to parse as a tp)
    """  #1109 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(_coconut_partial(_parse, tp), obj, key)  #1110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe_)  #1105 (line in Coconut source)


@_coconut_tco  #1113 (line in Coconut source)
def fieldOmit(obj: T.Mapping[str, Value], key: str, tp: T.Any) -> Either:  #1113 (line in Coconut source)
    """
    (.:?=) :: FromJSON a => Object -> Key -> Parser a
    -- the omittedField of tp if the key is missing or null
    """  #1117 (line in Coconut source)
    _coconut_case_match_to_4 = omittedField(tp)  #1118 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #1119 (line in Coconut source)
    if TYPE_CHECKING:  #1119 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #1119 (line in Coconut source)
        _coconut_match_set_name_default = _coconut_sentinel  #1119 (line in Coconut source)
        default = _coconut_sentinel  #1119 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Just):  #1119 (line in Coconut source)
        _coconut_match_temp_135 = _coconut_match_fields(_coconut_case_match_to_4, Just, 'Just', 1)  #1119 (line in Coconut source)
        if _coconut_match_temp_135 is not None:  #1119 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_135[0]  #1119 (line in Coconut source)
            _coconut_case_match_check_4 = True  #1119 (line in Coconut source)
    if _coconut_case_match_check_4:  #1119 (line in Coconut source)
        default = _coconut_match_set_name_default  #1119 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #1119 (line in Coconut source)
        return (fmap)(lambda m: m.x if (isinstance)(m, Just) else default, fieldMaybe(obj, key, tp))  #1119 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #1120 (line in Coconut source)
        if TYPE_CHECKING:  #1120 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1120 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #1120 (line in Coconut source)
            _coconut_match_temp_136 = _coconut_match_fields(_coconut_case_match_to_4, Nothing, 'Nothing', 0)  #1120 (line in Coconut source)
            if _coconut_match_temp_136 is not None:  #1120 (line in Coconut source)
                _coconut_case_match_check_4 = True  #1120 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #1120 (line in Coconut source)
            return _coconut_tail_call_of(field)(obj, key, tp)  #1120 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #1118 (line in Coconut source)
        if TYPE_CHECKING:  #1118 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #1118 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Just) or _coconut.isinstance(_coconut_case_match_to_4, Nothing):  #1118 (line in Coconut source)
                _coconut.match_already_handled()  #1118 (line in Coconut source)
            else:  #1118 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #1118 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #1118 (line in Coconut source)

    raise _coconut_MatchError('match omittedField(tp):', _coconut_case_match_to_4)  #1118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldOmit)  #1113 (line in Coconut source)


parseField = field  #1123 (line in Coconut source)
parseFieldMaybe = fieldMaybe  #1124 (line in Coconut source)
parseFieldMaybe_ = fieldMaybe_  #1125 (line in Coconut source)
parseFieldOmit = fieldOmit  #1126 (line in Coconut source)


@_coconut_tco  #1129 (line in Coconut source)
def parseIndexedJSON(parser: _coconut.typing.Callable[[Value], Either], i: int, v: Value) -> Either:  #1129 (line in Coconut source)
    """
    parseIndexedJSON :: (Value -> Parser a) -> Int -> Value -> Parser a
    -- parses an element of an Array, adding its index to an error
    """  #1133 (line in Coconut source)
    return _coconut_tail_call_of(_at)("[{_coconut_format_0}]".format(_coconut_format_0=(i)), parser(v))  #1134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIndexedJSON)  #1129 (line in Coconut source)


@_coconut_tco  #1137 (line in Coconut source)
def listParser(parser: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1137 (line in Coconut source)
    """
    listParser :: (Value -> Parser a) -> Value -> Parser [a]
    """  #1140 (line in Coconut source)
    return _coconut_tail_call_of(withArray)("[]", lambda xs: _sequence((parseIndexedJSON(parser, i, x) for i, x in enumerate(xs))), v)  #1141 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(listParser)  #1137 (line in Coconut source)


def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #1147 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #1151 (line in Coconut source)
    return (fmap)(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #1152 (line in Coconut source)


# Instances for the prelude's own types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #1147 (line in Coconut source)


@_coconut_tco  #1158 (line in Coconut source)
def _parse_text(name: str, parser: _coconut.typing.Callable[[str], Maybe[T.Any]], text: str) -> Either:  #1158 (line in Coconut source)
    _coconut_case_match_to_5 = parser(text)  #1159 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1160 (line in Coconut source)
    if TYPE_CHECKING:  #1160 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1160 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1160 (line in Coconut source)
        x = _coconut_sentinel  #1160 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #1160 (line in Coconut source)
        _coconut_match_temp_137 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  #1160 (line in Coconut source)
        if _coconut_match_temp_137 is not None:  #1160 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_137[0]  #1160 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1160 (line in Coconut source)
    if _coconut_case_match_check_5:  #1160 (line in Coconut source)
        x = _coconut_match_set_name_x  #1160 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1160 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #1160 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1161 (line in Coconut source)
        if TYPE_CHECKING:  #1161 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1161 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1161 (line in Coconut source)
            _coconut_match_temp_138 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  #1161 (line in Coconut source)
            if _coconut_match_temp_138 is not None:  #1161 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1161 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1161 (line in Coconut source)
            return _coconut_tail_call_of(Left)("could not parse {_coconut_format_0}: {_coconut_format_1!r}".format(_coconut_format_0=(name), _coconut_format_1=(text)))  #1161 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1159 (line in Coconut source)
        if TYPE_CHECKING:  #1159 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1159 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Just) or _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1159 (line in Coconut source)
                _coconut.match_already_handled()  #1159 (line in Coconut source)
            else:  #1159 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1159 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1159 (line in Coconut source)

    raise _coconut_MatchError('match parser(text):', _coconut_case_match_to_5)  #1159 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_text)  #1158 (line in Coconut source)


@_coconut_tco  #1164 (line in Coconut source)
def _parse_iso(tp: T.Any, text: str) -> Maybe[T.Any]:  #1164 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(iso8601ParseM(tp, text), nothing)  #1164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_iso)  #1164 (line in Coconut source)


@instance(Day, TimeOfDay, LocalTime, Month, CalendarDiffDays, CalendarDiffTime)  #1167 (line in Coconut source)
class _ISO8601JSON():  #1168 (line in Coconut source)
    """The types that are written in their ISO 8601 formats."""  #1169 (line in Coconut source)

    @_coconut_tco  #1171 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1171 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1171 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1173 (line in Coconut source)
        return String(iso8601Show(self))  #1173 (line in Coconut source)


    @classmethod  #1175 (line in Coconut source)
    @_coconut_tco  #1176 (line in Coconut source)
    def __parseJSONKey__(cls, text: str) -> Either:  #1176 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(cls.__name__, _coconut_partial(_parse_iso, cls), text)  #1176 (line in Coconut source)


    @classmethod  #1178 (line in Coconut source)
    @_coconut_tco  #1179 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1179 (line in Coconut source)
        return _coconut_tail_call_of(withText)(cls.__name__, _coconut_partial(fromJSONKey, cls), v)  #1179 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1179 (line in Coconut source)

@_coconut_tco  #1182 (line in Coconut source)
def _parse_zoned(text: str) -> Maybe[ZonedTime]:  #1182 (line in Coconut source)
    """A time with an offset, which can be Z, and with a space for the T."""  #1183 (line in Coconut source)
    return _coconut_tail_call_of(_parse_iso)(ZonedTime, _re.sub("Z$", "+00:00", text.replace(" ", "T", 1)))  #1184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_zoned)  #1182 (line in Coconut source)


@instance(ZonedTime)  #1187 (line in Coconut source)
class _ZonedTimeJSON():  #1188 (line in Coconut source)
    @_coconut_tco  #1189 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1189 (line in Coconut source)
        return _coconut_tail_call_of((_re.sub))(r"\+00:00$", "Z", iso8601Show(self))  #1189 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1191 (line in Coconut source)
        return String(_ZonedTimeJSON.__toJSONKey__(self))  #1191 (line in Coconut source)


    @staticmethod  #1193 (line in Coconut source)
    @_coconut_tco  #1194 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1194 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("ZonedTime", _parse_zoned, text)  #1194 (line in Coconut source)


    @staticmethod  #1196 (line in Coconut source)
    @_coconut_tco  #1197 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1197 (line in Coconut source)
        return _coconut_tail_call_of(withText)("ZonedTime", _coconut_partial(fromJSONKey, ZonedTime), v)  #1197 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1197 (line in Coconut source)

@instance(UTCTime)  #1200 (line in Coconut source)
class _UTCTimeJSON():  #1201 (line in Coconut source)
    @_coconut_tco  #1202 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1202 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1202 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1204 (line in Coconut source)
        return String(iso8601Show(self))  #1204 (line in Coconut source)


    @staticmethod  #1206 (line in Coconut source)
    @_coconut_tco  #1207 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1207 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("UTCTime", lambda s: (fmap)(zonedTimeToUTC, _parse_zoned(s)), text)  #1208 (line in Coconut source)


    @staticmethod  #1210 (line in Coconut source)
    @_coconut_tco  #1211 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1211 (line in Coconut source)
        return _coconut_tail_call_of(withText)("UTCTime", _coconut_partial(fromJSONKey, UTCTime), v)  #1211 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1211 (line in Coconut source)

def _number(x: _Fraction) -> Value:  #1214 (line in Coconut source)
    """The Number for x, or the nearest one to it if its digits never end."""  #1215 (line in Coconut source)
    return Number(x.numerator if x.denominator == 1 else maybe(float(x), _simplest, _terminating(x)))  #1216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #1214 (line in Coconut source)


@instance(Scientific)  #1219 (line in Coconut source)
class _ScientificJSON():  #1220 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1221 (line in Coconut source)
        return str(self)  #1221 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1223 (line in Coconut source)
        return Number(_plainest(T.cast(Scientific, self)))  #1223 (line in Coconut source)


    @staticmethod  #1225 (line in Coconut source)
    @_coconut_tco  #1226 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1226 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("Scientific", _from_text, text)  #1226 (line in Coconut source)


    @staticmethod  #1228 (line in Coconut source)
    @_coconut_tco  #1229 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1229 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)("Scientific", _coconut_base_compose(_as_scientific, (Right, 0, False)), v)  #1229 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1229 (line in Coconut source)

@instance(DiffTime, NominalDiffTime)  #1232 (line in Coconut source)
class _DiffTimeJSON():  #1233 (line in Coconut source)
    """Lengths of time, as numbers of seconds."""  #1234 (line in Coconut source)

    @_coconut_tco  #1236 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1236 (line in Coconut source)
        return _coconut_tail_call_of(_number)(T.cast(DiffTime, self).seconds())  #1236 (line in Coconut source)


    @classmethod  #1238 (line in Coconut source)
    @_coconut_tco  #1239 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1239 (line in Coconut source)
        _coconut_where_to_diff_time_0: T.Any = secondsToDiffTime if (issubclass)(cls, DiffTime) else secondsToNominalDiffTime  #1241 (line in Coconut source)


        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, _coconut_where_to_diff_time_0), 0, False)), v)  #1240 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1239 (line in Coconut source)

deriveJSON(defaultOptions._replace(constructorTagModifier=((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))))(DayOfWeek)  #1244 (line in Coconut source)


@instance(Fixed)  #1247 (line in Coconut source)
class _FixedJSON():  #1248 (line in Coconut source)
    @_coconut_tco  #1249 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1249 (line in Coconut source)
        return _coconut_tail_call_of(_number)(_Fraction(T.cast(Fixed, self)))  #1249 (line in Coconut source)


    @classmethod  #1251 (line in Coconut source)
    @_coconut_tco  #1252 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1252 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, cls), 0, False)), v)  #1252 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1252 (line in Coconut source)

@instance(_Fraction)  #1255 (line in Coconut source)
class _RatioJSON():  #1256 (line in Coconut source)
    @_coconut_tco  #1257 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1257 (line in Coconut source)
        return _coconut_tail_call_of(object)(numerator=T.cast(_Fraction, self).numerator, denominator=T.cast(_Fraction, self).denominator)  #1258 (line in Coconut source)


    @staticmethod  #1260 (line in Coconut source)
    @_coconut_tco  #1261 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1261 (line in Coconut source)
        return _coconut_tail_call_of(withObject("Rational", lambda o: (_both)(field(o, "numerator", int), field(o, "denominator", int)), v).__bind__)(  #1262 (line in Coconut source)
            _ratio)  #1263 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1262 (line in Coconut source)

if TYPE_CHECKING:  #1267 (line in Coconut source)
    @_coconut_tco  #1267 (line in Coconut source)
    def _ratio(parts: (_coconut.typing.Tuple[int, int])) -> Either:  #1267 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1267 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(parts: (_coconut.typing.Tuple[int, int])) -> None:  #1267 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #1267 (line in Coconut source)
            pass  #1267 (line in Coconut source)
        else:  #1267 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1267 (line in Coconut source)

else:  #1267 (line in Coconut source)
    @_coconut_tco  #1267 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[int, int])', "return": 'Either'})  #1268 (line in Coconut source)
    def _ratio(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1267 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #1267 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1267 (line in Coconut source)

        if TYPE_CHECKING:  #1267 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1267 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1267 (line in Coconut source)
        if not _coconut_match_check_11:  #1269 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1269 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[0]  #1269 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_139, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_139, _coconut.list) or _coconut.isinstance(_coconut_match_temp_139, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_139) == 2) and (_coconut_match_temp_139[1] == 0):  #1269 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1269 (line in Coconut source)
                        _coconut_match_check_11 = True  #1269 (line in Coconut source)
            if _coconut_match_check_11:  #1269 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_139, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_139, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_139, _coconut.str_like_types)):  #1269 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1269 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Ratio has zero denominator")  #1269 (line in Coconut source)

        if not _coconut_match_check_11:  #1270 (line in Coconut source)
            if TYPE_CHECKING:  #1270 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1270 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #1270 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #1270 (line in Coconut source)
                n = _coconut_sentinel  #1270 (line in Coconut source)
                d = _coconut_sentinel  #1270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1270 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[0]  #1270 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_140, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_140, _coconut.list) or _coconut.isinstance(_coconut_match_temp_140, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_140) == 2):  #1270 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_140[0]  #1270 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_140[1]  #1270 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1270 (line in Coconut source)
                        _coconut_match_check_11 = True  #1270 (line in Coconut source)
            if _coconut_match_check_11:  #1270 (line in Coconut source)
                n = _coconut_match_set_name_n  #1270 (line in Coconut source)
                d = _coconut_match_set_name_d  #1270 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_140, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_140, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_140, _coconut.str_like_types)):  #1270 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1270 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(n, d))  #1270 (line in Coconut source)



        if _coconut_match_check_11 is False:  #1267 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ratio:', _coconut_match_args)  #1267 (line in Coconut source)




@instance(NonEmpty)  #1273 (line in Coconut source)
class _NonEmptyJSON():  #1274 (line in Coconut source)
    @_coconut_tco  # type: ignore  #1275 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1275 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)([self.head, *self.tail])  # type: ignore  #1275 (line in Coconut source)


    @staticmethod  #1277 (line in Coconut source)
    @_coconut_tco  #1278 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1278 (line in Coconut source)
        return _coconut_tail_call_of(_parse(T.List[tp], v).__bind__)(_nonempty)  #1278 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1278 (line in Coconut source)

if TYPE_CHECKING:  #1281 (line in Coconut source)
    @_coconut_tco  #1281 (line in Coconut source)
    def _nonempty(xs: T.List[T.Any]) -> Either:  #1281 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1281 (line in Coconut source)
else:  #1281 (line in Coconut source)
    @_coconut_tco  #1281 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Either'})  #1282 (line in Coconut source)
    def _nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1281 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #1281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1281 (line in Coconut source)

        if TYPE_CHECKING:  #1281 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1281 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1281 (line in Coconut source)
        if not _coconut_match_check_12:  #1283 (line in Coconut source)
            if TYPE_CHECKING:  #1283 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1283 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #1283 (line in Coconut source)
                x = _coconut_sentinel  #1283 (line in Coconut source)
                xs = _coconut_sentinel  #1283 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1283 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[0]  #1283 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_141, _coconut.list) or _coconut.isinstance(_coconut_match_temp_141, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_141) >= 1):  #1283 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_141[0]  #1283 (line in Coconut source)
                    _coconut_match_temp_142 = _coconut.list(_coconut_match_temp_141[1:])  #1283 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_142  #1283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1283 (line in Coconut source)
                        _coconut_match_check_12 = True  #1283 (line in Coconut source)
            if _coconut_match_check_12:  #1283 (line in Coconut source)
                x = _coconut_match_set_name_x  #1283 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1283 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_141, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_141, _coconut.str_like_types)):  #1283 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _nonempty:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1283 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NonEmpty(x, xs))  #1283 (line in Coconut source)

        if not _coconut_match_check_12:  #1284 (line in Coconut source)
            if TYPE_CHECKING:  #1284 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1284 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1284 (line in Coconut source)
                if not _coconut_match_kwargs:  #1284 (line in Coconut source)
                    _coconut_match_check_12 = True  #1284 (line in Coconut source)
            if _coconut_match_check_12:  #1284 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing NonEmpty failed, unexpected empty list")  #1284 (line in Coconut source)



        if _coconut_match_check_12 is False:  #1281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonempty:', _coconut_match_args)  #1281 (line in Coconut source)




@instance(Seq)  #1287 (line in Coconut source)
class _SeqJSON():  #1288 (line in Coconut source)
    @_coconut_tco  #1289 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1289 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(T.cast(T.Any, self)))  #1289 (line in Coconut source)


    @staticmethod  #1291 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1292 (line in Coconut source)
        return (fmap)(lambda xs: Seq(*xs), _parse(T.List[tp], v))  #1292 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1292 (line in Coconut source)

@instance(Node)  #1295 (line in Coconut source)
class _TreeJSON():  #1296 (line in Coconut source)
    """A Tree, as [its label, [its subtrees]]."""  #1297 (line in Coconut source)

    @_coconut_tco  # type: ignore  #1299 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1299 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)((self.rootLabel, self.subForest))  # type: ignore  #1299 (line in Coconut source)


    @staticmethod  #1301 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1302 (line in Coconut source)
        if TYPE_CHECKING:  #1303 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1303 (line in Coconut source)
        else:  #1303 (line in Coconut source)
            @_coconut_tco  #1303 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1303 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1303 (line in Coconut source)
                _coconut_match_check_13 = False  #1303 (line in Coconut source)
                if TYPE_CHECKING:  #1303 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_sentinel  #1303 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_sentinel  #1303 (line in Coconut source)
                    label = _coconut_sentinel  #1303 (line in Coconut source)
                    forest = _coconut_sentinel  #1303 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1303 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #1303 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1303 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1303 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1303 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_args[0]  #1303 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_143, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_143, _coconut.list) or _coconut.isinstance(_coconut_match_temp_143, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_143) == 2):  #1303 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_143[0]  #1303 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_143[1]  #1303 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1303 (line in Coconut source)
                            _coconut_match_check_13 = True  #1303 (line in Coconut source)
                if _coconut_match_check_13:  #1303 (line in Coconut source)
                    label = _coconut_match_set_name_label  #1303 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #1303 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_143, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_143, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_143, _coconut.str_like_types)):  #1303 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_parse(T.Tuple[tp, T.List[Node[tp]]], v) |> fmap$(def ((label, forest)) => Node(label, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1303 (line in Coconut source)
                if _coconut_match_check_13 is False:  #1303 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_parse(T.Tuple[tp, T.List[Node[tp]]], v) |> fmap$(def ((label, forest)) => Node(label, forest))', _coconut_match_args)  #1303 (line in Coconut source)
                return _coconut_tail_call_of(Node)(label, forest)  #1303 (line in Coconut source)

        return (fmap)(((lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), _parse(T.Tuple[tp, T.List[Node[tp]]], v))  #1303 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1303 (line in Coconut source)

@instance(These_)  #1306 (line in Coconut source)
class _TheseJSON():  #1307 (line in Coconut source)
    """{"This": x}, {"That": y}, or both."""  #1308 (line in Coconut source)

    @_coconut_tco  #1310 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1310 (line in Coconut source)
        _coconut_case_match_to_6 = T.cast(These_[T.Any, T.Any], self)  #1311 (line in Coconut source)
        _coconut_case_match_check_6 = False  # type: _coconut.bool  #1312 (line in Coconut source)
        if TYPE_CHECKING:  #1312 (line in Coconut source)
            _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1312 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1312 (line in Coconut source)
            x = _coconut_sentinel  #1312 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, This):  #1312 (line in Coconut source)
            _coconut_match_temp_144 = _coconut_match_fields(_coconut_case_match_to_6, This, 'This', 1)  #1312 (line in Coconut source)
            if _coconut_match_temp_144 is not None:  #1312 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_144[0]  #1312 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1312 (line in Coconut source)
        if _coconut_case_match_check_6:  #1312 (line in Coconut source)
            x = _coconut_match_set_name_x  #1312 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1312 (line in Coconut source)
            return _coconut_tail_call_of(object)(This=x)  #1312 (line in Coconut source)
        if _coconut_case_match_check_6 is False:  #1313 (line in Coconut source)
            if TYPE_CHECKING:  #1313 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1313 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1313 (line in Coconut source)
                y = _coconut_sentinel  #1313 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, That):  #1313 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_fields(_coconut_case_match_to_6, That, 'That', 1)  #1313 (line in Coconut source)
                if _coconut_match_temp_145 is not None:  #1313 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_145[0]  #1313 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #1313 (line in Coconut source)
            if _coconut_case_match_check_6:  #1313 (line in Coconut source)
                y = _coconut_match_set_name_y  #1313 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #1313 (line in Coconut source)
                return _coconut_tail_call_of(object)(That=y)  #1313 (line in Coconut source)
        if _coconut_case_match_check_6 is False:  #1314 (line in Coconut source)
            if TYPE_CHECKING:  #1314 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1314 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1314 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1314 (line in Coconut source)
                x = _coconut_sentinel  #1314 (line in Coconut source)
                y = _coconut_sentinel  #1314 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, These):  #1314 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_fields(_coconut_case_match_to_6, These, 'These', 2)  #1314 (line in Coconut source)
                if _coconut_match_temp_146 is not None:  #1314 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_146[0]  #1314 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_146[1]  #1314 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #1314 (line in Coconut source)
            if _coconut_case_match_check_6:  #1314 (line in Coconut source)
                x = _coconut_match_set_name_x  #1314 (line in Coconut source)
                y = _coconut_match_set_name_y  #1314 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #1314 (line in Coconut source)
                return _coconut_tail_call_of(object)(This=x, That=y)  #1314 (line in Coconut source)

        if _coconut_case_match_check_6 is False:  #1311 (line in Coconut source)
            if TYPE_CHECKING:  #1311 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1311 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_6, This) or _coconut.isinstance(_coconut_case_match_to_6, That) or _coconut.isinstance(_coconut_case_match_to_6, These):  #1311 (line in Coconut source)
                    _coconut.match_already_handled()  #1311 (line in Coconut source)
                else:  #1311 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_6)  #1311 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_6)  #1311 (line in Coconut source)

        raise _coconut_MatchError('match T.cast(These_[T.Any, T.Any], self):', _coconut_case_match_to_6)  #1311 (line in Coconut source)


    @staticmethod  #1316 (line in Coconut source)
    @_coconut_tco  #1317 (line in Coconut source)
    def __parseJSON__(v: Value, a: T.Any=T.Any, b: T.Any=T.Any) -> Either:  #1317 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("These", _coconut_partial(_parse_these, a, b), v)  #1318 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1318 (line in Coconut source)

@_coconut_tco  #1321 (line in Coconut source)
def _parse_these(a: T.Any, b: T.Any, obj: T.Mapping[str, Value]) -> Either:  #1321 (line in Coconut source)
    _coconut_case_match_to_7 = (set(obj), field(obj, "This", a), field(obj, "That", b))  #1322 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #1323 (line in Coconut source)
    if TYPE_CHECKING:  #1323 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1323 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1323 (line in Coconut source)
        x = _coconut_sentinel  #1323 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_7) == 3) and (_coconut.isinstance(_coconut_case_match_to_7[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_7[0]) == 1) and ("This" in _coconut_case_match_to_7[0]):  #1323 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_7[1]  #1323 (line in Coconut source)
        _coconut_case_match_check_7 = True  #1323 (line in Coconut source)
    if _coconut_case_match_check_7:  #1323 (line in Coconut source)
        x = _coconut_match_set_name_x  #1323 (line in Coconut source)
    if _coconut_case_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_7, _coconut.str_like_types)):  #1323 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", *()}, x, _) = x |> fmap$(This)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1323 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #1323 (line in Coconut source)
        return (fmap)(This, x)  #1323 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #1324 (line in Coconut source)
        if not TYPE_CHECKING:  #1324 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_7) if (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence)) else -1  #1324 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1324 (line in Coconut source)
            if TYPE_CHECKING:  #1324 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1324 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1324 (line in Coconut source)
                y = _coconut_sentinel  #1324 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_7) == 3) and (_coconut.isinstance(_coconut_case_match_to_7[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_7[0]) == 1) and ("That" in _coconut_case_match_to_7[0]):  #1324 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_7[2]  #1324 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1324 (line in Coconut source)
            if _coconut_case_match_check_7:  #1324 (line in Coconut source)
                y = _coconut_match_set_name_y  #1324 (line in Coconut source)
            if _coconut_case_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_7, _coconut.str_like_types)):  #1324 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"That", *()}, _, y) = y |> fmap$(That)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1324 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1324 (line in Coconut source)
            return (fmap)(That, y)  #1324 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #1325 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1325 (line in Coconut source)
            if TYPE_CHECKING:  #1325 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1325 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1325 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1325 (line in Coconut source)
                x = _coconut_sentinel  #1325 (line in Coconut source)
                y = _coconut_sentinel  #1325 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_7) == 3) and (_coconut.isinstance(_coconut_case_match_to_7[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_7[0]) == 2) and ("This" in _coconut_case_match_to_7[0]) and ("That" in _coconut_case_match_to_7[0]):  #1325 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_7[1]  #1325 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_7[2]  #1325 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1325 (line in Coconut source)
            if _coconut_case_match_check_7:  #1325 (line in Coconut source)
                x = _coconut_match_set_name_x  #1325 (line in Coconut source)
                y = _coconut_match_set_name_y  #1325 (line in Coconut source)
            if _coconut_case_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_7, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_7, _coconut.str_like_types)):  #1325 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1325 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1325 (line in Coconut source)
            if TYPE_CHECKING:  #1326 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1326 (line in Coconut source)
            else:  #1326 (line in Coconut source)
                @_coconut_tco  #1326 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1326 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1326 (line in Coconut source)
                    _coconut_match_check_14 = False  #1326 (line in Coconut source)
                    if TYPE_CHECKING:  #1326 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #1326 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #1326 (line in Coconut source)
                        x = _coconut_sentinel  #1326 (line in Coconut source)
                        y = _coconut_sentinel  #1326 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1326 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1326 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #1326 (line in Coconut source)
                        _coconut_match_temp_147 = _coconut_match_args[0]  #1326 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list) or _coconut.isinstance(_coconut_match_temp_147, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_147) == 2):  #1326 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_147[0]  #1326 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_147[1]  #1326 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1326 (line in Coconut source)
                                _coconut_match_check_14 = True  #1326 (line in Coconut source)
                    if _coconut_match_check_14:  #1326 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1326 (line in Coconut source)
                        y = _coconut_match_set_name_y  #1326 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_147, _coconut.str_like_types)):  #1326 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1326 (line in Coconut source)
                    if _coconut_match_check_14 is False:  #1326 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))', _coconut_match_args)  #1326 (line in Coconut source)
                    return _coconut_tail_call_of(These)(x, y)  #1326 (line in Coconut source)

            return (fmap)(((lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (_both)(x, y))  #1325 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing These failed, expected 'This' or 'That' or both")  #1326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_these)  #1321 (line in Coconut source)


def _parse_version(text: str) -> Maybe[Version]:  #1329 (line in Coconut source)
    return (nothing if (__coconut_none_coalesce_4__ := next((Just(version) for version, rest in readP_to_S(parseVersion, text) if not rest), None)) is None else __coconut_none_coalesce_4__)  #1330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_version)  #1329 (line in Coconut source)


@instance(Version)  #1333 (line in Coconut source)
class _VersionJSON():  #1334 (line in Coconut source)
    @_coconut_tco  #1335 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1335 (line in Coconut source)
        return _coconut_tail_call_of(showVersion)(T.cast(Version, self))  #1335 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1337 (line in Coconut source)
        return String(showVersion(T.cast(Version, self)))  #1337 (line in Coconut source)


    @staticmethod  #1339 (line in Coconut source)
    @_coconut_tco  #1340 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1340 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("Version", _parse_version, text)  #1340 (line in Coconut source)


    @staticmethod  #1342 (line in Coconut source)
    @_coconut_tco  #1343 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1343 (line in Coconut source)
        return _coconut_tail_call_of(withText)("Version", _coconut_partial(fromJSONKey, Version), v)  #1343 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1343 (line in Coconut source)

__all__ = [  #1346 (line in Coconut source)
    "Value",  #1347 (line in Coconut source)
    "Object",  #1348 (line in Coconut source)
    "Array",  #1349 (line in Coconut source)
    "String",  #1350 (line in Coconut source)
    "Number",  #1351 (line in Coconut source)
    "Bool",  #1352 (line in Coconut source)
    "Null",  #1353 (line in Coconut source)
    "object",  #1354 (line in Coconut source)
    "pair",  #1355 (line in Coconut source)
    "emptyObject",  #1356 (line in Coconut source)
    "emptyArray",  #1357 (line in Coconut source)
    "toJSON",  #1358 (line in Coconut source)
    "encode",  #1359 (line in Coconut source)
    "encodePretty",  #1360 (line in Coconut source)
    "Result",  #1361 (line in Coconut source)
    "Error",  #1362 (line in Coconut source)
    "Success",  #1363 (line in Coconut source)
    "fromJSON",  #1364 (line in Coconut source)
    "parseJSON",  #1365 (line in Coconut source)
    "eitherDecode",  #1366 (line in Coconut source)
    "eitherDecodeStrict",  #1367 (line in Coconut source)
    "decode",  #1368 (line in Coconut source)
    "decodeStrict",  #1369 (line in Coconut source)
    "parseEither",  #1370 (line in Coconut source)
    "parseMaybe",  #1371 (line in Coconut source)
    "withObject",  #1372 (line in Coconut source)
    "withArray",  #1373 (line in Coconut source)
    "withText",  #1374 (line in Coconut source)
    "withScientific",  #1375 (line in Coconut source)
    "withBool",  #1376 (line in Coconut source)
    "field",  #1377 (line in Coconut source)
    "fieldMaybe", "_coconut_op_U2e_U21_U3d",  #1378 (line in Coconut source)
    "pairOmit",  #1380 (line in Coconut source)
    "explicitToField",  #1381 (line in Coconut source)
    "isEmptyArray",  #1382 (line in Coconut source)
    "SumEncoding",  #1383 (line in Coconut source)
    "TaggedObject",  #1384 (line in Coconut source)
    "UntaggedValue",  #1385 (line in Coconut source)
    "ObjectWithSingleField",  #1386 (line in Coconut source)
    "TwoElemArray",  #1387 (line in Coconut source)
    "defaultTaggedObject",  #1388 (line in Coconut source)
    "Options",  #1389 (line in Coconut source)
    "defaultOptions",  #1390 (line in Coconut source)
    "camelTo2",  #1391 (line in Coconut source)
    "omitField",  #1392 (line in Coconut source)
    "genericToJSON",  #1393 (line in Coconut source)
    "toJSONKey",  #1394 (line in Coconut source)
    "fromJSONKey",  #1395 (line in Coconut source)
    "genericParseJSON",  #1396 (line in Coconut source)
    "omittedField",  #1397 (line in Coconut source)
    "deriveJSON",  #1398 (line in Coconut source)
    "decodeStrictText",  #1399 (line in Coconut source)
    "eitherDecodeStrictText",  #1400 (line in Coconut source)
    "decode_",  #1401 (line in Coconut source)
    "eitherDecode_",  #1402 (line in Coconut source)
    "decodeStrict_",  #1403 (line in Coconut source)
    "eitherDecodeStrict_",  #1404 (line in Coconut source)
    "AesonException",  #1405 (line in Coconut source)
    "throwDecode",  #1406 (line in Coconut source)
    "throwDecodeStrict",  #1407 (line in Coconut source)
    "throwDecodeStrictText",  #1408 (line in Coconut source)
    "encodeFile",  #1409 (line in Coconut source)
    "decodeFileStrict",  #1410 (line in Coconut source)
    "eitherDecodeFileStrict",  #1411 (line in Coconut source)
    "decodeFileStrict_",  #1412 (line in Coconut source)
    "eitherDecodeFileStrict_",  #1413 (line in Coconut source)
    "withEmbeddedJSON",  #1414 (line in Coconut source)
    "typeMismatch",  #1415 (line in Coconut source)
    "unexpected",  #1416 (line in Coconut source)
    "parseFail",  #1417 (line in Coconut source)
    "modifyFailure",  #1418 (line in Coconut source)
    "prependFailure",  #1419 (line in Coconut source)
    "JSONPathElement",  #1420 (line in Coconut source)
    "Key",  #1421 (line in Coconut source)
    "Index",  #1422 (line in Coconut source)
    "withPath", "_coconut_op_U3c_U3f_U3e",  #1423 (line in Coconut source)
    "formatRelativePath",  #1425 (line in Coconut source)
    "formatPath",  #1426 (line in Coconut source)
    "formatError",  #1427 (line in Coconut source)
    "explicitParseField",  #1428 (line in Coconut source)
    "explicitParseFieldMaybe",  #1429 (line in Coconut source)
    "explicitParseFieldMaybe_",  #1430 (line in Coconut source)
    "fieldMaybe_",  #1431 (line in Coconut source)
    "fieldOmit",  #1432 (line in Coconut source)
    "parseField",  #1433 (line in Coconut source)
    "parseFieldMaybe",  #1434 (line in Coconut source)
    "parseFieldMaybe_",  #1435 (line in Coconut source)
    "parseFieldOmit",  #1436 (line in Coconut source)
    "parseIndexedJSON",  #1437 (line in Coconut source)
    "listParser"]  #1438 (line in Coconut source)
