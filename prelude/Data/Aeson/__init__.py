#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2aae7b89

# Compiled with Coconut version 3.4.0-post_dev35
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
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
import math as _math  #47 (line in Coconut source)
import re as _re  #48 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    import typing as T  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    try:  #49 (line in Coconut source)
        T = _coconut.typing  #49 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #49 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #49 (line in Coconut source)
import collections.abc as _abc  #50 (line in Coconut source)

from fractions import Fraction as _Fraction  #52 (line in Coconut source)

from prelude.base.classes import fmap  #54 (line in Coconut source)
from prelude.base.classes import asTypeOf  #54 (line in Coconut source)
from prelude.base.classes import liftA2  #54 (line in Coconut source)
from prelude.base.classes import pure  #54 (line in Coconut source)
from prelude.base.show import showParen  #55 (line in Coconut source)
from prelude.base.show import showString  #55 (line in Coconut source)
from prelude.base.show import showsPrec  #55 (line in Coconut source)
from prelude.base.instances import defines  #56 (line in Coconut source)
from prelude.base.instances import method  #56 (line in Coconut source)
from prelude.base.instances import instance  #56 (line in Coconut source)
from prelude.base.io import IO  #57 (line in Coconut source)
from prelude.base.newtype import Wrapper  #58 (line in Coconut source)
from prelude.base.types import Maybe  #59 (line in Coconut source)
from prelude.base.types import Just  #59 (line in Coconut source)
from prelude.base.types import Nothing  #59 (line in Coconut source)
from prelude.base.types import nothing  #59 (line in Coconut source)
from prelude.base.types import Either  #59 (line in Coconut source)
from prelude.base.types import Left  #59 (line in Coconut source)
from prelude.base.types import Right  #59 (line in Coconut source)
from prelude.base.types import Unit  #59 (line in Coconut source)
from prelude.base.types import maybe  #59 (line in Coconut source)
from prelude.typevars import TypeForm  #60 (line in Coconut source)
from prelude.util import _union_of as _variant_base  #61 (line in Coconut source)
from prelude.util import _union_variants as _cases  #61 (line in Coconut source)
from prelude.util import type_parts  #61 (line in Coconut source)
from prelude.util import field_types  #61 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #62 (line in Coconut source)
from prelude.Data.Aeson.Path import JSONPathElement  #63 (line in Coconut source)
from prelude.Data.Aeson.Path import _element_path  #63 (line in Coconut source)
from prelude.Data.Aeson.Path import _key_path  #63 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #64 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #65 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #66 (line in Coconut source)
from prelude.Data.Scientific import Generic  #66 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #66 (line in Coconut source)
from prelude.Data.Scientific import isInteger  #66 (line in Coconut source)
from prelude.Data.Scientific import _as_scientific  #66 (line in Coconut source)
from prelude.Data.Scientific import _from_text  #66 (line in Coconut source)
from prelude.Data.Scientific import _simplest  #66 (line in Coconut source)
from prelude.Data.Scientific import _terminating  #66 (line in Coconut source)
from prelude.Data.Sequence import Seq  #76 (line in Coconut source)
from prelude.Data.These import These_  #77 (line in Coconut source)
from prelude.Data.These import This  #77 (line in Coconut source)
from prelude.Data.These import That  #77 (line in Coconut source)
from prelude.Data.These import These  #77 (line in Coconut source)
from prelude.Data.Time import Day  #78 (line in Coconut source)
from prelude.Data.Time import DayOfWeek  #78 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #78 (line in Coconut source)
from prelude.Data.Time import LocalTime  #78 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #78 (line in Coconut source)
from prelude.Data.Time import UTCTime  #78 (line in Coconut source)
from prelude.Data.Time import DiffTime  #78 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #78 (line in Coconut source)
from prelude.Data.Time import CalendarDiffDays  #78 (line in Coconut source)
from prelude.Data.Time import CalendarDiffTime  #78 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #78 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #78 (line in Coconut source)
from prelude.Data.Time import secondsToNominalDiffTime  #78 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #93 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #94 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #94 (line in Coconut source)
from prelude.Data.Tree import Node  #95 (line in Coconut source)
from prelude.Data.Version import Version  #96 (line in Coconut source)
from prelude.Data.Version import showVersion  #96 (line in Coconut source)
from prelude.Data.Version import parseVersion  #96 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #97 (line in Coconut source)


# Values:


class _coconut_union_Value(_coconut.union_base):  #103 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int, a
    --  float, or (if a float would change or lose any of its digits) a Scientific
    """  #108 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    if TYPE_CHECKING:  #103 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Object], _coconut.typing.Type[Array], _coconut.typing.Type[String], _coconut.typing.Type[Number], _coconut.typing.Type[Bool], _coconut.typing.Type[Null]], ...]]'  #103 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #103 (line in Coconut source)
    else:  #103 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'String', 'Number', 'Bool', 'Null')  #103 (line in Coconut source)

    @staticmethod  #121 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def __arbitrary__() -> T.Any:  #122 (line in Coconut source)
        """Any JSON value, whose parts share out its size."""  #123 (line in Coconut source)
        from prelude.Test.QuickCheck import sized  #124 (line in Coconut source)
        return _coconut_tail_call_of(sized)(_arbitrary_value)  #125 (line in Coconut source)


    def __shrink__(self: Value) -> _coconut.typing.Iterable[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #127 (line in Coconut source)
        from prelude.Test.QuickCheck import shrink  #128 (line in Coconut source)
        _coconut_case_match_to_0 = self  #129 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #130 (line in Coconut source)
        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #130 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #130 (line in Coconut source)
            items = _coconut_sentinel  #130 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Object):  #130 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Object and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Object, 'Object', 1)  #130 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #130 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_0[0]  #130 (line in Coconut source)
                _coconut_case_match_check_0 = True  #130 (line in Coconut source)
        if _coconut_case_match_check_0:  #130 (line in Coconut source)
            items = _coconut_match_set_name_items  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
            return (map)(_coconut_base_compose(frozendict, (Object, 0, False)), shrink(T.Dict[str, Value], items))  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #131 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #131 (line in Coconut source)
                elems = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Array):  #131 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Array and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Array, 'Array', 1)  #131 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #131 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_1[0]  #131 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_case_match_check_0:  #131 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #131 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
                return (map)(_coconut_base_compose(tuple, (Array, 0, False)), shrink(T.List[Value], elems))  #131 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #132 (line in Coconut source)
                text = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, String):  #132 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is String and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, String, 'String', 1)  #132 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #132 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_2[0]  #132 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_case_match_check_0:  #132 (line in Coconut source)
                text = _coconut_match_set_name_text  #132 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
                return (map)(String, shrink(str, text))  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #133 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #133 (line in Coconut source)
                n = _coconut_sentinel  #133 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Number):  #133 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Number and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Number, 'Number', 1)  #133 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #133 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3[0]  #133 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_case_match_check_0:  #133 (line in Coconut source)
                n = _coconut_match_set_name_n  #133 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
                return (map)(Number, shrink(type(n), n))  #133 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #134 (line in Coconut source)
                b = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Bool):  #134 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Bool and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Bool, 'Bool', 1)  #134 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #134 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_4[0]  #134 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_case_match_check_0:  #134 (line in Coconut source)
                b = _coconut_match_set_name_b  #134 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
                return (map)(Bool, shrink(bool, b))  #134 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #135 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Null):  #135 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Null and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, Null, 'Null', 0)  #135 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #135 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #135 (line in Coconut source)
                return ()  #135 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Object) or _coconut.isinstance(_coconut_case_match_to_0, Array) or _coconut.isinstance(_coconut_case_match_to_0, String) or _coconut.isinstance(_coconut_case_match_to_0, Number) or _coconut.isinstance(_coconut_case_match_to_0, Bool) or _coconut.isinstance(_coconut_case_match_to_0, Null):  #129 (line in Coconut source)
                    _coconut.match_already_handled()  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #129 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #129 (line in Coconut source)

        raise _coconut_MatchError('match self:', _coconut_case_match_to_0)  #129 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #103 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.typing.NamedTuple("Object", [("items", 'T.Mapping[str, T.Any]')]), _coconut.union_variant):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('items',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        items: T.Mapping[str, T.Any]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #109 (line in Coconut source)

class Array(_coconut_union_Value, _coconut.typing.NamedTuple("Array", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('elems',)  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        elems: T.Tuple[T.Any, ...]  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

    @_coconut_tco  #112 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #112 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_forward_compose(showsPrec(11, list(self.elems)), showString("Array ")))  #113 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elems',))  #113 (line in Coconut source)

class String(_coconut_union_Value, _coconut.typing.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('text',)  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        text: str  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #115 (line in Coconut source)
class Number(_coconut_union_Value, _coconut.typing.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float, Scientific]')]), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('n',)  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        n: _coconut.typing.Union[int, float, Scientific]  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #116 (line in Coconut source)
class Bool(_coconut_union_Value, _coconut.typing.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('b',)  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        b: bool  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b',))  #117 (line in Coconut source)
class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ()  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    Value = Object | Array | String | Number | Bool | Null  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, String, Number, Bool, Null)  #103 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #103 (line in Coconut source)
    Value = _coconut_union_Value  #103 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def _arbitrary_value(size: int) -> T.Any:  #138 (line in Coconut source)
    from prelude.Test.QuickCheck import arbitrary  #139 (line in Coconut source)
    from prelude.Test.QuickCheck import elements  #139 (line in Coconut source)
    from prelude.Test.QuickCheck import listOf  #139 (line in Coconut source)
    from prelude.Test.QuickCheck import oneof  #139 (line in Coconut source)
    from prelude.Test.QuickCheck import resize  #139 (line in Coconut source)
    texts = arbitrary(str)  #140 (line in Coconut source)
    parts = resize(size // 4, arbitrary(Value))  #141 (line in Coconut source)
    leaves = [  #142 (line in Coconut source)
        elements([Null(), Bool(True), Bool(False)]),  #143 (line in Coconut source)
        (fmap)(String, texts),  #144 (line in Coconut source)
        (fmap)(Number, arbitrary(int)),  #145 (line in Coconut source)
        (fmap)(_coconut_base_compose(_plainest, (Number, 0, False)), arbitrary(Scientific))]  #146 (line in Coconut source)
    return _coconut_tail_call_of(oneof)(leaves if size < 2 else leaves + [  #148 (line in Coconut source)
        (fmap)(_coconut_base_compose(tuple, (Array, 0, False)), listOf(parts)),  #149 (line in Coconut source)
        (fmap)(_coconut_base_compose(frozendict, (Object, 0, False)), listOf(liftA2((_coconut_comma_op), texts, parts)))])  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_value)  #138 (line in Coconut source)


def _value_type_name(v: T.Any) -> str:  #154 (line in Coconut source)
    return type(v).__name__ if (isinstance)(v, Value) else "a non-Value"  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #154 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #157 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #162 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(kwargs.items())  #164 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #157 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #167 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #170 (line in Coconut source)
    return (key, toJSON(value))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #167 (line in Coconut source)


def pairOmit(key: str, value: T.Any) -> T.List[(_coconut.typing.Tuple[str, Value])]:  #174 (line in Coconut source)
    """
    (.?=) :: ToJSON v => Key -> v -> [Pair]
    -- no pairs at all if value is Nothing (or None), otherwise one:
    --  object([pair("a", 1), *pairOmit("b", b)])
    """  #179 (line in Coconut source)
    return [] if omitField(value) else [pair(key, value),]  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairOmit)  #174 (line in Coconut source)


def explicitToField(encoder: _coconut.typing.Callable[[T.Any], Value], key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #183 (line in Coconut source)
    """
    explicitToField :: (v -> Value) -> Key -> v -> Pair
    """  #186 (line in Coconut source)
    return (key, encoder(value))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitToField)  #183 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)
emptyArray: Value = Array(())  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)


def isEmptyArray(v: Value) -> bool:  #194 (line in Coconut source)
    """
    isEmptyArray :: Value -> Bool
    """  #197 (line in Coconut source)
    return v == emptyArray  #198 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyArray)  #194 (line in Coconut source)


class _coconut_union_SumEncoding(_coconut.union_base):  #204 (line in Coconut source)
    """
    data SumEncoding
        = TaggedObject {tagFieldName :: String, contentsFieldName :: String}
        | UntaggedValue | ObjectWithSingleField | TwoElemArray
    -- how to write which variant of a union a value is: in a field beside
    --  the variant's own, not at all, as {name: fields}, or as [name, fields]
    --  (the fields of a data type always have names, so contentsFieldName
    --  goes unused)
    """  #213 (line in Coconut source)
    __slots__ = ()  #204 (line in Coconut source)
    if TYPE_CHECKING:  #204 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TaggedObject], _coconut.typing.Type[UntaggedValue], _coconut.typing.Type[ObjectWithSingleField], _coconut.typing.Type[TwoElemArray]], ...]]'  #204 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SumEncoding]]'  #204 (line in Coconut source)
    else:  #204 (line in Coconut source)
        _coconut_union_variants = ('TaggedObject', 'UntaggedValue', 'ObjectWithSingleField', 'TwoElemArray')  #204 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SumEncoding'))(_coconut_union_SumEncoding)  #204 (line in Coconut source)
class TaggedObject(_coconut_union_SumEncoding, _coconut.typing.NamedTuple("TaggedObject", [("tagFieldName", 'str'), ("contentsFieldName", 'str')]), _coconut.union_variant):  #214 (line in Coconut source)
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('tagFieldName', 'contentsFieldName')  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        tagFieldName: str  #214 (line in Coconut source)
        contentsFieldName: str  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tagFieldName, contentsFieldName,) = _coconut.data_field_getters(2)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)
    def __new__(cls, tagFieldName: str="tag", contentsFieldName: str="contents"):  #214 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tagFieldName, contentsFieldName))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #214 (line in Coconut source)
        _field_defaults = {"tagFieldName": __new__.__defaults__[0], "contentsFieldName": __new__.__defaults__[1]}  #214 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tagFieldName', 'contentsFieldName'))  #214 (line in Coconut source)
class UntaggedValue(_coconut_union_SumEncoding, _coconut.collections.namedtuple("UntaggedValue", ()), _coconut.union_variant):  #215 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ()  #215 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)

class ObjectWithSingleField(_coconut_union_SumEncoding, _coconut.collections.namedtuple("ObjectWithSingleField", ()), _coconut.union_variant):  #216 (line in Coconut source)
    __slots__ = ()  #216 (line in Coconut source)
    _coconut_is_data = True  #216 (line in Coconut source)
    __match_args__ = ()  #216 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #216 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #216 (line in Coconut source)
    def __eq__(self, other):  #216 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #216 (line in Coconut source)
    def __hash__(self):  #216 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #216 (line in Coconut source)
    if not TYPE_CHECKING:  #216 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #216 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #216 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #216 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #216 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #216 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #216 (line in Coconut source)

class TwoElemArray(_coconut_union_SumEncoding, _coconut.collections.namedtuple("TwoElemArray", ()), _coconut.union_variant):  #217 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ()  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)



#: defaultTaggedObject :: SumEncoding
if TYPE_CHECKING:  #204 (line in Coconut source)
    SumEncoding = TaggedObject | UntaggedValue | ObjectWithSingleField | TwoElemArray  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    _coconut_union_SumEncoding.__union_variants__ = (TaggedObject, UntaggedValue, ObjectWithSingleField, TwoElemArray)  #204 (line in Coconut source)
    _coconut_union_SumEncoding.__union__ = _coconut_union_SumEncoding  #204 (line in Coconut source)
    SumEncoding = _coconut_union_SumEncoding  #204 (line in Coconut source)

defaultTaggedObject: SumEncoding = TaggedObject("tag", "contents")  #221 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #221 (line in Coconut source)


class Options(_coconut.typing.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]'), ("constructorTagModifier", '_coconut.typing.Callable[[str], str]'), ("allNullaryToStringTag", 'bool'), ("omitNothingFields", 'bool'), ("allowOmittedFields", 'bool'), ("sumEncoding", 'SumEncoding'), ("unwrapUnaryRecords", 'bool'), ("tagSingleConstructors", 'bool'), ("rejectUnknownFields", 'bool')])):  #224 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String, ...}
    -- how a data type converts to and from JSON, with aeson's fields:
    --  change defaultOptions with _replace
    """  #239 (line in Coconut source)


#: defaultOptions :: Options
    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields')  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #224 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]  #224 (line in Coconut source)
        allNullaryToStringTag: bool  #224 (line in Coconut source)
        omitNothingFields: bool  #224 (line in Coconut source)
        allowOmittedFields: bool  #224 (line in Coconut source)
        sumEncoding: SumEncoding  #224 (line in Coconut source)
        unwrapUnaryRecords: bool  #224 (line in Coconut source)
        tagSingleConstructors: bool  #224 (line in Coconut source)
        rejectUnknownFields: bool  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields,) = _coconut.data_field_getters(9)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)
    def __new__(cls,  #224 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident,  #225 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]=ident,  #226 (line in Coconut source)
        allNullaryToStringTag: bool=True,  #227 (line in Coconut source)
        omitNothingFields: bool=False,  #228 (line in Coconut source)
        allowOmittedFields: bool=True,  #229 (line in Coconut source)
        sumEncoding: SumEncoding=defaultTaggedObject,  #230 (line in Coconut source)
        unwrapUnaryRecords: bool=False,  #231 (line in Coconut source)
        tagSingleConstructors: bool=False,  #232 (line in Coconut source)
        rejectUnknownFields: bool=False):  #233 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #224 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0], "constructorTagModifier": __new__.__defaults__[1], "allNullaryToStringTag": __new__.__defaults__[2], "omitNothingFields": __new__.__defaults__[3], "allowOmittedFields": __new__.__defaults__[4], "sumEncoding": __new__.__defaults__[5], "unwrapUnaryRecords": __new__.__defaults__[6], "tagSingleConstructors": __new__.__defaults__[7], "rejectUnknownFields": __new__.__defaults__[8]}  #224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields'))  #224 (line in Coconut source)

defaultOptions = Options()  #243 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def camelTo2(sep: str, name: str) -> str:  #246 (line in Coconut source)
    """
    camelTo2 :: Char -> String -> String
    -- camelTo2("_", "CamelAPICase") == "camel_api_case"
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(((_re.sub)(r"([a-z0-9])([A-Z])", fr"\1{sep}\2",  #251 (line in Coconut source)
        (_re.sub)(r"([^\W_])([A-Z][a-z])", fr"\1{sep}\2", name)))  #253 (line in Coconut source)
        .lower)()  #255 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(camelTo2)  #246 (line in Coconut source)


def _all_nullary(base: T.Any) -> bool:  #262 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #262 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def toJSON(x: T.Any) -> Value:  #266 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #266 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #269 (line in Coconut source)
    def toJSON(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #266 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #266 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #266 (line in Coconut source)
        while True:  #266 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #266 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

            if TYPE_CHECKING:  #266 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #266 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #266 (line in Coconut source)
            if not _coconut_match_check_0:  #271 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
                if TYPE_CHECKING:  #271 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #271 (line in Coconut source)
                    x = _coconut_sentinel  #271 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #271 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Value):  #271 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_0 = True  #271 (line in Coconut source)
                if _coconut_match_check_0:  #271 (line in Coconut source)
                    x = _coconut_match_set_name_x  #271 (line in Coconut source)

                    return x  #271 (line in Coconut source)

            if not _coconut_match_check_0:  #272 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
                if TYPE_CHECKING:  #272 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #272 (line in Coconut source)
                    x = _coconut_sentinel  #272 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #272 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #272 (line in Coconut source)
                    if not _coconut_match_kwargs:  #272 (line in Coconut source)
                        _coconut_match_check_0 = True  #272 (line in Coconut source)
                if _coconut_match_check_0:  #272 (line in Coconut source)
                    x = _coconut_match_set_name_x  #272 (line in Coconut source)
                    if (defines)(x, "__toJSON__"):  #272 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toJSON__"))()  #272 (line in Coconut source)
                    else:  #272 (line in Coconut source)
                        _coconut_match_check_0 = False  #272 (line in Coconut source)

            if not _coconut_match_check_0:  #273 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #273 (line in Coconut source)
                if TYPE_CHECKING:  #273 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #273 (line in Coconut source)
                if _coconut_match_args_len == 1:  #273 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_0 = True  #273 (line in Coconut source)
                if _coconut_match_check_0:  #273 (line in Coconut source)

                    return Null()  #273 (line in Coconut source)

            if not _coconut_match_check_0:  #274 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
                if TYPE_CHECKING:  #274 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #274 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #274 (line in Coconut source)
                    x = _coconut_sentinel  #274 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #274 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, bool):  #274 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_0 = True  #274 (line in Coconut source)
                if _coconut_match_check_0:  #274 (line in Coconut source)
                    x = _coconut_match_set_name_x  #274 (line in Coconut source)

                    return Bool(x)  #274 (line in Coconut source)

            if not _coconut_match_check_0:  #275 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
                if TYPE_CHECKING:  #275 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #275 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #275 (line in Coconut source)
                    x = _coconut_sentinel  #275 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #275 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_0 = True  #275 (line in Coconut source)
                if _coconut_match_check_0:  #275 (line in Coconut source)
                    x = _coconut_match_set_name_x  #275 (line in Coconut source)
                    if (isinstance)(x, float) and _math.isnan(x):  #275 (line in Coconut source)

                        return Null()  #275 (line in Coconut source)
                    else:  #275 (line in Coconut source)
                        _coconut_match_check_0 = False  #275 (line in Coconut source)

            if not _coconut_match_check_0:  #276 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
                if TYPE_CHECKING:  #276 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #276 (line in Coconut source)
                    x = _coconut_sentinel  #276 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #276 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_0 = True  #276 (line in Coconut source)
                if _coconut_match_check_0:  #276 (line in Coconut source)
                    x = _coconut_match_set_name_x  #276 (line in Coconut source)
                    if (isinstance)(x, float) and _math.isinf(x):  #276 (line in Coconut source)

                        return String("+inf" if x > 0 else "-inf")  #276 (line in Coconut source)
                    else:  #276 (line in Coconut source)
                        _coconut_match_check_0 = False  #276 (line in Coconut source)

            if not _coconut_match_check_0:  #277 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
                if TYPE_CHECKING:  #277 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #277 (line in Coconut source)
                    x = _coconut_sentinel  #277 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #277 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, (int, float)):  #277 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_0 = True  #277 (line in Coconut source)
                if _coconut_match_check_0:  #277 (line in Coconut source)
                    x = _coconut_match_set_name_x  #277 (line in Coconut source)

                    return Number(x)  #277 (line in Coconut source)

            if not _coconut_match_check_0:  #278 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
                if TYPE_CHECKING:  #278 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #278 (line in Coconut source)
                    x = _coconut_sentinel  #278 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #278 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, str):  #278 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_0 = True  #278 (line in Coconut source)
                if _coconut_match_check_0:  #278 (line in Coconut source)
                    x = _coconut_match_set_name_x  #278 (line in Coconut source)

                    return String(x)  #278 (line in Coconut source)

            if not _coconut_match_check_0:  #279 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
                if TYPE_CHECKING:  #279 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #279 (line in Coconut source)
                    y = _coconut_sentinel  #279 (line in Coconut source)
                if _coconut_match_args_len == 1:  #279 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #279 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Just):  #279 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #279 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_14[0]  #279 (line in Coconut source)
                            if not _coconut_match_kwargs:  #279 (line in Coconut source)
                                _coconut_match_check_0 = True  #279 (line in Coconut source)
                if _coconut_match_check_0:  #279 (line in Coconut source)
                    y = _coconut_match_set_name_y  #279 (line in Coconut source)

                    try:  #279 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #279 (line in Coconut source)
                    except _coconut.NameError:  #279 (line in Coconut source)
                        _coconut_tre_check_0 = False  #279 (line in Coconut source)
                    if _coconut_tre_check_0:  #279 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #279 (line in Coconut source)
                        continue  #279 (line in Coconut source)
                    else:  #279 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(y)  #279 (line in Coconut source)


            if not _coconut_match_check_0:  #280 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
                if TYPE_CHECKING:  #280 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #280 (line in Coconut source)
                if _coconut_match_args_len == 1:  #280 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #280 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #280 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #280 (line in Coconut source)
                            if not _coconut_match_kwargs:  #280 (line in Coconut source)
                                _coconut_match_check_0 = True  #280 (line in Coconut source)
                if _coconut_match_check_0:  #280 (line in Coconut source)

                    return Null()  #280 (line in Coconut source)

            if not _coconut_match_check_0:  #281 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
                if TYPE_CHECKING:  #281 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #281 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #281 (line in Coconut source)
                    l = _coconut_sentinel  #281 (line in Coconut source)
                if _coconut_match_args_len == 1:  #281 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #281 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Left):  #281 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #281 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #281 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_18[0]  #281 (line in Coconut source)
                            if not _coconut_match_kwargs:  #281 (line in Coconut source)
                                _coconut_match_check_0 = True  #281 (line in Coconut source)
                if _coconut_match_check_0:  #281 (line in Coconut source)
                    l = _coconut_match_set_name_l  #281 (line in Coconut source)

                    return Object(_coconut_frozendict({"Left": toJSON(l)}))  #281 (line in Coconut source)

            if not _coconut_match_check_0:  #282 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #282 (line in Coconut source)
                if TYPE_CHECKING:  #282 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #282 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #282 (line in Coconut source)
                    r = _coconut_sentinel  #282 (line in Coconut source)
                if _coconut_match_args_len == 1:  #282 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #282 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Right):  #282 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Right, 'Right', 1)  # type: _coconut_matched_fields  #282 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #282 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_20[0]  #282 (line in Coconut source)
                            if not _coconut_match_kwargs:  #282 (line in Coconut source)
                                _coconut_match_check_0 = True  #282 (line in Coconut source)
                if _coconut_match_check_0:  #282 (line in Coconut source)
                    r = _coconut_match_set_name_r  #282 (line in Coconut source)

                    return Object(_coconut_frozendict({"Right": toJSON(r)}))  #282 (line in Coconut source)

            if not _coconut_match_check_0:  #283 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
                if TYPE_CHECKING:  #283 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #283 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #283 (line in Coconut source)
                    x = _coconut_sentinel  #283 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #283 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, Wrapper):  #283 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #283 (line in Coconut source)
                        if not _coconut_match_kwargs:  #283 (line in Coconut source)
                            _coconut_match_check_0 = True  #283 (line in Coconut source)
                if _coconut_match_check_0:  #283 (line in Coconut source)
                    x = _coconut_match_set_name_x  #283 (line in Coconut source)

                    try:  #283 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #283 (line in Coconut source)
                    except _coconut.NameError:  #283 (line in Coconut source)
                        _coconut_tre_check_0 = False  #283 (line in Coconut source)
                    if _coconut_tre_check_0:  #283 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #283 (line in Coconut source)
                        continue  #283 (line in Coconut source)
                    else:  #283 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(x.unwrap())  #283 (line in Coconut source)


            if not _coconut_match_check_0:  #284 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
                if TYPE_CHECKING:  #284 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #284 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #284 (line in Coconut source)
                    x = _coconut_sentinel  #284 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #284 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #284 (line in Coconut source)
                    if not _coconut_match_kwargs:  #284 (line in Coconut source)
                        _coconut_match_check_0 = True  #284 (line in Coconut source)
                if _coconut_match_check_0:  #284 (line in Coconut source)
                    x = _coconut_match_set_name_x  #284 (line in Coconut source)
                    if (hasattr)(x, "_fields"):  #284 (line in Coconut source)

                        return _coconut_tail_call_of(genericToJSON)(defaultOptions, x)  #284 (line in Coconut source)
                    else:  #284 (line in Coconut source)
                        _coconut_match_check_0 = False  #284 (line in Coconut source)

            if not _coconut_match_check_0:  #285 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
                if TYPE_CHECKING:  #285 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #285 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #285 (line in Coconut source)
                    x = _coconut_sentinel  #285 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #285 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, _abc.Mapping):  #285 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_0 = True  #285 (line in Coconut source)
                if _coconut_match_check_0:  #285 (line in Coconut source)
                    x = _coconut_match_set_name_x  #285 (line in Coconut source)

                    return _coconut_tail_call_of(_mapping_to_json)(x)  #285 (line in Coconut source)

            if not _coconut_match_check_0:  #286 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
                if TYPE_CHECKING:  #286 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #286 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #286 (line in Coconut source)
                    x = _coconut_sentinel  #286 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #286 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_24, (frozenset, set)):  #286 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_0 = True  #286 (line in Coconut source)
                if _coconut_match_check_0:  #286 (line in Coconut source)
                    x = _coconut_match_set_name_x  #286 (line in Coconut source)

                    return Array(tuple(map(toJSON, _sorted_if_possible(x))))  #286 (line in Coconut source)

            if not _coconut_match_check_0:  #287 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
                if TYPE_CHECKING:  #287 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #287 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #287 (line in Coconut source)
                    x = _coconut_sentinel  #287 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #287 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, _abc.Iterable):  #287 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_0 = True  #287 (line in Coconut source)
                if _coconut_match_check_0:  #287 (line in Coconut source)
                    x = _coconut_match_set_name_x  #287 (line in Coconut source)
                    if not (isinstance)(x, (bytes, bytearray)):  #287 (line in Coconut source)

                        return Array(tuple(map(toJSON, x)))  #287 (line in Coconut source)
                    else:  #287 (line in Coconut source)
                        _coconut_match_check_0 = False  #287 (line in Coconut source)

            if not _coconut_match_check_0:  #288 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #288 (line in Coconut source)
                if TYPE_CHECKING:  #288 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #288 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #288 (line in Coconut source)
                    x = _coconut_sentinel  #288 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #288 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #288 (line in Coconut source)
                    if not _coconut_match_kwargs:  #288 (line in Coconut source)
                        _coconut_match_check_0 = True  #288 (line in Coconut source)
                if _coconut_match_check_0:  #288 (line in Coconut source)
                    x = _coconut_match_set_name_x  #288 (line in Coconut source)

                    raise TypeError(f"no ToJSON instance for {type(x).__name__}")  #289 (line in Coconut source)



            if _coconut_match_check_0 is False:  #266 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON:', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)
            return None  #266 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #266 (line in Coconut source)



def omitField(x: T.Any) -> bool:  #292 (line in Coconut source)
    """
    omitField :: ToJSON a => a -> Bool
    -- whether omitNothingFields and pairOmit leave x out
    """  #296 (line in Coconut source)
    return x is None or (isinstance)(x, Nothing)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omitField)  #292 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #300 (line in Coconut source)
    return sorted(xs) if all(((isinstance)(x, (int, float, str, Scientific)) for x in xs)) else list(xs)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #300 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def genericToJSON(opts: Options, x: T.Any) -> Value:  #304 (line in Coconut source)
    """
    genericToJSON :: (Generic a, GToJSON (Rep a)) => Options -> a -> Value
    -- the Value for a data type (or a variant of a union), as opts say
    """  #308 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #310 (line in Coconut source)
    _coconut_where_name_0 = opts.constructorTagModifier(type(x).__name__)  #311 (line in Coconut source)


    if _coconut_where_base_0 is not None or opts.tagSingleConstructors:  #309 (line in Coconut source)
        return _coconut_tail_call_of(_encode_variant)(opts, _coconut_where_name_0, x)  #309 (line in Coconut source)
    return _coconut_tail_call_of(_encode_fields)(opts, x)  #309 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToJSON)  #304 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def _encode_fields(opts: Options, x: T.Any) -> Value:  #314 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(x._fields) == 1 and _variant_base(type(x)) is None:  #316 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(getattr(x, x._fields[0]))  #315 (line in Coconut source)
    return Object(  #317 (line in Coconut source)
                _coconut_frozendict({opts.fieldLabelModifier(name): toJSON(getattr(x, name)) for name in x._fields  #319 (line in Coconut source)
                if not (opts.omitNothingFields and omitField(getattr(x, name)))}))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_fields)  #314 (line in Coconut source)


def _encode_variant(opts: Options, name: str, x: T.Any) -> Value:  #326 (line in Coconut source)
    if opts.allNullaryToStringTag and _all_nullary((type(x) if (__coconut_none_coalesce_0__ := _variant_base(type(x))) is None else __coconut_none_coalesce_0__)) and not x._fields:  #327 (line in Coconut source)
        return String(name)  #328 (line in Coconut source)
    fields = _encode_fields(opts, x)  #329 (line in Coconut source)
    _coconut_case_match_to_1 = opts.sumEncoding  #330 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #331 (line in Coconut source)
    if TYPE_CHECKING:  #331 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #331 (line in Coconut source)
        _coconut_match_set_name_tag = _coconut_sentinel  #331 (line in Coconut source)
        tag = _coconut_sentinel  #331 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject):  #331 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TaggedObject and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, TaggedObject, 'TaggedObject', 2)  #331 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #331 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_match_temp_27[0]  #331 (line in Coconut source)
            _coconut_case_match_check_1 = True  #331 (line in Coconut source)
    if _coconut_case_match_check_1:  #331 (line in Coconut source)
        tag = _coconut_match_set_name_tag  #331 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #331 (line in Coconut source)
        return Object(_coconut_frozendict({tag: String(name)}) | T.cast(T.Any, fields).items)  #331 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #332 (line in Coconut source)
        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #332 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue):  #332 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is UntaggedValue and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, UntaggedValue, 'UntaggedValue', 0)  #332 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #332 (line in Coconut source)
                _coconut_case_match_check_1 = True  #332 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #332 (line in Coconut source)
            return fields if x._fields else String(name)  #332 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #333 (line in Coconut source)
        if TYPE_CHECKING:  #333 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #333 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField):  #333 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ObjectWithSingleField and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #333 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #333 (line in Coconut source)
                _coconut_case_match_check_1 = True  #333 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #333 (line in Coconut source)
            return Object(_coconut_frozendict({name: fields if x._fields else emptyArray}))  #333 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #334 (line in Coconut source)
        if TYPE_CHECKING:  #334 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #334 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #334 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TwoElemArray and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, TwoElemArray, 'TwoElemArray', 0)  #334 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #334 (line in Coconut source)
                _coconut_case_match_check_1 = True  #334 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #334 (line in Coconut source)
            return Array((String(name), fields if x._fields else emptyArray))  #334 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #330 (line in Coconut source)
        if TYPE_CHECKING:  #330 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #330 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject) or _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue) or _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField) or _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #330 (line in Coconut source)
                _coconut.match_already_handled()  #330 (line in Coconut source)
            else:  #330 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #330 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #330 (line in Coconut source)

    raise _coconut_MatchError('return match opts.sumEncoding:', _coconut_case_match_to_1)  #330 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_variant)  #326 (line in Coconut source)


if TYPE_CHECKING:  #337 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    def toJSONKey(x: T.Any) -> Maybe[str]:  #337 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #337 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #337 (line in Coconut source)
else:  #337 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Maybe[str]'})  #344 (line in Coconut source)
    def toJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #337 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #337 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #337 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #337 (line in Coconut source)
        while True:  #337 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #337 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #337 (line in Coconut source)

            if TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #337 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #337 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #337 (line in Coconut source)
            if not _coconut_match_check_1:  #346 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
                if TYPE_CHECKING:  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #346 (line in Coconut source)
                    x = _coconut_sentinel  #346 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #346 (line in Coconut source)
                    if not _coconut_match_kwargs:  #346 (line in Coconut source)
                        _coconut_match_check_1 = True  #346 (line in Coconut source)
                if _coconut_match_check_1:  #346 (line in Coconut source)
                    x = _coconut_match_set_name_x  #346 (line in Coconut source)
                    if (defines)(x, "__toJSONKey__"):  #346 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(method(x, "__toJSONKey__")())  #346 (line in Coconut source)
                    else:  #346 (line in Coconut source)
                        _coconut_match_check_1 = False  #346 (line in Coconut source)

            if not _coconut_match_check_1:  #347 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
                if TYPE_CHECKING:  #347 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #347 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #347 (line in Coconut source)
                    x = _coconut_sentinel  #347 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #347 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, str):  #347 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #347 (line in Coconut source)
                        if not _coconut_match_kwargs:  #347 (line in Coconut source)
                            _coconut_match_check_1 = True  #347 (line in Coconut source)
                if _coconut_match_check_1:  #347 (line in Coconut source)
                    x = _coconut_match_set_name_x  #347 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #347 (line in Coconut source)

            if not _coconut_match_check_1:  #348 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #348 (line in Coconut source)
                if TYPE_CHECKING:  #348 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #348 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #348 (line in Coconut source)
                    x = _coconut_sentinel  #348 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #348 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #348 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, bool):  #348 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_1 = True  #348 (line in Coconut source)
                if _coconut_match_check_1:  #348 (line in Coconut source)
                    x = _coconut_match_set_name_x  #348 (line in Coconut source)

                    return _coconut_tail_call_of(Just)("true" if x else "false")  #348 (line in Coconut source)

            if not _coconut_match_check_1:  #349 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #349 (line in Coconut source)
                if TYPE_CHECKING:  #349 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #349 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #349 (line in Coconut source)
                    x = _coconut_sentinel  #349 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #349 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_34, (int, float)):  #349 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #349 (line in Coconut source)
                        if not _coconut_match_kwargs:  #349 (line in Coconut source)
                            _coconut_match_check_1 = True  #349 (line in Coconut source)
                if _coconut_match_check_1:  #349 (line in Coconut source)
                    x = _coconut_match_set_name_x  #349 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(repr(x))  #349 (line in Coconut source)

            if not _coconut_match_check_1:  #350 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #350 (line in Coconut source)
                if TYPE_CHECKING:  #350 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #350 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #350 (line in Coconut source)
                    x = _coconut_sentinel  #350 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #350 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_35, Wrapper):  #350 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35  #350 (line in Coconut source)
                        if not _coconut_match_kwargs:  #350 (line in Coconut source)
                            _coconut_match_check_1 = True  #350 (line in Coconut source)
                if _coconut_match_check_1:  #350 (line in Coconut source)
                    x = _coconut_match_set_name_x  #350 (line in Coconut source)

                    try:  #350 (line in Coconut source)
                        _coconut_tre_check_0 = toJSONKey is _coconut_recursive_func_1  #350 (line in Coconut source)
                    except _coconut.NameError:  #350 (line in Coconut source)
                        _coconut_tre_check_0 = False  #350 (line in Coconut source)
                    if _coconut_tre_check_0:  #350 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x.unwrap())  #350 (line in Coconut source)
                        continue  #350 (line in Coconut source)
                    else:  #350 (line in Coconut source)
                        return _coconut_tail_call_of(toJSONKey)(x.unwrap())  #350 (line in Coconut source)


            if not _coconut_match_check_1:  #351 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #351 (line in Coconut source)
                if TYPE_CHECKING:  #351 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #351 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #351 (line in Coconut source)
                    x = _coconut_sentinel  #351 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #351 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #351 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #351 (line in Coconut source)
                    if not _coconut_match_kwargs:  #351 (line in Coconut source)
                        _coconut_match_check_1 = True  #351 (line in Coconut source)
                if _coconut_match_check_1:  #351 (line in Coconut source)
                    x = _coconut_match_set_name_x  #351 (line in Coconut source)
                    if _variant_base(type(x)) is not None and _all_nullary(_variant_base(type(x))):  #351 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(type(x).__name__)  #351 (line in Coconut source)
                    else:  #351 (line in Coconut source)
                        _coconut_match_check_1 = False  #351 (line in Coconut source)

            if not _coconut_match_check_1:  #352 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #352 (line in Coconut source)
                if TYPE_CHECKING:  #352 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #352 (line in Coconut source)
                if _coconut_match_args_len == 1:  #352 (line in Coconut source)
                    if not _coconut_match_kwargs:  #352 (line in Coconut source)
                        _coconut_match_check_1 = True  #352 (line in Coconut source)
                if _coconut_match_check_1:  #352 (line in Coconut source)

                    return nothing  #352 (line in Coconut source)



            if _coconut_match_check_1 is False:  #337 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSONKey:', _coconut_match_args, _coconut_match_kwargs)  #337 (line in Coconut source)
            return None  #337 (line in Coconut source)

    _coconut_recursive_func_1 = toJSONKey  #337 (line in Coconut source)



def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #355 (line in Coconut source)
    _coconut_where_keys_0 = (  #360 (line in Coconut source)
        (tuple)(  #363 (line in Coconut source)
        (map)(toJSONKey,  #362 (line in Coconut source)
        m.keys())))  #361 (line in Coconut source)


    return (Object(_coconut_frozendict({T.cast(T.Any, k).x: toJSON(v) for k, v in zip(_coconut_where_keys_0, m.values())}))  #356 (line in Coconut source)
        if all(((isinstance)(k, Just) for k in _coconut_where_keys_0))  #357 (line in Coconut source)
        else Array(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items()))))  #358 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #355 (line in Coconut source)


def _python_number(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float]:  #367 (line in Coconut source)
    return float(n) if (isinstance)(n, Scientific) else n  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_number)  #367 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _plain(v: Value, number: _coconut.typing.Callable[[T.Any], T.Any]=_python_number) -> T.Any:  #370 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #371 (line in Coconut source)
    _coconut_case_match_to_2 = v  #372 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #373 (line in Coconut source)
    if TYPE_CHECKING:  #373 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #373 (line in Coconut source)
        _coconut_match_set_name_items = _coconut_sentinel  #373 (line in Coconut source)
        items = _coconut_sentinel  #373 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Object):  #373 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Object and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Object, 'Object', 1)  #373 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #373 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_37[0]  #373 (line in Coconut source)
            _coconut_case_match_check_2 = True  #373 (line in Coconut source)
    if _coconut_case_match_check_2:  #373 (line in Coconut source)
        items = _coconut_match_set_name_items  #373 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #373 (line in Coconut source)
        return {k: _plain(item, number) for k, item in items.items()}  #374 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #375 (line in Coconut source)
        if TYPE_CHECKING:  #375 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #375 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #375 (line in Coconut source)
            elems = _coconut_sentinel  #375 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Array):  #375 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Array and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Array, 'Array', 1)  #375 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #375 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_38[0]  #375 (line in Coconut source)
                _coconut_case_match_check_2 = True  #375 (line in Coconut source)
        if _coconut_case_match_check_2:  #375 (line in Coconut source)
            elems = _coconut_match_set_name_elems  #375 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #375 (line in Coconut source)
            return [_plain(e, number) for e in elems]  #376 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #377 (line in Coconut source)
        if TYPE_CHECKING:  #377 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #377 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #377 (line in Coconut source)
            text = _coconut_sentinel  #377 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, String):  #377 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is String and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, String, 'String', 1)  #377 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #377 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_39[0]  #377 (line in Coconut source)
                _coconut_case_match_check_2 = True  #377 (line in Coconut source)
        if _coconut_case_match_check_2:  #377 (line in Coconut source)
            text = _coconut_match_set_name_text  #377 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #377 (line in Coconut source)
            return text  #378 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #379 (line in Coconut source)
        if TYPE_CHECKING:  #379 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #379 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #379 (line in Coconut source)
            n = _coconut_sentinel  #379 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Number):  #379 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Number and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Number, 'Number', 1)  #379 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #379 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_40[0]  #379 (line in Coconut source)
                _coconut_case_match_check_2 = True  #379 (line in Coconut source)
        if _coconut_case_match_check_2:  #379 (line in Coconut source)
            n = _coconut_match_set_name_n  #379 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #379 (line in Coconut source)
            return _coconut_tail_call_of(number)(n)  #380 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #381 (line in Coconut source)
        if TYPE_CHECKING:  #381 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #381 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #381 (line in Coconut source)
            b = _coconut_sentinel  #381 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Bool):  #381 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Bool and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Bool, 'Bool', 1)  #381 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #381 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_41[0]  #381 (line in Coconut source)
                _coconut_case_match_check_2 = True  #381 (line in Coconut source)
        if _coconut_case_match_check_2:  #381 (line in Coconut source)
            b = _coconut_match_set_name_b  #381 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #381 (line in Coconut source)
            return b  #382 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #383 (line in Coconut source)
        return None  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #370 (line in Coconut source)


def _from_plain(x: T.Any) -> Value:  #387 (line in Coconut source)
    """The Value for json.loads's result."""  #388 (line in Coconut source)
    _coconut_case_match_to_3 = x  #389 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #390 (line in Coconut source)
    if TYPE_CHECKING:  #390 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #390 (line in Coconut source)
    if _coconut_case_match_to_3 is None:  #390 (line in Coconut source)
        _coconut_case_match_check_3 = True  #390 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #390 (line in Coconut source)
        return Null()  #391 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #392 (line in Coconut source)
        if TYPE_CHECKING:  #392 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #392 (line in Coconut source)
            try: assert x is not None  #392 (line in Coconut source)
            finally: pass  #392 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_3, bool, 'bool', 0) is not None)):  #392 (line in Coconut source)
            _coconut_case_match_check_3 = True  #392 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #392 (line in Coconut source)
            if TYPE_CHECKING:  #392 (line in Coconut source)
                try: assert _coconut.isinstance(x, bool)  #392 (line in Coconut source)
                finally: pass  #392 (line in Coconut source)
            return Bool(x)  #393 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #394 (line in Coconut source)
        if TYPE_CHECKING:  #394 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #394 (line in Coconut source)
            try: assert not _coconut.isinstance(x, bool)  #394 (line in Coconut source)
            finally: pass  #394 (line in Coconut source)
        _coconut_case_match_check_3 = True  #394 (line in Coconut source)
        if _coconut_case_match_check_3:  #394 (line in Coconut source)
            _coconut_case_match_check_3 = False  #394 (line in Coconut source)
            if not _coconut_case_match_check_3:  #394 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_3, int, 'int', 0) is not None)):  #394 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #394 (line in Coconut source)

            if not _coconut_case_match_check_3:  #394 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_3, float, 'float', 0) is not None)):  #394 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #394 (line in Coconut source)

            if not _coconut_case_match_check_3:  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Scientific):  #394 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_3, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #394 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #394 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #394 (line in Coconut source)


        if _coconut_case_match_check_3 is True:  #394 (line in Coconut source)
            if TYPE_CHECKING:  #394 (line in Coconut source)
                try: assert _coconut.isinstance(x, (int, float, Scientific))  #394 (line in Coconut source)
                finally: pass  #394 (line in Coconut source)
            return Number(x)  #395 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #396 (line in Coconut source)
        if TYPE_CHECKING:  #396 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #396 (line in Coconut source)
            try: assert not _coconut.isinstance(x, (int, float, _coconut.unhandled_data_type(Scientific, 2)[0] or Scientific))  #396 (line in Coconut source)
            finally: pass  #396 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_3, str, 'str', 0) is not None)):  #396 (line in Coconut source)
            _coconut_case_match_check_3 = True  #396 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #396 (line in Coconut source)
            if TYPE_CHECKING:  #396 (line in Coconut source)
                try: assert _coconut.isinstance(x, str)  #396 (line in Coconut source)
                finally: pass  #396 (line in Coconut source)
            return String(x)  #397 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #398 (line in Coconut source)
        if TYPE_CHECKING:  #398 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #398 (line in Coconut source)
            try: assert not _coconut.isinstance(x, str)  #398 (line in Coconut source)
            finally: pass  #398 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, list)) and ((list is _coconut.list or _coconut_match_fields(_coconut_case_match_to_3, list, 'list', 0) is not None)):  #398 (line in Coconut source)
            _coconut_case_match_check_3 = True  #398 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #398 (line in Coconut source)
            if TYPE_CHECKING:  #398 (line in Coconut source)
                try: assert _coconut.isinstance(x, list)  #398 (line in Coconut source)
                finally: pass  #398 (line in Coconut source)
            return Array(tuple(map(_from_plain, x)))  #399 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #400 (line in Coconut source)
        if TYPE_CHECKING:  #400 (line in Coconut source)
            try: assert not _coconut.isinstance(x, list)  #400 (line in Coconut source)
            finally: pass  #400 (line in Coconut source)
        return Object(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #387 (line in Coconut source)


class _NeedsAllDigits(Exception):  #404 (line in Coconut source)
    """Raised for a Value with a number that json.dumps would write as a different one."""  #405 (line in Coconut source)


if TYPE_CHECKING:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    def _plainest(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float, Scientific]:  #408 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #408 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #408 (line in Coconut source)
else:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": '_coconut.typing.Union[int, float, Scientific]'})  #409 (line in Coconut source)
    def _plainest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #408 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #408 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

        if TYPE_CHECKING:  #408 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #408 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #408 (line in Coconut source)
        if not _coconut_match_check_2:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #411 (line in Coconut source)
            if TYPE_CHECKING:  #411 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #411 (line in Coconut source)
                n = _coconut_sentinel  #411 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #411 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_43  #411 (line in Coconut source)
                if not _coconut_match_kwargs:  #411 (line in Coconut source)
                    _coconut_match_check_2 = True  #411 (line in Coconut source)
            if _coconut_match_check_2:  #411 (line in Coconut source)
                n = _coconut_match_set_name_n  #411 (line in Coconut source)
                if not (isinstance)(n, Scientific):  #411 (line in Coconut source)
# (up to the exponent that aeson writes an integer out in full for)
                    return n  #411 (line in Coconut source)

                else:  #411 (line in Coconut source)
                    _coconut_match_check_2 = False  #411 (line in Coconut source)

        if not _coconut_match_check_2:  #413 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #413 (line in Coconut source)
            if TYPE_CHECKING:  #413 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #413 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #413 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #413 (line in Coconut source)
                n = _coconut_sentinel  #413 (line in Coconut source)
                e = _coconut_sentinel  #413 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #413 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #413 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Scientific):  #413 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_44  #413 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #413 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #413 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_45[1]  #413 (line in Coconut source)
                        if not _coconut_match_kwargs:  #413 (line in Coconut source)
                            _coconut_match_check_2 = True  #413 (line in Coconut source)
            if _coconut_match_check_2:  #413 (line in Coconut source)
                n = _coconut_match_set_name_n  #413 (line in Coconut source)
                e = _coconut_match_set_name_e  #413 (line in Coconut source)
                if e <= 1024 and isInteger(n):  #413 (line in Coconut source)

                    return int(n)  #413 (line in Coconut source)
                else:  #413 (line in Coconut source)
                    _coconut_match_check_2 = False  #413 (line in Coconut source)

        if not _coconut_match_check_2:  #414 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #414 (line in Coconut source)
            if TYPE_CHECKING:  #414 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #414 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #414 (line in Coconut source)
                n = _coconut_sentinel  #414 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #414 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #414 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_46  #414 (line in Coconut source)
                if not _coconut_match_kwargs:  #414 (line in Coconut source)
                    _coconut_match_check_2 = True  #414 (line in Coconut source)
            if _coconut_match_check_2:  #414 (line in Coconut source)
                n = _coconut_match_set_name_n  #414 (line in Coconut source)

                return _coconut_tail_call_of(_simplest)(n)  #414 (line in Coconut source)



        if _coconut_match_check_2 is False:  #408 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plainest:', _coconut_match_args, _coconut_match_kwargs)  #408 (line in Coconut source)




def _dumpable(n: _coconut.typing.Union[int, float, Scientific]) -> T.Any:  #417 (line in Coconut source)
    """A number for json.dumps to write."""  #418 (line in Coconut source)
    plain = _plainest(n)  #419 (line in Coconut source)
    if (isinstance)(plain, Scientific):  #420 (line in Coconut source)
        raise _NeedsAllDigits()  #421 (line in Coconut source)
    return plain  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumpable)  #417 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def _dumps(v: Value, indent: _coconut.typing.Optional[int]) -> bytes:  #425 (line in Coconut source)
    try:  #426 (line in Coconut source)
        text = _json.dumps(_plain(v, _dumpable), **_style(indent))  #427 (line in Coconut source)
    except _NeedsAllDigits:  #428 (line in Coconut source)
        return _coconut_tail_call_of(_written(indent, "\n", v).encode)("utf-8")  #429 (line in Coconut source)
    return _coconut_tail_call_of(text.encode)("utf-8")  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumps)  #425 (line in Coconut source)


def _style(indent: _coconut.typing.Optional[int]) -> dict[str, T.Any]:  #433 (line in Coconut source)
    return {"indent": indent, "separators": (",", ":" if indent is None else ": "), "ensure_ascii": False, "allow_nan": False}  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style)  #433 (line in Coconut source)


if TYPE_CHECKING:  #437 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    def _written(indent: _coconut.typing.Optional[int], margin: str, v: Value) -> str:  #437 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #437 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #437 (line in Coconut source)
else:  #437 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    @_coconut_match_params('0 indent, margin, v', {"indent": '_coconut.typing.Optional[int]', "margin": 'str', "v": 'Value', "return": 'str'})  #438 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #437 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #437 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #437 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #437 (line in Coconut source)

        if TYPE_CHECKING:  #437 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #437 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #437 (line in Coconut source)
        if not _coconut_match_check_3:  #440 (line in Coconut source)
            if TYPE_CHECKING:  #440 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #440 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_sentinel  #440 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #440 (line in Coconut source)
                indent = _coconut_sentinel  #440 (line in Coconut source)
                margin = _coconut_sentinel  #440 (line in Coconut source)
                items = _coconut_sentinel  #440 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #440 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #440 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #440 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #440 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Object):  #440 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Object and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, Object, 'Object', 1)  #440 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #440 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_48[0]  #440 (line in Coconut source)
                        if not _coconut_match_kwargs:  #440 (line in Coconut source)
                            _coconut_match_check_3 = True  #440 (line in Coconut source)
            if _coconut_match_check_3:  #440 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #440 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #440 (line in Coconut source)
                items = _coconut_match_set_name_items  #440 (line in Coconut source)
                if items:  #440 (line in Coconut source)

                    colon = ":" if indent is None else ": "  #441 (line in Coconut source)
                    inner = margin + " " * ((0 if indent is None else indent))  #442 (line in Coconut source)
                    return _coconut_tail_call_of(_bracketed)("{", "}", indent, margin, [  #443 (line in Coconut source)
                        _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item) for k, item in items.items()])  #444 (line in Coconut source)
                else:  #440 (line in Coconut source)
                    _coconut_match_check_3 = False  #440 (line in Coconut source)

        if not _coconut_match_check_3:  #446 (line in Coconut source)
            if TYPE_CHECKING:  #446 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #446 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #446 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_sentinel  #446 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #446 (line in Coconut source)
                indent = _coconut_sentinel  #446 (line in Coconut source)
                margin = _coconut_sentinel  #446 (line in Coconut source)
                elems = _coconut_sentinel  #446 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #446 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #446 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #446 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #446 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Array):  #446 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Array and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Array, 'Array', 1)  #446 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #446 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_50[0]  #446 (line in Coconut source)
                        if not _coconut_match_kwargs:  #446 (line in Coconut source)
                            _coconut_match_check_3 = True  #446 (line in Coconut source)
            if _coconut_match_check_3:  #446 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #446 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #446 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #446 (line in Coconut source)
                if elems:  #446 (line in Coconut source)

                    return _coconut_tail_call_of(_bracketed)("[", "]", indent, margin, [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #447 (line in Coconut source)
                else:  #446 (line in Coconut source)
                    _coconut_match_check_3 = False  #446 (line in Coconut source)

        if not _coconut_match_check_3:  #448 (line in Coconut source)
            if TYPE_CHECKING:  #448 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #448 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #448 (line in Coconut source)
                n = _coconut_sentinel  #448 (line in Coconut source)
            if _coconut_match_args_len == 3:  #448 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #448 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Number):  #448 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Number and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, Number, 'Number', 1)  #448 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #448 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_52[0]  #448 (line in Coconut source)
                        if not _coconut_match_kwargs:  #448 (line in Coconut source)
                            _coconut_match_check_3 = True  #448 (line in Coconut source)
            if _coconut_match_check_3:  #448 (line in Coconut source)
                n = _coconut_match_set_name_n  #448 (line in Coconut source)
                if (isinstance)(_plainest(n), Scientific):  #449 (line in Coconut source)

                    return _coconut_tail_call_of(formatScientific)(Generic(), nothing, T.cast(T.Any, n))  #450 (line in Coconut source)
                else:  #449 (line in Coconut source)
                    _coconut_match_check_3 = False  #448 (line in Coconut source)

        if not _coconut_match_check_3:  #451 (line in Coconut source)
            if TYPE_CHECKING:  #451 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #451 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #451 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #451 (line in Coconut source)
                indent = _coconut_sentinel  #451 (line in Coconut source)
                v = _coconut_sentinel  #451 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("indent" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #451 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #451 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #451 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_53  #451 (line in Coconut source)
                if not _coconut_match_kwargs:  #451 (line in Coconut source)
                    _coconut_match_check_3 = True  #451 (line in Coconut source)
            if _coconut_match_check_3:  #451 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #451 (line in Coconut source)
                v = _coconut_match_set_name_v  #451 (line in Coconut source)

                return _coconut_tail_call_of(_json.dumps)(_plain(v, _dumpable), **_style(indent))  #451 (line in Coconut source)



        if _coconut_match_check_3 is False:  #437 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written:', _coconut_match_args, _coconut_match_kwargs)  #437 (line in Coconut source)




def _bracketed(start: str, end: str, indent: _coconut.typing.Optional[int], margin: str, items: T.List[str]) -> str:  #454 (line in Coconut source)
    _coconut_where_gap_0 = "" if indent is None else margin + " " * indent  #456 (line in Coconut source)


    return start + f",{_coconut_where_gap_0}".join(["", *items])[1:] + ("" if indent is None else margin) + end  #455 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #454 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #459 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #464 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), None)  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #459 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #468 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), indent)  #473 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #468 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #479 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #479 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #482 (line in Coconut source)
    __slots__ = ()  #479 (line in Coconut source)
    if TYPE_CHECKING:  #479 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #479 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #479 (line in Coconut source)
    else:  #479 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #479 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #479 (line in Coconut source)
if TYPE_CHECKING:  #483 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #483 (line in Coconut source)
        __match_args__ = ('msg',)  #483 (line in Coconut source)
        def __new__(cls, msg: 'str') -> 'Error[_coconut.typing.Any]':  #483 (line in Coconut source)
            raise _coconut.NotImplementedError()  #483 (line in Coconut source)
        @_coconut.property  #483 (line in Coconut source)
        def msg(self) -> 'str':  #483 (line in Coconut source)
            raise _coconut.NotImplementedError()  #483 (line in Coconut source)
else:  #483 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #483 (line in Coconut source)
        __slots__ = ()  #483 (line in Coconut source)
class Error(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Error[_coconut_typevar_A_0], _coconut.union_variant):  #483 (line in Coconut source)
    __slots__ = ()  #483 (line in Coconut source)
    _coconut_is_data = True  #483 (line in Coconut source)
    __match_args__ = ('msg',)  #483 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #483 (line in Coconut source)
    def __eq__(self, other):  #483 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #483 (line in Coconut source)
    def __hash__(self):  #483 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #483 (line in Coconut source)
    if not TYPE_CHECKING:  #483 (line in Coconut source)
        msg: str  #483 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #483 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #483 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #483 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #483 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #483 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #483 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #483 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #483 (line in Coconut source)
if TYPE_CHECKING:  #484 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #484 (line in Coconut source)
        __match_args__ = ('x',)  #484 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #484 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #484 (line in Coconut source)
        @_coconut.property  #484 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #484 (line in Coconut source)
            raise _coconut.NotImplementedError()  #484 (line in Coconut source)
else:  #484 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.NamedTuple("Success", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #484 (line in Coconut source)
        __slots__ = ()  #484 (line in Coconut source)
class Success(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_A_0], _coconut.union_variant):  #484 (line in Coconut source)
    __slots__ = ()  #484 (line in Coconut source)
    _coconut_is_data = True  #484 (line in Coconut source)
    __match_args__ = ('x',)  #484 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #484 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #484 (line in Coconut source)
    def __eq__(self, other):  #484 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #484 (line in Coconut source)
    def __hash__(self):  #484 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #484 (line in Coconut source)
    if not TYPE_CHECKING:  #484 (line in Coconut source)
        x: _coconut_typevar_A_0  #484 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #484 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #484 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #484 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #484 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #484 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #484 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #484 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #484 (line in Coconut source)


if TYPE_CHECKING:  #479 (line in Coconut source)
    Result = _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]]  #479 (line in Coconut source)
else:  #479 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #479 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #479 (line in Coconut source)
    Result = _coconut_union_Result  #479 (line in Coconut source)

@_coconut_tco  #487 (line in Coconut source)
def _type_name(tp: T.Any) -> str:  #487 (line in Coconut source)
    if TYPE_CHECKING:  #488 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #488 (line in Coconut source)
    else:  #488 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #488 (line in Coconut source)
        if _coconut_tail_operand_0:  #488 (line in Coconut source)
            return _coconut_tail_operand_0  #488 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)("typing.", "")  #488 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #487 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #491 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"parsing {tp_name} failed, expected {expected}, but encountered {_value_type_name(v)}")  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #491 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #495 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #496 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #498 (line in Coconut source)


    if (__coconut_none_coalesce_1__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None:  #497 (line in Coconut source)
        return _coconut_tail_call_of(Right)([r.x for r in _coconut_where_items_1])  #497 (line in Coconut source)
    return __coconut_none_coalesce_1__  #497 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #495 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #501 (line in Coconut source)
# prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #503 (line in Coconut source)
        return _coconut_tail_call_of(Left)(path + _path_sep(result.x))  #503 (line in Coconut source)
    return result  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #501 (line in Coconut source)


def _path_sep(msg: str) -> str:  #506 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #506 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #510 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #512 (line in Coconut source)


    return _coconut_where_origin_0 is Maybe or _coconut_where_origin_0 is Just or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp))  #511 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #510 (line in Coconut source)


def _is_value_type(origin: T.Any) -> bool:  #515 (line in Coconut source)
    return origin is Value or (isinstance)(origin, type) and (issubclass)(origin, Value)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_value_type)  #515 (line in Coconut source)


def _is_array_type(origin: T.Any) -> bool:  #519 (line in Coconut source)
    return origin is tuple or origin in _SEQUENCES or origin in _SETS  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array_type)  #519 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def _parse(tp: T.Any, v: Value) -> Either:  #523 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #524 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_0 = type_parts(tp)  #526 (line in Coconut source)


    return _coconut_tail_call_of(_parse_as)(_coconut_where_origin_1, _coconut_where_args_0, tp, v)  #525 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #523 (line in Coconut source)


if TYPE_CHECKING:  #529 (line in Coconut source)
    @_coconut_tco  #529 (line in Coconut source)
    def _parse_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, v: Value) -> Either:  #529 (line in Coconut source)
        """_parse, given tp's origin and args."""  #529 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #529 (line in Coconut source)
else:  #529 (line in Coconut source)
    @_coconut_tco  #529 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, v', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "v": 'Value', "return": 'Either'})  #530 (line in Coconut source)
    def _parse_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #529 (line in Coconut source)
        """_parse, given tp's origin and args."""  #529 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #529 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #529 (line in Coconut source)

        if TYPE_CHECKING:  #529 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #529 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #529 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #529 (line in Coconut source)
        if not _coconut_match_check_4:  #532 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #532 (line in Coconut source)
            if TYPE_CHECKING:  #532 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #532 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #532 (line in Coconut source)
                origin = _coconut_sentinel  #532 (line in Coconut source)
                v = _coconut_sentinel  #532 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #532 (line in Coconut source)
                if (_is_value_type)(_coconut_match_args[0]):  #532 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #532 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #532 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_54  #532 (line in Coconut source)
                    if not _coconut_match_kwargs:  #532 (line in Coconut source)
                        _coconut_match_check_4 = True  #532 (line in Coconut source)
            if _coconut_match_check_4:  #532 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #532 (line in Coconut source)
                v = _coconut_match_set_name_v  #532 (line in Coconut source)

                if (isinstance)(v, origin):  #533 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(v)  #533 (line in Coconut source)
                return _coconut_tail_call_of(_mismatch)(_type_name(origin), origin.__name__, v)  #533 (line in Coconut source)

        if not _coconut_match_check_4:  #535 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #535 (line in Coconut source)
            if TYPE_CHECKING:  #535 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #535 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #535 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #535 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #535 (line in Coconut source)
                origin = _coconut_sentinel  #535 (line in Coconut source)
                args = _coconut_sentinel  #535 (line in Coconut source)
                v = _coconut_sentinel  #535 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #535 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #535 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #535 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #535 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_55  #535 (line in Coconut source)
                if not _coconut_match_kwargs:  #535 (line in Coconut source)
                    _coconut_match_check_4 = True  #535 (line in Coconut source)
            if _coconut_match_check_4:  #535 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #535 (line in Coconut source)
                args = _coconut_match_set_name_args  #535 (line in Coconut source)
                v = _coconut_match_set_name_v  #535 (line in Coconut source)
                if (defines)(origin, "__parseJSON__"):  #535 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseJSON__"))(v, *args)  #535 (line in Coconut source)
                else:  #535 (line in Coconut source)
                    _coconut_match_check_4 = False  #535 (line in Coconut source)

        if not _coconut_match_check_4:  #536 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #536 (line in Coconut source)
            if TYPE_CHECKING:  #536 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #536 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #536 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #536 (line in Coconut source)
                origin = _coconut_sentinel  #536 (line in Coconut source)
                v = _coconut_sentinel  #536 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #536 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #536 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #536 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_56  #536 (line in Coconut source)
                if not _coconut_match_kwargs:  #536 (line in Coconut source)
                    _coconut_match_check_4 = True  #536 (line in Coconut source)
            if _coconut_match_check_4:  #536 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #536 (line in Coconut source)
                v = _coconut_match_set_name_v  #536 (line in Coconut source)
                if origin is T.Any or origin is object:  #536 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_plain(v))  #536 (line in Coconut source)
                else:  #536 (line in Coconut source)
                    _coconut_match_check_4 = False  #536 (line in Coconut source)

        if not _coconut_match_check_4:  #537 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #537 (line in Coconut source)
            if TYPE_CHECKING:  #537 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #537 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #537 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #537 (line in Coconut source)
                origin = _coconut_sentinel  #537 (line in Coconut source)
                tp = _coconut_sentinel  #537 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #537 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #537 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #537 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[3]  #537 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Null):  #537 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Null and _coconut.len(_coconut_match_temp_57) == 0 else _coconut_match_data_fields(_coconut_match_temp_57, Null, 'Null', 0)  #537 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #537 (line in Coconut source)
                        if not _coconut_match_kwargs:  #537 (line in Coconut source)
                            _coconut_match_check_4 = True  #537 (line in Coconut source)
            if _coconut_match_check_4:  #537 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #537 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #537 (line in Coconut source)
                if origin is type(None) or tp is None:  #537 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #537 (line in Coconut source)
                else:  #537 (line in Coconut source)
                    _coconut_match_check_4 = False  #537 (line in Coconut source)

        if not _coconut_match_check_4:  #538 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #538 (line in Coconut source)
            if TYPE_CHECKING:  #538 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #538 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #538 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #538 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #538 (line in Coconut source)
                origin = _coconut_sentinel  #538 (line in Coconut source)
                tp = _coconut_sentinel  #538 (line in Coconut source)
                v = _coconut_sentinel  #538 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #538 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #538 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #538 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #538 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_59  #538 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_60  #538 (line in Coconut source)
                if not _coconut_match_kwargs:  #538 (line in Coconut source)
                    _coconut_match_check_4 = True  #538 (line in Coconut source)
            if _coconut_match_check_4:  #538 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #538 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #538 (line in Coconut source)
                v = _coconut_match_set_name_v  #538 (line in Coconut source)
                if origin is type(None) or tp is None:  #538 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("()", "Null", v)  #538 (line in Coconut source)
                else:  #538 (line in Coconut source)
                    _coconut_match_check_4 = False  #538 (line in Coconut source)

        if not _coconut_match_check_4:  #539 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #539 (line in Coconut source)
            if TYPE_CHECKING:  #539 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #539 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #539 (line in Coconut source)
                b = _coconut_sentinel  #539 (line in Coconut source)
            if _coconut_match_args_len == 4:  #539 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #539 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[3]  #539 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, Bool):  #539 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is Bool and _coconut.len(_coconut_match_temp_61) == 1 else _coconut_match_data_fields(_coconut_match_temp_61, Bool, 'Bool', 1)  #539 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #539 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_62[0]  #539 (line in Coconut source)
                            if not _coconut_match_kwargs:  #539 (line in Coconut source)
                                _coconut_match_check_4 = True  #539 (line in Coconut source)
            if _coconut_match_check_4:  #539 (line in Coconut source)
                b = _coconut_match_set_name_b  #539 (line in Coconut source)

                return _coconut_tail_call_of(Right)(b)  #539 (line in Coconut source)

        if not _coconut_match_check_4:  #540 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #540 (line in Coconut source)
            if TYPE_CHECKING:  #540 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #540 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #540 (line in Coconut source)
                v = _coconut_sentinel  #540 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #540 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #540 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #540 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_63  #540 (line in Coconut source)
                    if not _coconut_match_kwargs:  #540 (line in Coconut source)
                        _coconut_match_check_4 = True  #540 (line in Coconut source)
            if _coconut_match_check_4:  #540 (line in Coconut source)
                v = _coconut_match_set_name_v  #540 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Bool", "Bool", v)  #540 (line in Coconut source)

        if not _coconut_match_check_4:  #541 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #541 (line in Coconut source)
            if TYPE_CHECKING:  #541 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #541 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #541 (line in Coconut source)
                n = _coconut_sentinel  #541 (line in Coconut source)
            if _coconut_match_args_len == 4:  #541 (line in Coconut source)
                if _coconut_match_args[0] == int:  #541 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3]  #541 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Number):  #541 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Number and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, Number, 'Number', 1)  #541 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #541 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_65[0]  #541 (line in Coconut source)
                            if not _coconut_match_kwargs:  #541 (line in Coconut source)
                                _coconut_match_check_4 = True  #541 (line in Coconut source)
            if _coconut_match_check_4:  #541 (line in Coconut source)
                n = _coconut_match_set_name_n  #541 (line in Coconut source)
                if (isinstance)(n, Scientific):  #541 (line in Coconut source)

                    return _coconut_tail_call_of(_bounded(n).__bind__)(_parse_integral)  #541 (line in Coconut source)
                else:  #541 (line in Coconut source)
                    _coconut_match_check_4 = False  #541 (line in Coconut source)

        if not _coconut_match_check_4:  #542 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #542 (line in Coconut source)
            if TYPE_CHECKING:  #542 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #542 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #542 (line in Coconut source)
                n = _coconut_sentinel  #542 (line in Coconut source)
            if _coconut_match_args_len == 4:  #542 (line in Coconut source)
                if _coconut_match_args[0] == int:  #542 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[3]  #542 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, Number):  #542 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Number and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, Number, 'Number', 1)  #542 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #542 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_67[0]  #542 (line in Coconut source)
                            if not _coconut_match_kwargs:  #542 (line in Coconut source)
                                _coconut_match_check_4 = True  #542 (line in Coconut source)
            if _coconut_match_check_4:  #542 (line in Coconut source)
                n = _coconut_match_set_name_n  #542 (line in Coconut source)
                if (isinstance)(n, int) or n.is_integer():  #542 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(int(n))  #542 (line in Coconut source)
                else:  #542 (line in Coconut source)
                    _coconut_match_check_4 = False  #542 (line in Coconut source)

        if not _coconut_match_check_4:  #543 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #543 (line in Coconut source)
            if TYPE_CHECKING:  #543 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #543 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #543 (line in Coconut source)
                m = _coconut_sentinel  #543 (line in Coconut source)
            if _coconut_match_args_len == 4:  #543 (line in Coconut source)
                if _coconut_match_args[0] == int:  #543 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[3]  #543 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, Number):  #543 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is Number and _coconut.len(_coconut_match_temp_68) == 1 else _coconut_match_data_fields(_coconut_match_temp_68, Number, 'Number', 1)  #543 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #543 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_69[0]  #543 (line in Coconut source)
                            if not _coconut_match_kwargs:  #543 (line in Coconut source)
                                _coconut_match_check_4 = True  #543 (line in Coconut source)
            if _coconut_match_check_4:  #543 (line in Coconut source)
                m = _coconut_match_set_name_m  #543 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f"parsing Int failed, unexpected floating number {m}")  #543 (line in Coconut source)

        if not _coconut_match_check_4:  #544 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #544 (line in Coconut source)
            if TYPE_CHECKING:  #544 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #544 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #544 (line in Coconut source)
                v = _coconut_sentinel  #544 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #544 (line in Coconut source)
                if _coconut_match_args[0] == int:  #544 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #544 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_70  #544 (line in Coconut source)
                    if not _coconut_match_kwargs:  #544 (line in Coconut source)
                        _coconut_match_check_4 = True  #544 (line in Coconut source)
            if _coconut_match_check_4:  #544 (line in Coconut source)
                v = _coconut_match_set_name_v  #544 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Int", "Number", v)  #544 (line in Coconut source)

        if not _coconut_match_check_4:  #545 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #545 (line in Coconut source)
            if TYPE_CHECKING:  #545 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #545 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #545 (line in Coconut source)
                f = _coconut_sentinel  #545 (line in Coconut source)
            if _coconut_match_args_len == 4:  #545 (line in Coconut source)
                if _coconut_match_args[0] == float:  #545 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3]  #545 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Number):  #545 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Number and _coconut.len(_coconut_match_temp_71) == 1 else _coconut_match_data_fields(_coconut_match_temp_71, Number, 'Number', 1)  #545 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #545 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_72[0]  #545 (line in Coconut source)
                            if not _coconut_match_kwargs:  #545 (line in Coconut source)
                                _coconut_match_check_4 = True  #545 (line in Coconut source)
            if _coconut_match_check_4:  #545 (line in Coconut source)
                f = _coconut_match_set_name_f  #545 (line in Coconut source)
# (as toJSON writes the ones that JSON doesn't have)
                return _coconut_tail_call_of(Right)(float(f))  #545 (line in Coconut source)


        if not _coconut_match_check_4:  #547 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #547 (line in Coconut source)
            if TYPE_CHECKING:  #547 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #547 (line in Coconut source)
            if _coconut_match_args_len == 4:  #547 (line in Coconut source)
                if _coconut_match_args[0] == float:  #547 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[3]  #547 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Null):  #547 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Null and _coconut.len(_coconut_match_temp_73) == 0 else _coconut_match_data_fields(_coconut_match_temp_73, Null, 'Null', 0)  #547 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #547 (line in Coconut source)
                            if not _coconut_match_kwargs:  #547 (line in Coconut source)
                                _coconut_match_check_4 = True  #547 (line in Coconut source)
            if _coconut_match_check_4:  #547 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float("nan"))  #547 (line in Coconut source)

        if not _coconut_match_check_4:  #548 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #548 (line in Coconut source)
            if TYPE_CHECKING:  #548 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #548 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #548 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_sentinel  #548 (line in Coconut source)
                s = _coconut_sentinel  #548 (line in Coconut source)
            if _coconut_match_args_len == 4:  #548 (line in Coconut source)
                if _coconut_match_args[0] == float:  #548 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[3]  #548 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_76, String):  #548 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is String and _coconut.len(_coconut_match_temp_76) == 1 else _coconut_match_data_fields(_coconut_match_temp_76, String, 'String', 1)  #548 (line in Coconut source)
                        if _coconut_match_temp_77 is not None:  #548 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_77[0]  #548 (line in Coconut source)
                            _coconut_match_temp_75 = _coconut_match_temp_77[0]  #548 (line in Coconut source)
                            if not _coconut_match_kwargs:  #548 (line in Coconut source)
                                _coconut_match_check_4 = True  #548 (line in Coconut source)
            if _coconut_match_check_4:  #548 (line in Coconut source)
                _coconut_match_check_4 = False  #548 (line in Coconut source)
                if not _coconut_match_check_4:  #548 (line in Coconut source)
                    if _coconut_match_temp_75 == "+inf":  #548 (line in Coconut source)
                        _coconut_match_check_4 = True  #548 (line in Coconut source)

                if not _coconut_match_check_4:  #548 (line in Coconut source)
                    if _coconut_match_temp_75 == "-inf":  #548 (line in Coconut source)
                        _coconut_match_check_4 = True  #548 (line in Coconut source)


            if _coconut_match_check_4:  #548 (line in Coconut source)
                s = _coconut_match_set_name_s  #548 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(s))  #548 (line in Coconut source)

        if not _coconut_match_check_4:  #549 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #549 (line in Coconut source)
            if TYPE_CHECKING:  #549 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #549 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #549 (line in Coconut source)
                v = _coconut_sentinel  #549 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #549 (line in Coconut source)
                if _coconut_match_args[0] == float:  #549 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #549 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_78  #549 (line in Coconut source)
                    if not _coconut_match_kwargs:  #549 (line in Coconut source)
                        _coconut_match_check_4 = True  #549 (line in Coconut source)
            if _coconut_match_check_4:  #549 (line in Coconut source)
                v = _coconut_match_set_name_v  #549 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #549 (line in Coconut source)

        if not _coconut_match_check_4:  #550 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #550 (line in Coconut source)
            if TYPE_CHECKING:  #550 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #550 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #550 (line in Coconut source)
                text = _coconut_sentinel  #550 (line in Coconut source)
            if _coconut_match_args_len == 4:  #550 (line in Coconut source)
                if _coconut_match_args[0] == str:  #550 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[3]  #550 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_79, String):  #550 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is String and _coconut.len(_coconut_match_temp_79) == 1 else _coconut_match_data_fields(_coconut_match_temp_79, String, 'String', 1)  #550 (line in Coconut source)
                        if _coconut_match_temp_80 is not None:  #550 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_80[0]  #550 (line in Coconut source)
                            if not _coconut_match_kwargs:  #550 (line in Coconut source)
                                _coconut_match_check_4 = True  #550 (line in Coconut source)
            if _coconut_match_check_4:  #550 (line in Coconut source)
                text = _coconut_match_set_name_text  #550 (line in Coconut source)

                return _coconut_tail_call_of(Right)(text)  #550 (line in Coconut source)

        if not _coconut_match_check_4:  #551 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #551 (line in Coconut source)
            if TYPE_CHECKING:  #551 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #551 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #551 (line in Coconut source)
                v = _coconut_sentinel  #551 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #551 (line in Coconut source)
                if _coconut_match_args[0] == str:  #551 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #551 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_81  #551 (line in Coconut source)
                    if not _coconut_match_kwargs:  #551 (line in Coconut source)
                        _coconut_match_check_4 = True  #551 (line in Coconut source)
            if _coconut_match_check_4:  #551 (line in Coconut source)
                v = _coconut_match_set_name_v  #551 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #551 (line in Coconut source)

        if not _coconut_match_check_4:  #552 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #552 (line in Coconut source)
            if TYPE_CHECKING:  #552 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #552 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #552 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #552 (line in Coconut source)
                origin = _coconut_sentinel  #552 (line in Coconut source)
                v = _coconut_sentinel  #552 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #552 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #552 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #552 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_82  #552 (line in Coconut source)
                if not _coconut_match_kwargs:  #552 (line in Coconut source)
                    _coconut_match_check_4 = True  #552 (line in Coconut source)
            if _coconut_match_check_4:  #552 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #552 (line in Coconut source)
                v = _coconut_match_set_name_v  #552 (line in Coconut source)
                if (_is_subclass)(origin, int):  #552 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_int_type)(origin, v)  #552 (line in Coconut source)
                else:  #552 (line in Coconut source)
                    _coconut_match_check_4 = False  #552 (line in Coconut source)

        if not _coconut_match_check_4:  #553 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #553 (line in Coconut source)
            if TYPE_CHECKING:  #553 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #553 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #553 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #553 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #553 (line in Coconut source)
                args = _coconut_sentinel  #553 (line in Coconut source)
                tp = _coconut_sentinel  #553 (line in Coconut source)
                v = _coconut_sentinel  #553 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #553 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #553 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #553 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #553 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #553 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_83  #553 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_84  #553 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_85  #553 (line in Coconut source)
                    if not _coconut_match_kwargs:  #553 (line in Coconut source)
                        _coconut_match_check_4 = True  #553 (line in Coconut source)
            if _coconut_match_check_4:  #553 (line in Coconut source)
                args = _coconut_match_set_name_args  #553 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #553 (line in Coconut source)
                v = _coconut_match_set_name_v  #553 (line in Coconut source)

                return _coconut_tail_call_of(_parse_union)(tp, args, v)  #553 (line in Coconut source)

        if not _coconut_match_check_4:  #554 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #554 (line in Coconut source)
            if TYPE_CHECKING:  #554 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #554 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #554 (line in Coconut source)
                origin = _coconut_sentinel  #554 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #554 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #554 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[3]  #554 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, Null):  #554 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_temp_86 if _coconut_type(_coconut_match_temp_86) is Null and _coconut.len(_coconut_match_temp_86) == 0 else _coconut_match_data_fields(_coconut_match_temp_86, Null, 'Null', 0)  #554 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #554 (line in Coconut source)
                        if not _coconut_match_kwargs:  #554 (line in Coconut source)
                            _coconut_match_check_4 = True  #554 (line in Coconut source)
            if _coconut_match_check_4:  #554 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #554 (line in Coconut source)
                if origin is Maybe or origin is Just:  #554 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #554 (line in Coconut source)
                else:  #554 (line in Coconut source)
                    _coconut_match_check_4 = False  #554 (line in Coconut source)

        if not _coconut_match_check_4:  #555 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #555 (line in Coconut source)
            if TYPE_CHECKING:  #555 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #555 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #555 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #555 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #555 (line in Coconut source)
                origin = _coconut_sentinel  #555 (line in Coconut source)
                args = _coconut_sentinel  #555 (line in Coconut source)
                v = _coconut_sentinel  #555 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #555 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #555 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #555 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #555 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_88  #555 (line in Coconut source)
                if not _coconut_match_kwargs:  #555 (line in Coconut source)
                    _coconut_match_check_4 = True  #555 (line in Coconut source)
            if _coconut_match_check_4:  #555 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #555 (line in Coconut source)
                args = _coconut_match_set_name_args  #555 (line in Coconut source)
                v = _coconut_match_set_name_v  #555 (line in Coconut source)
                if origin is Maybe or origin is Just:  #555 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Just, _parse(args[0] if args else T.Any, v))  #555 (line in Coconut source)
                else:  #555 (line in Coconut source)
                    _coconut_match_check_4 = False  #555 (line in Coconut source)

        if not _coconut_match_check_4:  #558 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #558 (line in Coconut source)
            if TYPE_CHECKING:  #558 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #558 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #558 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #558 (line in Coconut source)
                args = _coconut_sentinel  #558 (line in Coconut source)
                items = _coconut_sentinel  #558 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #558 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #558 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #558 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[3]  #558 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_89, Object):  #558 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_89 if _coconut_type(_coconut_match_temp_89) is Object and _coconut.len(_coconut_match_temp_89) == 1 else _coconut_match_data_fields(_coconut_match_temp_89, Object, 'Object', 1)  #558 (line in Coconut source)
                        if _coconut_match_temp_90 is not None:  #558 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_90[0]  #558 (line in Coconut source)
                            if not _coconut_match_kwargs:  #558 (line in Coconut source)
                                _coconut_match_check_4 = True  #558 (line in Coconut source)
            if _coconut_match_check_4:  #558 (line in Coconut source)
                args = _coconut_match_set_name_args  #558 (line in Coconut source)
                items = _coconut_match_set_name_items  #558 (line in Coconut source)
                if len(items) == 1 and ("Left" in items or "Right" in items):  #558 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_either)(args, items)  #559 (line in Coconut source)
                else:  #558 (line in Coconut source)
                    _coconut_match_check_4 = False  #558 (line in Coconut source)

        if not _coconut_match_check_4:  #561 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #561 (line in Coconut source)
            if TYPE_CHECKING:  #561 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #561 (line in Coconut source)
            if _coconut_match_args_len == 4:  #561 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #561 (line in Coconut source)
                    if not _coconut_match_kwargs:  #561 (line in Coconut source)
                        _coconut_match_check_4 = True  #561 (line in Coconut source)
            if _coconut_match_check_4:  #561 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #561 (line in Coconut source)
                    'parsing Either failed, expected an object with a single property "Left" or "Right"')  #562 (line in Coconut source)

        if not _coconut_match_check_4:  #564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #564 (line in Coconut source)
            if TYPE_CHECKING:  #564 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #564 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #564 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #564 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #564 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #564 (line in Coconut source)
                origin = _coconut_sentinel  #564 (line in Coconut source)
                args = _coconut_sentinel  #564 (line in Coconut source)
                tp = _coconut_sentinel  #564 (line in Coconut source)
                elems = _coconut_sentinel  #564 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #564 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #564 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #564 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #564 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[2]  #564 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[3]  #564 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_91, Array):  #564 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut_match_temp_91 if _coconut_type(_coconut_match_temp_91) is Array and _coconut.len(_coconut_match_temp_91) == 1 else _coconut_match_data_fields(_coconut_match_temp_91, Array, 'Array', 1)  #564 (line in Coconut source)
                        if _coconut_match_temp_92 is not None:  #564 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_92[0]  #564 (line in Coconut source)
                            if not _coconut_match_kwargs:  #564 (line in Coconut source)
                                _coconut_match_check_4 = True  #564 (line in Coconut source)
            if _coconut_match_check_4:  #564 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #564 (line in Coconut source)
                args = _coconut_match_set_name_args  #564 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #564 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #564 (line in Coconut source)

                return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #564 (line in Coconut source)

        if not _coconut_match_check_4:  #565 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #565 (line in Coconut source)
            if TYPE_CHECKING:  #565 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #565 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #565 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #565 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #565 (line in Coconut source)
                origin = _coconut_sentinel  #565 (line in Coconut source)
                tp = _coconut_sentinel  #565 (line in Coconut source)
                v = _coconut_sentinel  #565 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #565 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #565 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #565 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #565 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #565 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_93  #565 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_94  #565 (line in Coconut source)
                    if not _coconut_match_kwargs:  #565 (line in Coconut source)
                        _coconut_match_check_4 = True  #565 (line in Coconut source)
            if _coconut_match_check_4:  #565 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #565 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #565 (line in Coconut source)
                v = _coconut_match_set_name_v  #565 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #565 (line in Coconut source)

        if not _coconut_match_check_4:  #566 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #566 (line in Coconut source)
            if TYPE_CHECKING:  #566 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #566 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #566 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #566 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #566 (line in Coconut source)
                origin = _coconut_sentinel  #566 (line in Coconut source)
                args = _coconut_sentinel  #566 (line in Coconut source)
                items = _coconut_sentinel  #566 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #566 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #566 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #566 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[3]  #566 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Object):  #566 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_temp_95 if _coconut_type(_coconut_match_temp_95) is Object and _coconut.len(_coconut_match_temp_95) == 1 else _coconut_match_data_fields(_coconut_match_temp_95, Object, 'Object', 1)  #566 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #566 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_96[0]  #566 (line in Coconut source)
                        if not _coconut_match_kwargs:  #566 (line in Coconut source)
                            _coconut_match_check_4 = True  #566 (line in Coconut source)
            if _coconut_match_check_4:  #566 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #566 (line in Coconut source)
                args = _coconut_match_set_name_args  #566 (line in Coconut source)
                items = _coconut_match_set_name_items  #566 (line in Coconut source)
                if origin in _MAPPINGS:  #566 (line in Coconut source)
# (keys that aren't text are written as an Array of pairs)
                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #566 (line in Coconut source)

                else:  #566 (line in Coconut source)
                    _coconut_match_check_4 = False  #566 (line in Coconut source)

        if not _coconut_match_check_4:  #568 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #568 (line in Coconut source)
            if TYPE_CHECKING:  #568 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #568 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #568 (line in Coconut source)
                _coconut_match_set_name_key_tp = _coconut_sentinel  #568 (line in Coconut source)
                _coconut_match_set_name_value_tp = _coconut_sentinel  #568 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #568 (line in Coconut source)
                origin = _coconut_sentinel  #568 (line in Coconut source)
                key_tp = _coconut_sentinel  #568 (line in Coconut source)
                value_tp = _coconut_sentinel  #568 (line in Coconut source)
                elems = _coconut_sentinel  #568 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #568 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #568 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1]  #568 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[3]  #568 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list) or _coconut.isinstance(_coconut_match_temp_97, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_97) == 2) and (_coconut.isinstance(_coconut_match_temp_98, Array)):  #568 (line in Coconut source)
                    _coconut_match_set_name_key_tp = _coconut_match_temp_97[0]  #568 (line in Coconut source)
                    _coconut_match_set_name_value_tp = _coconut_match_temp_97[1]  #568 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is Array and _coconut.len(_coconut_match_temp_98) == 1 else _coconut_match_data_fields(_coconut_match_temp_98, Array, 'Array', 1)  #568 (line in Coconut source)
                    if _coconut_match_temp_99 is not None:  #568 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_99[0]  #568 (line in Coconut source)
                        if not _coconut_match_kwargs:  #568 (line in Coconut source)
                            _coconut_match_check_4 = True  #568 (line in Coconut source)
            if _coconut_match_check_4:  #568 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #568 (line in Coconut source)
                key_tp = _coconut_match_set_name_key_tp  #568 (line in Coconut source)
                value_tp = _coconut_match_set_name_value_tp  #568 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #568 (line in Coconut source)
                if origin in _MAPPINGS and key_tp not in (str, int):  #568 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_97, _coconut.str_like_types)):  #568 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #568 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(elems)))  #569 (line in Coconut source)
                else:  #568 (line in Coconut source)
                    _coconut_match_check_4 = False  #568 (line in Coconut source)

        if not _coconut_match_check_4:  #570 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #570 (line in Coconut source)
            if TYPE_CHECKING:  #570 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #570 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #570 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #570 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #570 (line in Coconut source)
                origin = _coconut_sentinel  #570 (line in Coconut source)
                tp = _coconut_sentinel  #570 (line in Coconut source)
                v = _coconut_sentinel  #570 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #570 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #570 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #570 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #570 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_100  #570 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_101  #570 (line in Coconut source)
                if not _coconut_match_kwargs:  #570 (line in Coconut source)
                    _coconut_match_check_4 = True  #570 (line in Coconut source)
            if _coconut_match_check_4:  #570 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #570 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #570 (line in Coconut source)
                v = _coconut_match_set_name_v  #570 (line in Coconut source)
                if origin in _MAPPINGS:  #570 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #570 (line in Coconut source)
                else:  #570 (line in Coconut source)
                    _coconut_match_check_4 = False  #570 (line in Coconut source)

        if not _coconut_match_check_4:  #571 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #571 (line in Coconut source)
            if TYPE_CHECKING:  #571 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #571 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #571 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #571 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #571 (line in Coconut source)
                origin = _coconut_sentinel  #571 (line in Coconut source)
                args = _coconut_sentinel  #571 (line in Coconut source)
                v = _coconut_sentinel  #571 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #571 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #571 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #571 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #571 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_102  #571 (line in Coconut source)
                if not _coconut_match_kwargs:  #571 (line in Coconut source)
                    _coconut_match_check_4 = True  #571 (line in Coconut source)
            if _coconut_match_check_4:  #571 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #571 (line in Coconut source)
                args = _coconut_match_set_name_args  #571 (line in Coconut source)
                v = _coconut_match_set_name_v  #571 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #571 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin, _parse(_wrapped(origin, args), v))  #571 (line in Coconut source)
                else:  #571 (line in Coconut source)
                    _coconut_match_check_4 = False  #571 (line in Coconut source)

        if not _coconut_match_check_4:  #572 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #572 (line in Coconut source)
            if TYPE_CHECKING:  #572 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #572 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #572 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #572 (line in Coconut source)
                tp = _coconut_sentinel  #572 (line in Coconut source)
                v = _coconut_sentinel  #572 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #572 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #572 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #572 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_103  #572 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_104  #572 (line in Coconut source)
                if not _coconut_match_kwargs:  #572 (line in Coconut source)
                    _coconut_match_check_4 = True  #572 (line in Coconut source)
            if _coconut_match_check_4:  #572 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #572 (line in Coconut source)
                v = _coconut_match_set_name_v  #572 (line in Coconut source)
                if _is_data(tp):  #572 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseJSON)(defaultOptions, tp, v)  #572 (line in Coconut source)
                else:  #572 (line in Coconut source)
                    _coconut_match_check_4 = False  #572 (line in Coconut source)

        if not _coconut_match_check_4:  #573 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #573 (line in Coconut source)
            if TYPE_CHECKING:  #573 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #573 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #573 (line in Coconut source)
                tp = _coconut_sentinel  #573 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #573 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #573 (line in Coconut source)
                if not _coconut_match_kwargs:  #573 (line in Coconut source)
                    _coconut_match_check_4 = True  #573 (line in Coconut source)
            if _coconut_match_check_4:  #573 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #573 (line in Coconut source)

                raise TypeError("no FromJSON instance for " + _type_name(tp))  #574 (line in Coconut source)



        if _coconut_match_check_4 is False:  #529 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as:', _coconut_match_args, _coconut_match_kwargs)  #529 (line in Coconut source)




def _is_subclass(origin: T.Any, cls: type) -> bool:  #577 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, cls)  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #577 (line in Coconut source)


def _wrapped(newtype: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #580 (line in Coconut source)
    """The type that a newtype wraps."""  #581 (line in Coconut source)
    return (  #582 (line in Coconut source)
        (next)(  #585 (line in Coconut source)
        (iter)(  #584 (line in Coconut source)
        field_types(newtype, args).values())))  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #580 (line in Coconut source)


def _is_data(tp: T.Any) -> bool:  #589 (line in Coconut source)
    """Whether tp is a data type or a union."""  #590 (line in Coconut source)
    _coconut_where_origin_2 = type_parts(tp)[0]  #592 (line in Coconut source)


    return (hasattr)(_coconut_where_origin_2, "_fields") or (isinstance)(_coconut_where_origin_2, type) and bool(_cases(_coconut_where_origin_2))  #591 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #589 (line in Coconut source)


if TYPE_CHECKING:  #595 (line in Coconut source)
    @_coconut_tco  #595 (line in Coconut source)
    def _bounded(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _coconut.typing.Union[int, float, Scientific]]:  #595 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #595 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #595 (line in Coconut source)
else:  #595 (line in Coconut source)
    @_coconut_tco  #595 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _coconut.typing.Union[int, float, Scientific]]'})  #596 (line in Coconut source)
    def _bounded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #595 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #595 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #595 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #595 (line in Coconut source)

        if TYPE_CHECKING:  #595 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #595 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #595 (line in Coconut source)
        if not _coconut_match_check_5:  #598 (line in Coconut source)
            if TYPE_CHECKING:  #598 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #598 (line in Coconut source)
                e = _coconut_sentinel  #598 (line in Coconut source)
            if _coconut_match_args_len == 1:  #598 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0]  #598 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_105, Scientific):  #598 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_fields(_coconut_match_temp_105, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #598 (line in Coconut source)
                    if _coconut_match_temp_106 is not None:  #598 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_106[1]  #598 (line in Coconut source)
                        if not _coconut_match_kwargs:  #598 (line in Coconut source)
                            _coconut_match_check_5 = True  #598 (line in Coconut source)
            if _coconut_match_check_5:  #598 (line in Coconut source)
                e = _coconut_match_set_name_e  #598 (line in Coconut source)
                if abs(e) > 1024:  #598 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #598 (line in Coconut source)
                        f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #599 (line in Coconut source)
                else:  #598 (line in Coconut source)
                    _coconut_match_check_5 = False  #598 (line in Coconut source)

        if not _coconut_match_check_5:  #601 (line in Coconut source)
            if TYPE_CHECKING:  #601 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #601 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #601 (line in Coconut source)
                n = _coconut_sentinel  #601 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #601 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #601 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_107  #601 (line in Coconut source)
                if not _coconut_match_kwargs:  #601 (line in Coconut source)
                    _coconut_match_check_5 = True  #601 (line in Coconut source)
            if _coconut_match_check_5:  #601 (line in Coconut source)
                n = _coconut_match_set_name_n  #601 (line in Coconut source)

                return _coconut_tail_call_of(Right)(n)  #601 (line in Coconut source)



        if _coconut_match_check_5 is False:  #595 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounded:', _coconut_match_args, _coconut_match_kwargs)  #595 (line in Coconut source)




@_coconut_tco  #604 (line in Coconut source)
def _parse_integral(n: T.Any) -> Either:  #604 (line in Coconut source)
    if isInteger(n):  #605 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(n))  #605 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"parsing Int failed, unexpected floating number {n}")  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_integral)  #604 (line in Coconut source)


if TYPE_CHECKING:  #608 (line in Coconut source)
    @_coconut_tco  #608 (line in Coconut source)
    def _exact(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _Fraction]:  #608 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #608 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #608 (line in Coconut source)
else:  #608 (line in Coconut source)
    @_coconut_tco  #608 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _Fraction]'})  #609 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #608 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #608 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #608 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #608 (line in Coconut source)

        if TYPE_CHECKING:  #608 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #608 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #608 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #608 (line in Coconut source)
        if not _coconut_match_check_6:  #611 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #611 (line in Coconut source)
            if TYPE_CHECKING:  #611 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #611 (line in Coconut source)
                n = _coconut_sentinel  #611 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #611 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #611 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_108, Scientific):  #611 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_108  #611 (line in Coconut source)
                    if not _coconut_match_kwargs:  #611 (line in Coconut source)
                        _coconut_match_check_6 = True  #611 (line in Coconut source)
            if _coconut_match_check_6:  #611 (line in Coconut source)
                n = _coconut_match_set_name_n  #611 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_Fraction, _bounded(n))  #611 (line in Coconut source)

        if not _coconut_match_check_6:  #612 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #612 (line in Coconut source)
            if TYPE_CHECKING:  #612 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #612 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #612 (line in Coconut source)
                n = _coconut_sentinel  #612 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #612 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #612 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_109  #612 (line in Coconut source)
                if not _coconut_match_kwargs:  #612 (line in Coconut source)
                    _coconut_match_check_6 = True  #612 (line in Coconut source)
            if _coconut_match_check_6:  #612 (line in Coconut source)
                n = _coconut_match_set_name_n  #612 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(str(n)))  #612 (line in Coconut source)



        if _coconut_match_check_6 is False:  #608 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact:', _coconut_match_args, _coconut_match_kwargs)  #608 (line in Coconut source)




@_coconut_tco  #615 (line in Coconut source)
def _parse_int_type(tp: T.Any, v: Value) -> Either:  #615 (line in Coconut source)
    """Natural, or one of the sized integers of Data.Int and Data.Word."""  #616 (line in Coconut source)
    return _coconut_tail_call_of(_parse(int, v).__bind__)(lambda n:  #617 (line in Coconut source)
        (lambda x: (  #618 (line in Coconut source)
            Right(x) if x is not None and int(x) == n  #619 (line in Coconut source)
            else Left(f"parsing {tp.__name__} failed, value is out of range: {n}")))(  #620 (line in Coconut source)
        (safe_call(tp, n)).result_or(None)))  #618 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_int_type)  #615 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #625 (line in Coconut source)
    if (__coconut_none_coalesce_2__ := next((r for r in (_parse(a, v) for a in args) if (isinstance)(r, Right)), None)) is None:  #626 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #626 (line in Coconut source)
            f"parsing {_type_name(tp)} failed, no alternative matched {_value_type_name(v)}")  #627 (line in Coconut source)
    return __coconut_none_coalesce_2__  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #625 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #631 (line in Coconut source)
    if "Left" in items:  #633 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"])))  #632 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Right, _at('.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"])))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #631 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #638 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #639 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping, frozendict)  #640 (line in Coconut source)


if TYPE_CHECKING:  #643 (line in Coconut source)
    @_coconut_tco  #643 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #643 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #643 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #643 (line in Coconut source)
else:  #643 (line in Coconut source)
    @_coconut_tco  #643 (line in Coconut source)
    @_coconut_match_params('1 tp, origin, args, elems', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "elems": 'T.Tuple[Value, ...]', "return": 'Either'})  #644 (line in Coconut source)
    def _parse_array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #643 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #643 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #643 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #643 (line in Coconut source)

        if TYPE_CHECKING:  #643 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #643 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #643 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #643 (line in Coconut source)
        if not _coconut_match_check_7:  #647 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #647 (line in Coconut source)
            if TYPE_CHECKING:  #647 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #647 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #647 (line in Coconut source)
                elem_tp = _coconut_sentinel  #647 (line in Coconut source)
                elems = _coconut_sentinel  #647 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #647 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #647 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_args[2]  #647 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #647 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list) or _coconut.isinstance(_coconut_match_temp_110, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_110) == 2) and (_coconut_match_temp_110[1] == Ellipsis):  #647 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_110[0]  #647 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_111  #647 (line in Coconut source)
                        if not _coconut_match_kwargs:  #647 (line in Coconut source)
                            _coconut_match_check_7 = True  #647 (line in Coconut source)
            if _coconut_match_check_7:  #647 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #647 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #647 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_110, _coconut.str_like_types)):  #647 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_array:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #647 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #647 (line in Coconut source)

        if not _coconut_match_check_7:  #648 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #648 (line in Coconut source)
            if TYPE_CHECKING:  #648 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #648 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #648 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #648 (line in Coconut source)
                args = _coconut_sentinel  #648 (line in Coconut source)
                elems = _coconut_sentinel  #648 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #648 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #648 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #648 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #648 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_112  #648 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_113  #648 (line in Coconut source)
                    if not _coconut_match_kwargs:  #648 (line in Coconut source)
                        _coconut_match_check_7 = True  #648 (line in Coconut source)
            if _coconut_match_check_7:  #648 (line in Coconut source)
                args = _coconut_match_set_name_args  #648 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #648 (line in Coconut source)
                if args and len(args) != len(elems):  #648 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #648 (line in Coconut source)
                        f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #649 (line in Coconut source)
                else:  #648 (line in Coconut source)
                    _coconut_match_check_7 = False  #648 (line in Coconut source)

        if not _coconut_match_check_7:  #651 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #651 (line in Coconut source)
            if TYPE_CHECKING:  #651 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #651 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #651 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #651 (line in Coconut source)
                args = _coconut_sentinel  #651 (line in Coconut source)
                elems = _coconut_sentinel  #651 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #651 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #651 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #651 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #651 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_114  #651 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_115  #651 (line in Coconut source)
                    if not _coconut_match_kwargs:  #651 (line in Coconut source)
                        _coconut_match_check_7 = True  #651 (line in Coconut source)
            if _coconut_match_check_7:  #651 (line in Coconut source)
                args = _coconut_match_set_name_args  #651 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #651 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #651 (line in Coconut source)

        if not _coconut_match_check_7:  #652 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #652 (line in Coconut source)
            if TYPE_CHECKING:  #652 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #652 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #652 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #652 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #652 (line in Coconut source)
                origin = _coconut_sentinel  #652 (line in Coconut source)
                args = _coconut_sentinel  #652 (line in Coconut source)
                elems = _coconut_sentinel  #652 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #652 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #652 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #652 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #652 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_116  #652 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_117  #652 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_118  #652 (line in Coconut source)
                if not _coconut_match_kwargs:  #652 (line in Coconut source)
                    _coconut_match_check_7 = True  #652 (line in Coconut source)
            if _coconut_match_check_7:  #652 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #652 (line in Coconut source)
                args = _coconut_match_set_name_args  #652 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #652 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #652 (line in Coconut source)
                    origin if origin in (list, frozenset, set) else list if origin in _SEQUENCES else frozenset,  #653 (line in Coconut source)
                    _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #652 (line in Coconut source)



        if _coconut_match_check_7 is False:  #643 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array:', _coconut_match_args, _coconut_match_kwargs)  #643 (line in Coconut source)




@_coconut_tco  #657 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #657 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at(f"[{i}]", _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #657 (line in Coconut source)


if TYPE_CHECKING:  #661 (line in Coconut source)
    @_coconut_tco  #661 (line in Coconut source)
    def fromJSONKey(tp: T.Any, key: str) -> Either:  #661 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #661 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #661 (line in Coconut source)
else:  #661 (line in Coconut source)
    @_coconut_tco  #661 (line in Coconut source)
    @_coconut_match_params('0 tp, key', {"tp": 'T.Any', "key": 'str', "return": 'Either'})  #667 (line in Coconut source)
    def fromJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #661 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #661 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #661 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #661 (line in Coconut source)

        if TYPE_CHECKING:  #661 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #661 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #661 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #661 (line in Coconut source)
        if not _coconut_match_check_8:  #669 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #669 (line in Coconut source)
            if TYPE_CHECKING:  #669 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #669 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #669 (line in Coconut source)
                tp = _coconut_sentinel  #669 (line in Coconut source)
                key = _coconut_sentinel  #669 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #669 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #669 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #669 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_119  #669 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_120  #669 (line in Coconut source)
                if not _coconut_match_kwargs:  #669 (line in Coconut source)
                    _coconut_match_check_8 = True  #669 (line in Coconut source)
            if _coconut_match_check_8:  #669 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #669 (line in Coconut source)
                key = _coconut_match_set_name_key  #669 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__parseJSONKey__"):  #670 (line in Coconut source)

                    return _coconut_tail_call_of(method(type_parts(tp)[0], "__parseJSONKey__"))(key)  #671 (line in Coconut source)
                else:  #670 (line in Coconut source)
                    _coconut_match_check_8 = False  #669 (line in Coconut source)

        if not _coconut_match_check_8:  #672 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #672 (line in Coconut source)
            if TYPE_CHECKING:  #672 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #672 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #672 (line in Coconut source)
                key = _coconut_sentinel  #672 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #672 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #672 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #672 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_121  #672 (line in Coconut source)
                    if not _coconut_match_kwargs:  #672 (line in Coconut source)
                        _coconut_match_check_8 = True  #672 (line in Coconut source)
            if _coconut_match_check_8:  #672 (line in Coconut source)
                key = _coconut_match_set_name_key  #672 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(  #672 (line in Coconut source)
                    key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #673 (line in Coconut source)

        if not _coconut_match_check_8:  #675 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #675 (line in Coconut source)
            if TYPE_CHECKING:  #675 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #675 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #675 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #675 (line in Coconut source)
                tp = _coconut_sentinel  #675 (line in Coconut source)
                key = _coconut_sentinel  #675 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #675 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #675 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #675 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_122  #675 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_123  #675 (line in Coconut source)
                if not _coconut_match_kwargs:  #675 (line in Coconut source)
                    _coconut_match_check_8 = True  #675 (line in Coconut source)
            if _coconut_match_check_8:  #675 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #675 (line in Coconut source)
                key = _coconut_match_set_name_key  #675 (line in Coconut source)
                if (_is_subclass)(tp, int) or tp is float:  #675 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right,  #677 (line in Coconut source)
                        safe_call(tp, key)))  #676 (line in Coconut source)
                        .result_or)(Left(f"parsing {_haskell_names.get(tp, tp.__name__)} failed, could not parse key {key!r}"))  #678 (line in Coconut source)
                else:  #675 (line in Coconut source)
                    _coconut_match_check_8 = False  #675 (line in Coconut source)

        if not _coconut_match_check_8:  #680 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #680 (line in Coconut source)
            if TYPE_CHECKING:  #680 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #680 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #680 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #680 (line in Coconut source)
                tp = _coconut_sentinel  #680 (line in Coconut source)
                key = _coconut_sentinel  #680 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #680 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #680 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #680 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_124  #680 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_125  #680 (line in Coconut source)
                if not _coconut_match_kwargs:  #680 (line in Coconut source)
                    _coconut_match_check_8 = True  #680 (line in Coconut source)
            if _coconut_match_check_8:  #680 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #680 (line in Coconut source)
                key = _coconut_match_set_name_key  #680 (line in Coconut source)
                if (_is_subclass)(type_parts(tp)[0], Wrapper):  #680 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type_parts(tp)[0], fromJSONKey(_wrapped(*type_parts(tp)), key))  #681 (line in Coconut source)
                else:  #680 (line in Coconut source)
                    _coconut_match_check_8 = False  #680 (line in Coconut source)

        if not _coconut_match_check_8:  #683 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #683 (line in Coconut source)
            if TYPE_CHECKING:  #683 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #683 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #683 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #683 (line in Coconut source)
                tp = _coconut_sentinel  #683 (line in Coconut source)
                key = _coconut_sentinel  #683 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #683 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #683 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #683 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_126  #683 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_127  #683 (line in Coconut source)
                if not _coconut_match_kwargs:  #683 (line in Coconut source)
                    _coconut_match_check_8 = True  #683 (line in Coconut source)
            if _coconut_match_check_8:  #683 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #683 (line in Coconut source)
                key = _coconut_match_set_name_key  #683 (line in Coconut source)
                if _is_data(tp):  #683 (line in Coconut source)

                    return _coconut_tail_call_of(_parse)(tp, String(key))  #683 (line in Coconut source)
                else:  #683 (line in Coconut source)
                    _coconut_match_check_8 = False  #683 (line in Coconut source)

        if not _coconut_match_check_8:  #684 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #684 (line in Coconut source)
            if TYPE_CHECKING:  #684 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #684 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #684 (line in Coconut source)
                key = _coconut_sentinel  #684 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #684 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #684 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_128  #684 (line in Coconut source)
                if not _coconut_match_kwargs:  #684 (line in Coconut source)
                    _coconut_match_check_8 = True  #684 (line in Coconut source)
            if _coconut_match_check_8:  #684 (line in Coconut source)
                key = _coconut_match_set_name_key  #684 (line in Coconut source)

                return _coconut_tail_call_of(Right)(key)  #684 (line in Coconut source)



        if _coconut_match_check_8 is False:  #661 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromJSONKey:', _coconut_match_args, _coconut_match_kwargs)  #661 (line in Coconut source)




_haskell_names = {int: "Int", float: "Double"}  #687 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #690 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #695 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #696 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(dict, _sequence(  #691 (line in Coconut source)
        (_at(_key_path(k), (_both)(fromJSONKey(_coconut_where_key_tp_0, k), _parse(_coconut_where_value_tp_0, item)))  #692 (line in Coconut source)
        for k, item in items.items())))  #693 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #690 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #699 (line in Coconut source)
    if (isinstance)(a, Left):  #700 (line in Coconut source)
        return a  #700 (line in Coconut source)
    if (isinstance)(b, Left):  #700 (line in Coconut source)
        return b  #700 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #699 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #703 (line in Coconut source)

@_coconut_tco  #703 (line in Coconut source)
def genericParseJSON(opts: Options, tp: TypeForm[_coconut_typevar_A_1], v: Value) -> Either[str, _coconut_typevar_A_1]:  #703 (line in Coconut source)
    """
    genericParseJSON :: (Generic a, GFromJSON (Rep a)) => Options -> Value -> Parser a
    -- parses a data type, or a union, as opts say
    """  #707 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_1 = type_parts(tp)  #713 (line in Coconut source)


    if (hasattr)(_coconut_where_origin_3, "_fields") and not opts.tagSingleConstructors:  #710 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(opts, _coconut_where_origin_3, _coconut_where_args_1, _coconut_where_origin_3, v)  #709 (line in Coconut source)
    return _coconut_tail_call_of(_parse_variant)(opts, _coconut_where_origin_3, _coconut_where_args_1, _cases(_coconut_where_origin_3) or (_coconut_where_origin_3,), v)  #711 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseJSON)  #703 (line in Coconut source)


@_coconut_tco  #716 (line in Coconut source)
def _parse_data(opts: Options, cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any, v: Value) -> Either:  #716 (line in Coconut source)
    """A data type (or a variant of the union owner) from an Object of its fields."""  #717 (line in Coconut source)
    types = field_types(cls, args, owner)  #718 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(types) == 1 and _variant_base(cls) is None:  #719 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, _parse(types[cls._fields[0]], v))  #720 (line in Coconut source)
    if not (isinstance)(v, Object):  #721 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #722 (line in Coconut source)
    unknown = v.items.keys() - {*map(opts.fieldLabelModifier, types), _tag_field(opts.sumEncoding)}  #723 (line in Coconut source)
    if opts.rejectUnknownFields and unknown:  #724 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"parsing {cls.__name__} failed, unknown fields: {sorted(unknown)!r}")  #725 (line in Coconut source)
    fields = (_parse_field(opts, cls, tp, v.items, name) for name, tp in types.items())  #726 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda values: cls(*values), _sequence(fields))  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #716 (line in Coconut source)


def _tag_field(encoding: SumEncoding) -> _coconut.typing.Optional[str]:  #730 (line in Coconut source)
    return encoding.tagFieldName if (isinstance)(encoding, TaggedObject) else None  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_field)  #730 (line in Coconut source)


@_coconut_tco  #733 (line in Coconut source)
def _parse_field(opts: Options, cls: T.Any, tp: T.Any, items: T.Mapping[str, Value], name: str) -> Either:  #733 (line in Coconut source)
    """The field called name (of type tp) of a cls, from the items of an Object."""  #734 (line in Coconut source)
    label = opts.fieldLabelModifier(name)  #735 (line in Coconut source)
    if label in items:  #736 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(label), _parse(tp, items[label]))  #737 (line in Coconut source)
    if name in cls._field_defaults:  #738 (line in Coconut source)
        return _coconut_tail_call_of(Right)(cls._field_defaults[name])  #739 (line in Coconut source)
    if opts.allowOmittedFields and _is_optional(tp):  #740 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(T.Any, omittedField(tp)).x)  #741 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'parsing {cls.__name__} failed, key "{label}" not found')  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #733 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #745 (line in Coconut source)

@_coconut_tco  #745 (line in Coconut source)
def omittedField(tp: TypeForm[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #745 (line in Coconut source)
    """
    omittedField :: FromJSON a => Maybe a
    -- what a missing field of type tp is, if it can be missing
    """  #749 (line in Coconut source)
    if not _is_optional(tp):  #750 (line in Coconut source)
        return nothing  #750 (line in Coconut source)
    return _coconut_tail_call_of(Just)(T.cast(T.Any, nothing if type_parts(tp)[0] in (Maybe, Just) else None))  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omittedField)  #745 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def _parse_variant(  #753 (line in Coconut source)
    opts: Options, base: T.Any, args: T.Tuple[T.Any, ...], classes: T.Tuple[T.Any, ...], v: Value  #754 (line in Coconut source)
    ) -> Either:  #755 (line in Coconut source)
    """A union, by the name of its variant, however opts say that's written."""  #756 (line in Coconut source)
    variants = {opts.constructorTagModifier(cls.__name__): cls for cls in classes}  #757 (line in Coconut source)
    if opts.allNullaryToStringTag and _all_nullary(base) and (isinstance)(v, String) and v.text in variants:  #758 (line in Coconut source)
        return _coconut_tail_call_of(Right)(variants[v.text]())  #759 (line in Coconut source)
    if (isinstance)(opts.sumEncoding, UntaggedValue):  #760 (line in Coconut source)
        return _coconut_tail_call_of(_parse_untagged)(opts, base, args, variants, v)  #761 (line in Coconut source)
    _coconut_case_match_to_4 = _untag(opts.sumEncoding, v)  #762 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #763 (line in Coconut source)
    if TYPE_CHECKING:  #763 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #763 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #763 (line in Coconut source)
        name = _coconut_sentinel  #763 (line in Coconut source)
        contents = _coconut_sentinel  #763 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #763 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_4[0]  #763 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_case_match_to_4[1]  #763 (line in Coconut source)
        _coconut_case_match_check_4 = True  #763 (line in Coconut source)
    if _coconut_case_match_check_4:  #763 (line in Coconut source)
        name = _coconut_match_set_name_name  #763 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #763 (line in Coconut source)
    if _coconut_case_match_check_4 and not (name in variants):  #763 (line in Coconut source)
        _coconut_case_match_check_4 = False  #763 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #763 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (name, contents) if name in variants:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #763 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #763 (line in Coconut source)
        if TYPE_CHECKING:  #763 (line in Coconut source)
            assert name in variants  #763 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(  #764 (line in Coconut source)
            opts, variants[name], args, base, contents if variants[name]._fields else emptyObject)  #765 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #767 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"parsing {base.__name__} failed, expected one of the tags {sorted(variants)!r}")  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #753 (line in Coconut source)


if TYPE_CHECKING:  #771 (line in Coconut source)
    def _untag(encoding: SumEncoding, v: Value) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]:  #771 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #771 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #771 (line in Coconut source)
else:  #771 (line in Coconut source)
    @_coconut_match_params('2 encoding, v', {"encoding": 'SumEncoding', "v": 'Value', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]'})  #771 (line in Coconut source)
    def _untag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #771 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #771 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #771 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #771 (line in Coconut source)

        if TYPE_CHECKING:  #771 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #771 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #771 (line in Coconut source)
        if not _coconut_match_check_9:  #774 (line in Coconut source)
            if TYPE_CHECKING:  #774 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_sentinel  #774 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #774 (line in Coconut source)
                tag = _coconut_sentinel  #774 (line in Coconut source)
                items = _coconut_sentinel  #774 (line in Coconut source)
            if _coconut_match_args_len == 2:  #774 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0]  #774 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1]  #774 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_129, TaggedObject)) and (_coconut.isinstance(_coconut_match_temp_130, Object)):  #774 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_temp_129 if _coconut_type(_coconut_match_temp_129) is TaggedObject and _coconut.len(_coconut_match_temp_129) == 2 else _coconut_match_data_fields(_coconut_match_temp_129, TaggedObject, 'TaggedObject', 2)  #774 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_temp_130 if _coconut_type(_coconut_match_temp_130) is Object and _coconut.len(_coconut_match_temp_130) == 1 else _coconut_match_data_fields(_coconut_match_temp_130, Object, 'Object', 1)  #774 (line in Coconut source)
                    if (_coconut_match_temp_131 is not None) and (_coconut_match_temp_132 is not None):  #774 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_131[0]  #774 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_132[0]  #774 (line in Coconut source)
                        if not _coconut_match_kwargs:  #774 (line in Coconut source)
                            _coconut_match_check_9 = True  #774 (line in Coconut source)
            if _coconut_match_check_9:  #774 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #774 (line in Coconut source)
                items = _coconut_match_set_name_items  #774 (line in Coconut source)
                if tag in items and (isinstance)(items[tag], String):  #774 (line in Coconut source)

                    return (items[tag].text, Object(items))  #775 (line in Coconut source)
                else:  #774 (line in Coconut source)
                    _coconut_match_check_9 = False  #774 (line in Coconut source)

        if not _coconut_match_check_9:  #776 (line in Coconut source)
            if TYPE_CHECKING:  #776 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #776 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #776 (line in Coconut source)
                items = _coconut_sentinel  #776 (line in Coconut source)
            if _coconut_match_args_len == 2:  #776 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[0]  #776 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[1]  #776 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_133, ObjectWithSingleField)) and (_coconut.isinstance(_coconut_match_temp_134, Object)):  #776 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_temp_133 if _coconut_type(_coconut_match_temp_133) is ObjectWithSingleField and _coconut.len(_coconut_match_temp_133) == 0 else _coconut_match_data_fields(_coconut_match_temp_133, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #776 (line in Coconut source)
                    _coconut_match_temp_136 = _coconut_match_temp_134 if _coconut_type(_coconut_match_temp_134) is Object and _coconut.len(_coconut_match_temp_134) == 1 else _coconut_match_data_fields(_coconut_match_temp_134, Object, 'Object', 1)  #776 (line in Coconut source)
                    if (_coconut_match_temp_135 is not None) and (_coconut_match_temp_136 is not None):  #776 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_136[0]  #776 (line in Coconut source)
                        if not _coconut_match_kwargs:  #776 (line in Coconut source)
                            _coconut_match_check_9 = True  #776 (line in Coconut source)
            if _coconut_match_check_9:  #776 (line in Coconut source)
                items = _coconut_match_set_name_items  #776 (line in Coconut source)
                if len(items) == 1:  #776 (line in Coconut source)

                    return tuple(items.items())[0]  #776 (line in Coconut source)
                else:  #776 (line in Coconut source)
                    _coconut_match_check_9 = False  #776 (line in Coconut source)

        if not _coconut_match_check_9:  #777 (line in Coconut source)
            if TYPE_CHECKING:  #777 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #777 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #777 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_sentinel  #777 (line in Coconut source)
                name = _coconut_sentinel  #777 (line in Coconut source)
                contents = _coconut_sentinel  #777 (line in Coconut source)
            if _coconut_match_args_len == 2:  #777 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[0]  #777 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[1]  #777 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_137, TwoElemArray)) and (_coconut.isinstance(_coconut_match_temp_138, Array)):  #777 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_temp_137 if _coconut_type(_coconut_match_temp_137) is TwoElemArray and _coconut.len(_coconut_match_temp_137) == 0 else _coconut_match_data_fields(_coconut_match_temp_137, TwoElemArray, 'TwoElemArray', 0)  #777 (line in Coconut source)
                    _coconut_match_temp_140 = _coconut_match_temp_138 if _coconut_type(_coconut_match_temp_138) is Array and _coconut.len(_coconut_match_temp_138) == 1 else _coconut_match_data_fields(_coconut_match_temp_138, Array, 'Array', 1)  #777 (line in Coconut source)
                    if (_coconut_match_temp_139 is not None) and (_coconut_match_temp_140 is not None):  #777 (line in Coconut source)
                        _coconut_match_temp_141 = _coconut_match_temp_140[0]  #777 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_141, _coconut.list) or _coconut.isinstance(_coconut_match_temp_141, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_141) == 2):  #777 (line in Coconut source)
                            _coconut_match_temp_142 = _coconut_match_temp_141[0]  #777 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_141[1]  #777 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_142, String):  #777 (line in Coconut source)
                                _coconut_match_temp_143 = _coconut_match_temp_142 if _coconut_type(_coconut_match_temp_142) is String and _coconut.len(_coconut_match_temp_142) == 1 else _coconut_match_data_fields(_coconut_match_temp_142, String, 'String', 1)  #777 (line in Coconut source)
                                if _coconut_match_temp_143 is not None:  #777 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_143[0]  #777 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #777 (line in Coconut source)
                                        _coconut_match_check_9 = True  #777 (line in Coconut source)
            if _coconut_match_check_9:  #777 (line in Coconut source)
                name = _coconut_match_set_name_name  #777 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #777 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_141, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_141, _coconut.str_like_types)):  #777 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _untag:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #777 (line in Coconut source)

                return (name, contents)  #777 (line in Coconut source)

        if not _coconut_match_check_9:  #778 (line in Coconut source)
            if TYPE_CHECKING:  #778 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #778 (line in Coconut source)
            if _coconut_match_args_len == 2:  #778 (line in Coconut source)
                if not _coconut_match_kwargs:  #778 (line in Coconut source)
                    _coconut_match_check_9 = True  #778 (line in Coconut source)
            if _coconut_match_check_9:  #778 (line in Coconut source)

                return None  #778 (line in Coconut source)



        if _coconut_match_check_9 is False:  #771 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _untag:', _coconut_match_args, _coconut_match_kwargs)  #771 (line in Coconut source)




@_coconut_tco  #781 (line in Coconut source)
def _parse_untagged(  #781 (line in Coconut source)
    opts: Options, base: T.Any, args: T.Tuple[T.Any, ...], variants: T.Mapping[str, T.Any], v: Value  #782 (line in Coconut source)
    ) -> Either:  #783 (line in Coconut source)
    """The first variant that v can be."""  #784 (line in Coconut source)
    _coconut_where_results_0 = (  #786 (line in Coconut source)
        _parse_data(opts, cls, args, base, v) if cls._fields  #787 (line in Coconut source)
        else Right(cls()) if v == String(name) else Left(name)  #788 (line in Coconut source)
        for name, cls in variants.items())  #789 (line in Coconut source)
    _coconut_where_successes_0 = (result for result in _coconut_where_results_0 if (isinstance)(result, Right))  #791 (line in Coconut source)


    if (__coconut_none_coalesce_3__ := next(_coconut_where_successes_0, None)) is None:  #785 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"parsing {base.__name__} failed, no variant matched {_value_type_name(v)}")  #785 (line in Coconut source)
    return __coconut_none_coalesce_3__  #785 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_untagged)  #781 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #797 (line in Coconut source)
class _Deriver(T.Protocol):  #794 (line in Coconut source)
    """A decorator that returns the type it's given."""  #795 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_3, /) -> _coconut_typevar_A_3:  #797 (line in Coconut source)
        ...  #797 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #797 (line in Coconut source)

def deriveJSON(opts: Options) -> _Deriver:  #800 (line in Coconut source)
    """
    deriveJSON :: Options -> Name -> Q [Dec]
    -- (from Data.Aeson.TH) a decorator for a data type, or a function to
    --  call on a union, that makes it convert to and from JSON as opts say:
    --      instance ToJSON a where toJSON = genericToJSON opts
    --      instance FromJSON a where parseJSON = genericParseJSON opts
    """  #807 (line in Coconut source)
    return _coconut_partial(_derive_json, opts)  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveJSON)  #800 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #811 (line in Coconut source)

def _derive_json(opts: Options, tp: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #811 (line in Coconut source)
    @instance(tp)  #812 (line in Coconut source)
    class _Derived():  #813 (line in Coconut source)
        @_coconut_tco  #814 (line in Coconut source)
        def __toJSON__(self) -> Value:  #814 (line in Coconut source)
            return _coconut_tail_call_of(genericToJSON)(opts, self)  #814 (line in Coconut source)


        @classmethod  #816 (line in Coconut source)
        @_coconut_tco  #817 (line in Coconut source)
        def __parseJSON__(cls, v: Value, *args: T.Any) -> Either:  #817 (line in Coconut source)
            return _coconut_tail_call_of(genericParseJSON)(opts, T.cast(T.Any, cls)[args] if args else cls, v)  #818 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Value": lambda: Value, "T": lambda: T, "Either": lambda: Either})  #818 (line in Coconut source)

    return tp  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_json)  #811 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #823 (line in Coconut source)

@_coconut_tco  #823 (line in Coconut source)
def fromJSON(tp: TypeForm[_coconut_typevar_A_5], v: Value) -> Result[_coconut_typevar_A_5]:  #823 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #826 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #823 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #830 (line in Coconut source)

@_coconut_tco  #830 (line in Coconut source)
def parseJSON(tp: TypeForm[_coconut_typevar_A_6], v: Value) -> Either[str, _coconut_typevar_A_6]:  #830 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #834 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #830 (line in Coconut source)


@_coconut_tco  #838 (line in Coconut source)
def _float_or_exact(s: str) -> _coconut.typing.Union[float, Scientific]:  #838 (line in Coconut source)
    """The number that s is, as a float if that has the same digits."""  #839 (line in Coconut source)
    near = float(s)  #840 (line in Coconut source)
# (every number of up to 15 digits does)
    if len(s) <= 16 and 1e-300 < abs(near) < 1e300:  #842 (line in Coconut source)
        return near  #843 (line in Coconut source)
    exact = T.cast(Just[Scientific], _from_text(s)).x  #844 (line in Coconut source)
    if near == 0 and not exact:  #845 (line in Coconut source)
        return near  #845 (line in Coconut source)
    return _coconut_tail_call_of(_simplest)(exact)  #845 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_or_exact)  #838 (line in Coconut source)


@_coconut_tco  #848 (line in Coconut source)
def _loads(s: _coconut.typing.Union[bytes, str]) -> Either[str, Value]:  #848 (line in Coconut source)
    """The Value for some JSON, or what's wrong with it."""  #849 (line in Coconut source)
    try:  #850 (line in Coconut source)
        plain = _json.loads(s, parse_constant=_no_constant, parse_float=_float_or_exact)  #851 (line in Coconut source)
    except ValueError as err:  #852 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #853 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_from_plain(plain))  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loads)  #848 (line in Coconut source)


def _no_constant(name: str) -> T.NoReturn:  #857 (line in Coconut source)
    raise ValueError(f"{name} isn't JSON")  #858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_constant)  #857 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #861 (line in Coconut source)

@_coconut_tco  #861 (line in Coconut source)
def eitherDecode(tp: TypeForm[_coconut_typevar_A_7], s: _coconut.typing.Union[bytes, str]) -> Either[str, _coconut_typevar_A_7]:  #861 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #864 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_loads(s).__bind__(_coconut_partial(_parse, tp)))  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #861 (line in Coconut source)


@_coconut_tco  #868 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #868 (line in Coconut source)
# aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #870 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #870 (line in Coconut source)
    return result  #870 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #868 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #873 (line in Coconut source)

@_coconut_tco  #873 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_8], s: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_A_8]:  #873 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #876 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #873 (line in Coconut source)


decodeStrict = decode  #880 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #881 (line in Coconut source)
decodeStrictText = decode  #882 (line in Coconut source)
eitherDecodeStrictText = eitherDecode  #883 (line in Coconut source)
# (the versions with a prime parse eagerly, as these always do)
decode_ = decode  #885 (line in Coconut source)
eitherDecode_ = eitherDecode  #886 (line in Coconut source)
decodeStrict_ = decode  #887 (line in Coconut source)
eitherDecodeStrict_ = eitherDecode  #888 (line in Coconut source)


class AesonException(Exception):  #891 (line in Coconut source)
    """
    newtype AesonException = AesonException String
    -- what throwDecode throws
    """  #895 (line in Coconut source)


@_coconut_tco  #898 (line in Coconut source)
def throwDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> T.Any:  #898 (line in Coconut source)
    """
    throwDecode :: (FromJSON a, MonadThrow m) => ByteString -> m a
    """  #901 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: pure(r.x) if (isinstance)(r, Right) else throwM(AesonException(r.x)))))(eitherDecode(tp, s))  #902 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwDecode)  #898 (line in Coconut source)


throwDecodeStrict = throwDecode  #905 (line in Coconut source)
throwDecodeStrictText = throwDecode  #906 (line in Coconut source)


@_coconut_tco  #909 (line in Coconut source)
def encodeFile(path: str, x: T.Any) -> IO[Unit]:  #909 (line in Coconut source)
    """
    encodeFile :: ToJSON a => FilePath -> a -> IO ()
    """  #912 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, encode(x)))  #913 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #909 (line in Coconut source)


def _write_file(path: str, contents: bytes) -> Unit:  #916 (line in Coconut source)
    with open(path, "wb") as handle:  #917 (line in Coconut source)
        handle.write(contents)  #918 (line in Coconut source)
    return ()  #919 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #916 (line in Coconut source)


def _read_file(path: str) -> bytes:  #922 (line in Coconut source)
    with open(path, "rb") as handle:  #923 (line in Coconut source)
        return handle.read()  #924 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #922 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #927 (line in Coconut source)

@_coconut_tco  #927 (line in Coconut source)
def decodeFileStrict(tp: TypeForm[_coconut_typevar_A_9], path: str) -> IO[Maybe[_coconut_typevar_A_9]]:  #927 (line in Coconut source)
    """
    decodeFileStrict :: FromJSON a => FilePath -> IO (Maybe a)
    """  #930 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: decode(tp, _read_file(path)))  #931 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileStrict)  #927 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #934 (line in Coconut source)

@_coconut_tco  #934 (line in Coconut source)
def eitherDecodeFileStrict(tp: TypeForm[_coconut_typevar_A_10], path: str) -> IO[Either[str, _coconut_typevar_A_10]]:  #934 (line in Coconut source)
    """
    eitherDecodeFileStrict :: FromJSON a => FilePath -> IO (Either String a)
    """  #937 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: eitherDecode(tp, _read_file(path)))  #938 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecodeFileStrict)  #934 (line in Coconut source)


decodeFileStrict_ = decodeFileStrict  #941 (line in Coconut source)
eitherDecodeFileStrict_ = eitherDecodeFileStrict  #942 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #948 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #948 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #951 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #952 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #948 (line in Coconut source)


@_coconut_tco  #955 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #955 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #958 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #959 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #955 (line in Coconut source)


@_coconut_tco  #962 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #962 (line in Coconut source)
    if (isinstance)(v, kind):  #963 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #963 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #963 (line in Coconut source)
        f"parsing {name} failed, expected {kind.__name__}, but encountered {_value_type_name(v)}")  #964 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #962 (line in Coconut source)


@_coconut_tco  #968 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #968 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #971 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #972 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #968 (line in Coconut source)


@_coconut_tco  #975 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #975 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #978 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #979 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #975 (line in Coconut source)


@_coconut_tco  #982 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #982 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #985 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #986 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #982 (line in Coconut source)


@_coconut_tco  #989 (line in Coconut source)
def withScientific(name: str, func: _coconut.typing.Callable[[_coconut.typing.Union[int, float, Scientific]], Either], v: Value) -> Either:  #989 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #992 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #993 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #989 (line in Coconut source)


@_coconut_tco  #996 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #996 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #999 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #1000 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #996 (line in Coconut source)


@_coconut_tco  #1003 (line in Coconut source)
def withEmbeddedJSON(name: str, func: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1003 (line in Coconut source)
    """
    withEmbeddedJSON :: String -> (Value -> Parser a) -> Value -> Parser a
    -- for a String that itself holds JSON
    """  #1007 (line in Coconut source)
    return _coconut_tail_call_of(withText)(name, lambda s: _loads(s).__bind__(func), v)  #1008 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEmbeddedJSON)  #1003 (line in Coconut source)


@_coconut_tco  #1011 (line in Coconut source)
def typeMismatch(expected: str, v: Value) -> Either:  #1011 (line in Coconut source)
    """
    typeMismatch :: String -> Value -> Parser a
    -- fails, saying what kind of JSON value was expected instead of v
    """  #1015 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"expected {expected}, but encountered {_value_type_name(v)}")  #1016 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeMismatch)  #1011 (line in Coconut source)


@_coconut_tco  #1019 (line in Coconut source)
def unexpected(v: Value) -> Either:  #1019 (line in Coconut source)
    """
    unexpected :: Value -> Parser a
    """  #1022 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"unexpected {_value_type_name(v)}")  #1023 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #1019 (line in Coconut source)


@_coconut_tco  #1026 (line in Coconut source)
def parseFail(msg: str) -> Either:  #1026 (line in Coconut source)
    """
    parseFail :: String -> Parser a
    """  #1029 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #1030 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFail)  #1026 (line in Coconut source)


@_coconut_tco  #1033 (line in Coconut source)
def modifyFailure(func: _coconut.typing.Callable[[str], str], parser: Either) -> Either:  #1033 (line in Coconut source)
    """
    modifyFailure :: (String -> String) -> Parser a -> Parser a
    -- changes the message of a failure (but not where it happened)
    """  #1037 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_msg_0 = _split_path(parser.x) if (isinstance)(parser, Left) else ("", "")  #1039 (line in Coconut source)


    if (isinstance)(parser, Left):  #1038 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_path_0 + (": " if _coconut_where_path_0 else "") + func(_coconut_where_msg_0))  #1038 (line in Coconut source)
    return parser  #1038 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyFailure)  #1033 (line in Coconut source)


def _split_path(msg: str) -> (_coconut.typing.Tuple[str, str]):  #1042 (line in Coconut source)
    """Where a failure happened, and its message."""  #1043 (line in Coconut source)
    _coconut_where_found_0 = _re.match(r"((?:\.\w+|\[\d+\]|\['.*?'\])+): (.*)", msg, _re.DOTALL)  #1045 (line in Coconut source)


    return (_coconut_where_found_0.group(1), _coconut_where_found_0.group(2)) if _coconut_where_found_0 else ("", msg)  #1044 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path)  #1042 (line in Coconut source)


@_coconut_tco  #1048 (line in Coconut source)
def prependFailure(prefix: str, parser: Either) -> Either:  #1048 (line in Coconut source)
    """
    prependFailure :: String -> Parser a -> Parser a
    """  #1051 (line in Coconut source)
    return _coconut_tail_call_of(modifyFailure)((_coconut_left_section(_coconut.operator.add, prefix)), parser)  #1052 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependFailure)  #1048 (line in Coconut source)


@_coconut_tco  #1055 (line in Coconut source)
def withPath(parser: Either, elem: JSONPathElement) -> Either:  #1055 (line in Coconut source)
    """
    (<?>) :: Parser a -> JSONPathElement -> Parser a
    -- adds where in a value parser was parsing to its error message
    """  #1059 (line in Coconut source)
    return _coconut_tail_call_of(_at)(_element_path(elem), parser)  #1060 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPath)  #1055 (line in Coconut source)


_coconut_op_U3c_U3f_U3e = withPath  #1064 (line in Coconut source)


@_coconut_tco  #1067 (line in Coconut source)
def explicitParseField(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1067 (line in Coconut source)
    """
    explicitParseField :: (Value -> Parser a) -> Object -> Key -> Parser a
    -- the key's value, parsed with parser
    """  #1071 (line in Coconut source)
    if key in obj:  #1072 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(key), parser(obj[key]))  #1072 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'key "{key}" not found')  #1072 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseField)  #1067 (line in Coconut source)


@_coconut_tco  #1075 (line in Coconut source)
def explicitParseFieldMaybe(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1075 (line in Coconut source)
    """
    explicitParseFieldMaybe :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1079 (line in Coconut source)
    if (isinstance)(obj.get(key), Null):  #1080 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #1080 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(parser, obj, key)  #1080 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe)  #1075 (line in Coconut source)


@_coconut_tco  #1083 (line in Coconut source)
def explicitParseFieldMaybe_(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1083 (line in Coconut source)
    """
    explicitParseFieldMaybe' :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing
    """  #1087 (line in Coconut source)
    if key in obj:  #1088 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Just, explicitParseField(parser, obj, key))  #1088 (line in Coconut source)
    return _coconut_tail_call_of(Right)(nothing)  #1088 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe_)  #1083 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #1091 (line in Coconut source)

@_coconut_tco  #1091 (line in Coconut source)
def field(obj: T.Mapping[str, Value], key: str, tp: TypeForm[_coconut_typevar_A_11]=T.Any) -> Either[str, _coconut_typevar_A_11]:  #1091 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #1095 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseField)(_coconut_partial(_parse, tp), obj, key)  #1096 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #1091 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #1099 (line in Coconut source)

@_coconut_tco  #1099 (line in Coconut source)
def fieldMaybe(obj: T.Mapping[str, Value], key: str, tp: TypeForm[_coconut_typevar_A_12]=T.Any) -> Either[str, Maybe[_coconut_typevar_A_12]]:  #1099 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1103 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe)(_coconut_partial(_parse, tp), obj, key)  #1104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #1099 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1107 (line in Coconut source)

@_coconut_tco  #1107 (line in Coconut source)
def fieldMaybe_(obj: T.Mapping[str, Value], key: str, tp: TypeForm[_coconut_typevar_A_13]=T.Any) -> Either[str, Maybe[_coconut_typevar_A_13]]:  #1107 (line in Coconut source)
    """
    (.:!) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing (a null has to parse as a tp)
    """  #1111 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(_coconut_partial(_parse, tp), obj, key)  #1112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe_)  #1107 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1115 (line in Coconut source)

@_coconut_tco  #1115 (line in Coconut source)
def fieldOmit(obj: T.Mapping[str, Value], key: str, tp: TypeForm[_coconut_typevar_A_14]) -> Either[str, _coconut_typevar_A_14]:  #1115 (line in Coconut source)
    """
    (.:?=) :: FromJSON a => Object -> Key -> Parser a
    -- the omittedField of tp if the key is missing or null
    """  #1119 (line in Coconut source)
    _coconut_case_match_to_5 = omittedField(tp)  #1120 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1121 (line in Coconut source)
    if TYPE_CHECKING:  #1121 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1121 (line in Coconut source)
        _coconut_match_set_name_default = _coconut_sentinel  #1121 (line in Coconut source)
        default = _coconut_sentinel  #1121 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #1121 (line in Coconut source)
        _coconut_match_temp_144 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #1121 (line in Coconut source)
        if _coconut_match_temp_144 is not None:  #1121 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_144[0]  #1121 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1121 (line in Coconut source)
    if _coconut_case_match_check_5:  #1121 (line in Coconut source)
        default = _coconut_match_set_name_default  #1121 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1121 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, fieldMaybe(obj, key, tp))  #1121 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1122 (line in Coconut source)
        if TYPE_CHECKING:  #1122 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1122 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1122 (line in Coconut source)
            _coconut_match_temp_145 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1122 (line in Coconut source)
            if _coconut_match_temp_145 is not None:  #1122 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1122 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1122 (line in Coconut source)
            return _coconut_tail_call_of(field)(obj, key, tp)  #1122 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1120 (line in Coconut source)
        if TYPE_CHECKING:  #1120 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1120 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1120 (line in Coconut source)
                _coconut.match_already_handled()  #1120 (line in Coconut source)
            else:  #1120 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1120 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1120 (line in Coconut source)

    raise _coconut_MatchError('match omittedField(tp):', _coconut_case_match_to_5)  #1120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldOmit)  #1115 (line in Coconut source)


parseField = field  #1125 (line in Coconut source)
parseFieldMaybe = fieldMaybe  #1126 (line in Coconut source)
parseFieldMaybe_ = fieldMaybe_  #1127 (line in Coconut source)
parseFieldOmit = fieldOmit  #1128 (line in Coconut source)


@_coconut_tco  #1131 (line in Coconut source)
def parseIndexedJSON(parser: _coconut.typing.Callable[[Value], Either], i: int, v: Value) -> Either:  #1131 (line in Coconut source)
    """
    parseIndexedJSON :: (Value -> Parser a) -> Int -> Value -> Parser a
    -- parses an element of an Array, adding its index to an error
    """  #1135 (line in Coconut source)
    return _coconut_tail_call_of(_at)(f"[{i}]", parser(v))  #1136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIndexedJSON)  #1131 (line in Coconut source)


@_coconut_tco  #1139 (line in Coconut source)
def listParser(parser: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1139 (line in Coconut source)
    """
    listParser :: (Value -> Parser a) -> Value -> Parser [a]
    """  #1142 (line in Coconut source)
    return _coconut_tail_call_of(withArray)("[]", lambda xs: _sequence((parseIndexedJSON(parser, i, x) for i, x in enumerate(xs))), v)  #1143 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(listParser)  #1139 (line in Coconut source)


@_coconut_tco  #1149 (line in Coconut source)
def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #1149 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #1153 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #1154 (line in Coconut source)


# Instances for the prelude's own types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #1149 (line in Coconut source)


@_coconut_tco  #1160 (line in Coconut source)
def _parse_text(name: str, parser: _coconut.typing.Callable[[str], Maybe[T.Any]], text: str) -> Either:  #1160 (line in Coconut source)
    _coconut_case_match_to_6 = parser(text)  #1161 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1162 (line in Coconut source)
    if TYPE_CHECKING:  #1162 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1162 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1162 (line in Coconut source)
        x = _coconut_sentinel  #1162 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Just):  #1162 (line in Coconut source)
        _coconut_match_temp_146 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #1162 (line in Coconut source)
        if _coconut_match_temp_146 is not None:  #1162 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_146[0]  #1162 (line in Coconut source)
            _coconut_case_match_check_6 = True  #1162 (line in Coconut source)
    if _coconut_case_match_check_6:  #1162 (line in Coconut source)
        x = _coconut_match_set_name_x  #1162 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1162 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #1162 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1163 (line in Coconut source)
        if TYPE_CHECKING:  #1163 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1163 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Nothing):  #1163 (line in Coconut source)
            _coconut_match_temp_147 = _coconut_match_fields(_coconut_case_match_to_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1163 (line in Coconut source)
            if _coconut_match_temp_147 is not None:  #1163 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1163 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1163 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"could not parse {name}: {text!r}")  #1163 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #1161 (line in Coconut source)
        if TYPE_CHECKING:  #1161 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1161 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1161 (line in Coconut source)
                _coconut.match_already_handled()  #1161 (line in Coconut source)
            else:  #1161 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #1161 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1161 (line in Coconut source)

    raise _coconut_MatchError('match parser(text):', _coconut_case_match_to_6)  #1161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_text)  #1160 (line in Coconut source)


@_coconut_tco  #1166 (line in Coconut source)
def _parse_iso(tp: T.Any, text: str) -> Maybe[T.Any]:  #1166 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(iso8601ParseM(tp, text), nothing)  #1166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_iso)  #1166 (line in Coconut source)


@instance(Day, TimeOfDay, LocalTime, Month, CalendarDiffDays, CalendarDiffTime)  #1169 (line in Coconut source)
class _ISO8601JSON():  #1170 (line in Coconut source)
    """The types that are written in their ISO 8601 formats."""  #1171 (line in Coconut source)

    @_coconut_tco  #1173 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1173 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1173 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1175 (line in Coconut source)
        return String(iso8601Show(self))  #1175 (line in Coconut source)


    @classmethod  #1177 (line in Coconut source)
    @_coconut_tco  #1178 (line in Coconut source)
    def __parseJSONKey__(cls, text: str) -> Either:  #1178 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(cls.__name__, _coconut_partial(_parse_iso, cls), text)  #1178 (line in Coconut source)


    @classmethod  #1180 (line in Coconut source)
    @_coconut_tco  #1181 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1181 (line in Coconut source)
        return _coconut_tail_call_of(withText)(cls.__name__, _coconut_partial(fromJSONKey, cls), v)  #1181 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1181 (line in Coconut source)

@_coconut_tco  #1184 (line in Coconut source)
def _parse_zoned(text: str) -> Maybe[ZonedTime]:  #1184 (line in Coconut source)
    """A time with an offset, which can be Z, and with a space for the T."""  #1185 (line in Coconut source)
    return _coconut_tail_call_of(_parse_iso)(ZonedTime, _re.sub("Z$", "+00:00", text.replace(" ", "T", 1)))  #1186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_zoned)  #1184 (line in Coconut source)


@instance(ZonedTime)  #1189 (line in Coconut source)
class _ZonedTimeJSON():  #1190 (line in Coconut source)
    @_coconut_tco  #1191 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1191 (line in Coconut source)
        return _coconut_tail_call_of((_re.sub))(r"\+00:00$", "Z", iso8601Show(self))  #1191 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1193 (line in Coconut source)
        return String(_ZonedTimeJSON.__toJSONKey__(self))  #1193 (line in Coconut source)


    @staticmethod  #1195 (line in Coconut source)
    @_coconut_tco  #1196 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1196 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("ZonedTime", _parse_zoned, text)  #1196 (line in Coconut source)


    @staticmethod  #1198 (line in Coconut source)
    @_coconut_tco  #1199 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1199 (line in Coconut source)
        return _coconut_tail_call_of(withText)("ZonedTime", _coconut_partial(fromJSONKey, ZonedTime), v)  #1199 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1199 (line in Coconut source)

@instance(UTCTime)  #1202 (line in Coconut source)
class _UTCTimeJSON():  #1203 (line in Coconut source)
    @_coconut_tco  #1204 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1204 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1204 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1206 (line in Coconut source)
        return String(iso8601Show(self))  #1206 (line in Coconut source)


    @staticmethod  #1208 (line in Coconut source)
    @_coconut_tco  #1209 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1209 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("UTCTime", lambda s: (fmap)(zonedTimeToUTC, _parse_zoned(s)), text)  #1210 (line in Coconut source)


    @staticmethod  #1212 (line in Coconut source)
    @_coconut_tco  #1213 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1213 (line in Coconut source)
        return _coconut_tail_call_of(withText)("UTCTime", _coconut_partial(fromJSONKey, UTCTime), v)  #1213 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1213 (line in Coconut source)

def _number(x: _Fraction) -> Value:  #1216 (line in Coconut source)
    """The Number for x, or the nearest one to it if its digits never end."""  #1217 (line in Coconut source)
    return Number(x.numerator if x.denominator == 1 else maybe(float(x), _simplest, _terminating(x)))  #1218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #1216 (line in Coconut source)


@instance(Scientific)  #1221 (line in Coconut source)
class _ScientificJSON():  #1222 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1223 (line in Coconut source)
        return str(self)  #1223 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1225 (line in Coconut source)
        return Number(_plainest(T.cast(Scientific, self)))  #1225 (line in Coconut source)


    @staticmethod  #1227 (line in Coconut source)
    @_coconut_tco  #1228 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1228 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("Scientific", _from_text, text)  #1228 (line in Coconut source)


    @staticmethod  #1230 (line in Coconut source)
    @_coconut_tco  #1231 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1231 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)("Scientific", _coconut_base_compose(_as_scientific, (Right, 0, False)), v)  #1231 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1231 (line in Coconut source)

@instance(DiffTime, NominalDiffTime)  #1234 (line in Coconut source)
class _DiffTimeJSON():  #1235 (line in Coconut source)
    """Lengths of time, as numbers of seconds."""  #1236 (line in Coconut source)

    @_coconut_tco  #1238 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1238 (line in Coconut source)
        return _coconut_tail_call_of(_number)(T.cast(DiffTime, self).seconds())  #1238 (line in Coconut source)


    @classmethod  #1240 (line in Coconut source)
    @_coconut_tco  #1241 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1241 (line in Coconut source)
        _coconut_where_to_diff_time_0: T.Any = secondsToDiffTime if (issubclass)(cls, DiffTime) else secondsToNominalDiffTime  #1243 (line in Coconut source)


        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, _coconut_where_to_diff_time_0), 0, False)), v)  #1242 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1241 (line in Coconut source)

deriveJSON(defaultOptions._replace(constructorTagModifier=((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))))(DayOfWeek)  #1246 (line in Coconut source)


@instance(Fixed)  #1249 (line in Coconut source)
class _FixedJSON():  #1250 (line in Coconut source)
    @_coconut_tco  #1251 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1251 (line in Coconut source)
        return _coconut_tail_call_of(_number)(_Fraction(T.cast(Fixed, self)))  #1251 (line in Coconut source)


    @classmethod  #1253 (line in Coconut source)
    @_coconut_tco  #1254 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1254 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, cls), 0, False)), v)  #1254 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1254 (line in Coconut source)

@instance(_Fraction)  #1257 (line in Coconut source)
class _RatioJSON():  #1258 (line in Coconut source)
    @_coconut_tco  #1259 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1259 (line in Coconut source)
        return _coconut_tail_call_of(object)(numerator=T.cast(_Fraction, self).numerator, denominator=T.cast(_Fraction, self).denominator)  #1260 (line in Coconut source)


    @staticmethod  #1262 (line in Coconut source)
    @_coconut_tco  #1263 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1263 (line in Coconut source)
        return _coconut_tail_call_of(withObject("Rational", lambda o: (_both)(field(o, "numerator", int), field(o, "denominator", int)), v).__bind__)(  #1264 (line in Coconut source)
            _ratio)  #1265 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1264 (line in Coconut source)

if TYPE_CHECKING:  #1269 (line in Coconut source)
    @_coconut_tco  #1269 (line in Coconut source)
    def _ratio(parts: (_coconut.typing.Tuple[int, int])) -> Either:  #1269 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1269 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(parts: (_coconut.typing.Tuple[int, int])) -> None:  #1269 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #1269 (line in Coconut source)
            pass  #1269 (line in Coconut source)
        else:  #1269 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1269 (line in Coconut source)

else:  #1269 (line in Coconut source)
    @_coconut_tco  #1269 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[int, int])', "return": 'Either'})  #1270 (line in Coconut source)
    def _ratio(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1269 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #1269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1269 (line in Coconut source)

        if TYPE_CHECKING:  #1269 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1269 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1269 (line in Coconut source)
        if not _coconut_match_check_10:  #1271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1271 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[0]  #1271 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list) or _coconut.isinstance(_coconut_match_temp_148, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_148) == 2) and (_coconut_match_temp_148[1] == 0):  #1271 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1271 (line in Coconut source)
                        _coconut_match_check_10 = True  #1271 (line in Coconut source)
            if _coconut_match_check_10:  #1271 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_148, _coconut.str_like_types)):  #1271 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1271 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Ratio has zero denominator")  #1271 (line in Coconut source)

        if not _coconut_match_check_10:  #1272 (line in Coconut source)
            if TYPE_CHECKING:  #1272 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1272 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #1272 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #1272 (line in Coconut source)
                n = _coconut_sentinel  #1272 (line in Coconut source)
                d = _coconut_sentinel  #1272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1272 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0]  #1272 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list) or _coconut.isinstance(_coconut_match_temp_149, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_149) == 2):  #1272 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_149[0]  #1272 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_149[1]  #1272 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1272 (line in Coconut source)
                        _coconut_match_check_10 = True  #1272 (line in Coconut source)
            if _coconut_match_check_10:  #1272 (line in Coconut source)
                n = _coconut_match_set_name_n  #1272 (line in Coconut source)
                d = _coconut_match_set_name_d  #1272 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_149, _coconut.str_like_types)):  #1272 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1272 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(n, d))  #1272 (line in Coconut source)



        if _coconut_match_check_10 is False:  #1269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ratio:', _coconut_match_args, _coconut_match_kwargs)  #1269 (line in Coconut source)




@instance(NonEmpty)  #1275 (line in Coconut source)
class _NonEmptyJSON():  #1276 (line in Coconut source)
    @_coconut_tco  # type: ignore  #1277 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1277 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)([self.head, *self.tail])  # type: ignore  #1277 (line in Coconut source)


    @staticmethod  #1279 (line in Coconut source)
    @_coconut_tco  #1280 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1280 (line in Coconut source)
        return _coconut_tail_call_of(_parse(T.List[tp], v).__bind__)(_nonempty)  #1280 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1280 (line in Coconut source)

if TYPE_CHECKING:  #1283 (line in Coconut source)
    @_coconut_tco  #1283 (line in Coconut source)
    def _nonempty(xs: T.List[T.Any]) -> Either:  #1283 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1283 (line in Coconut source)
else:  #1283 (line in Coconut source)
    @_coconut_tco  #1283 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Either'})  #1284 (line in Coconut source)
    def _nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1283 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #1283 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1283 (line in Coconut source)

        if TYPE_CHECKING:  #1283 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1283 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1283 (line in Coconut source)
        if not _coconut_match_check_11:  #1285 (line in Coconut source)
            if TYPE_CHECKING:  #1285 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1285 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #1285 (line in Coconut source)
                x = _coconut_sentinel  #1285 (line in Coconut source)
                xs = _coconut_sentinel  #1285 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1285 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[0]  #1285 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_150, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_150, _coconut.list) or _coconut.isinstance(_coconut_match_temp_150, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_150) >= 1):  #1285 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_150[0]  #1285 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut.list(_coconut_match_temp_150)[1:]  #1285 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_151  #1285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1285 (line in Coconut source)
                        _coconut_match_check_11 = True  #1285 (line in Coconut source)
            if _coconut_match_check_11:  #1285 (line in Coconut source)
                x = _coconut_match_set_name_x  #1285 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1285 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_150, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_150, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_150, _coconut.str_like_types)):  #1285 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _nonempty:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1285 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NonEmpty(x, xs))  #1285 (line in Coconut source)

        if not _coconut_match_check_11:  #1286 (line in Coconut source)
            if TYPE_CHECKING:  #1286 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1286 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1286 (line in Coconut source)
                if not _coconut_match_kwargs:  #1286 (line in Coconut source)
                    _coconut_match_check_11 = True  #1286 (line in Coconut source)
            if _coconut_match_check_11:  #1286 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing NonEmpty failed, unexpected empty list")  #1286 (line in Coconut source)



        if _coconut_match_check_11 is False:  #1283 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonempty:', _coconut_match_args, _coconut_match_kwargs)  #1283 (line in Coconut source)




@instance(Seq)  #1289 (line in Coconut source)
class _SeqJSON():  #1290 (line in Coconut source)
    @_coconut_tco  #1291 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1291 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(T.cast(T.Any, self)))  #1291 (line in Coconut source)


    @staticmethod  #1293 (line in Coconut source)
    @_coconut_tco  #1294 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1294 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: Seq(*xs), _parse(T.List[tp], v))  #1294 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1294 (line in Coconut source)

@instance(Node)  #1297 (line in Coconut source)
class _TreeJSON():  #1298 (line in Coconut source)
    """A Tree, as [its label, [its subtrees]]."""  #1299 (line in Coconut source)

    @_coconut_tco  # type: ignore  #1301 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1301 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)((self.rootLabel, self.subForest))  # type: ignore  #1301 (line in Coconut source)


    @staticmethod  #1303 (line in Coconut source)
    @_coconut_tco  #1304 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1304 (line in Coconut source)
        if TYPE_CHECKING:  #1305 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1305 (line in Coconut source)
        else:  #1305 (line in Coconut source)
            @_coconut_tco  #1305 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1305 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1305 (line in Coconut source)
                _coconut_match_check_12 = False  #1305 (line in Coconut source)
                if TYPE_CHECKING:  #1305 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_sentinel  #1305 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_sentinel  #1305 (line in Coconut source)
                    label = _coconut_sentinel  #1305 (line in Coconut source)
                    forest = _coconut_sentinel  #1305 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1305 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #1305 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1305 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1305 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1305 (line in Coconut source)
                    _coconut_match_temp_152 = _coconut_match_args[0]  #1305 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list) or _coconut.isinstance(_coconut_match_temp_152, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_152) == 2):  #1305 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_152[0]  #1305 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_152[1]  #1305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1305 (line in Coconut source)
                            _coconut_match_check_12 = True  #1305 (line in Coconut source)
                if _coconut_match_check_12:  #1305 (line in Coconut source)
                    label = _coconut_match_set_name_label  #1305 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #1305 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_152, _coconut.str_like_types)):  #1305 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_parse(T.Tuple[tp, T.List[Node[tp]]], v) |> fmap$(def ((label, forest)) => Node(label, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1305 (line in Coconut source)
                if _coconut_match_check_12 is False:  #1305 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_parse(T.Tuple[tp, T.List[Node[tp]]], v) |> fmap$(def ((label, forest)) => Node(label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1305 (line in Coconut source)
                return _coconut_tail_call_of(Node)(label, forest)  #1305 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), _parse(T.Tuple[tp, T.List[Node[tp]]], v))  #1305 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1305 (line in Coconut source)

@instance(These_)  #1308 (line in Coconut source)
class _TheseJSON():  #1309 (line in Coconut source)
    """{"This": x}, {"That": y}, or both."""  #1310 (line in Coconut source)

    @_coconut_tco  #1312 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1312 (line in Coconut source)
        _coconut_case_match_to_7 = T.cast(These_[T.Any, T.Any], self)  #1313 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #1314 (line in Coconut source)
        if TYPE_CHECKING:  #1314 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1314 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1314 (line in Coconut source)
            x = _coconut_sentinel  #1314 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, This):  #1314 (line in Coconut source)
            _coconut_match_temp_153 = _coconut_match_fields(_coconut_case_match_to_7, This, 'This', 1)  # type: _coconut_matched_fields  #1314 (line in Coconut source)
            if _coconut_match_temp_153 is not None:  #1314 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_153[0]  #1314 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1314 (line in Coconut source)
        if _coconut_case_match_check_7:  #1314 (line in Coconut source)
            x = _coconut_match_set_name_x  #1314 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1314 (line in Coconut source)
            return _coconut_tail_call_of(object)(This=x)  #1314 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1315 (line in Coconut source)
            if TYPE_CHECKING:  #1315 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1315 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1315 (line in Coconut source)
                y = _coconut_sentinel  #1315 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, That):  #1315 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_fields(_coconut_case_match_to_7, That, 'That', 1)  # type: _coconut_matched_fields  #1315 (line in Coconut source)
                if _coconut_match_temp_154 is not None:  #1315 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_154[0]  #1315 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1315 (line in Coconut source)
            if _coconut_case_match_check_7:  #1315 (line in Coconut source)
                y = _coconut_match_set_name_y  #1315 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1315 (line in Coconut source)
                return _coconut_tail_call_of(object)(That=y)  #1315 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1316 (line in Coconut source)
            if TYPE_CHECKING:  #1316 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1316 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1316 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1316 (line in Coconut source)
                x = _coconut_sentinel  #1316 (line in Coconut source)
                y = _coconut_sentinel  #1316 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, These):  #1316 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_fields(_coconut_case_match_to_7, These, 'These', 2)  # type: _coconut_matched_fields  #1316 (line in Coconut source)
                if _coconut_match_temp_155 is not None:  #1316 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_155[0]  #1316 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_155[1]  #1316 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1316 (line in Coconut source)
            if _coconut_case_match_check_7:  #1316 (line in Coconut source)
                x = _coconut_match_set_name_x  #1316 (line in Coconut source)
                y = _coconut_match_set_name_y  #1316 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1316 (line in Coconut source)
                return _coconut_tail_call_of(object)(This=x, That=y)  #1316 (line in Coconut source)

        if _coconut_case_match_check_7 is False:  #1313 (line in Coconut source)
            if TYPE_CHECKING:  #1313 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1313 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(These, 2)[0] or These):  #1313 (line in Coconut source)
                    _coconut.match_already_handled()  #1313 (line in Coconut source)
                else:  #1313 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_7)  #1313 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_7)  #1313 (line in Coconut source)

        raise _coconut_MatchError('match T.cast(These_[T.Any, T.Any], self):', _coconut_case_match_to_7)  #1313 (line in Coconut source)


    @staticmethod  #1318 (line in Coconut source)
    @_coconut_tco  #1319 (line in Coconut source)
    def __parseJSON__(v: Value, a: T.Any=T.Any, b: T.Any=T.Any) -> Either:  #1319 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("These", _coconut_partial(_parse_these, a, b), v)  #1320 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1320 (line in Coconut source)

@_coconut_tco  #1323 (line in Coconut source)
def _parse_these(a: T.Any, b: T.Any, obj: T.Mapping[str, Value]) -> Either:  #1323 (line in Coconut source)
    _coconut_case_match_to_8 = (set(obj), field(obj, "This", a), field(obj, "That", b))  #1324 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #1325 (line in Coconut source)
    if TYPE_CHECKING:  #1325 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1325 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1325 (line in Coconut source)
        x = _coconut_sentinel  #1325 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("This" in _coconut_case_match_to_8[0]):  #1325 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1325 (line in Coconut source)
        _coconut_case_match_check_8 = True  #1325 (line in Coconut source)
    if _coconut_case_match_check_8:  #1325 (line in Coconut source)
        x = _coconut_match_set_name_x  #1325 (line in Coconut source)
    if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1325 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", *()}, x, _) = x |> fmap$(This)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1325 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #1325 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(This, x)  #1325 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1326 (line in Coconut source)
        if not TYPE_CHECKING:  #1326 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_8) if (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence)) else -1  #1326 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1326 (line in Coconut source)
            if TYPE_CHECKING:  #1326 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1326 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1326 (line in Coconut source)
                y = _coconut_sentinel  #1326 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("That" in _coconut_case_match_to_8[0]):  #1326 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1326 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1326 (line in Coconut source)
            if _coconut_case_match_check_8:  #1326 (line in Coconut source)
                y = _coconut_match_set_name_y  #1326 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1326 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"That", *()}, _, y) = y |> fmap$(That)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1326 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1326 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(That, y)  #1326 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1327 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1327 (line in Coconut source)
            if TYPE_CHECKING:  #1327 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1327 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1327 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1327 (line in Coconut source)
                x = _coconut_sentinel  #1327 (line in Coconut source)
                y = _coconut_sentinel  #1327 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 2) and ("This" in _coconut_case_match_to_8[0]) and ("That" in _coconut_case_match_to_8[0]):  #1327 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1327 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1327 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1327 (line in Coconut source)
            if _coconut_case_match_check_8:  #1327 (line in Coconut source)
                x = _coconut_match_set_name_x  #1327 (line in Coconut source)
                y = _coconut_match_set_name_y  #1327 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1327 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1327 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1327 (line in Coconut source)
            if TYPE_CHECKING:  #1328 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1328 (line in Coconut source)
            else:  #1328 (line in Coconut source)
                @_coconut_tco  #1328 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1328 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1328 (line in Coconut source)
                    _coconut_match_check_13 = False  #1328 (line in Coconut source)
                    if TYPE_CHECKING:  #1328 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #1328 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #1328 (line in Coconut source)
                        x = _coconut_sentinel  #1328 (line in Coconut source)
                        y = _coconut_sentinel  #1328 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1328 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1328 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #1328 (line in Coconut source)
                        _coconut_match_temp_156 = _coconut_match_args[0]  #1328 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_156, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_156, _coconut.list) or _coconut.isinstance(_coconut_match_temp_156, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_156) == 2):  #1328 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_156[0]  #1328 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_156[1]  #1328 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1328 (line in Coconut source)
                                _coconut_match_check_13 = True  #1328 (line in Coconut source)
                    if _coconut_match_check_13:  #1328 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1328 (line in Coconut source)
                        y = _coconut_match_set_name_y  #1328 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_156, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_156, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_156, _coconut.str_like_types)):  #1328 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1328 (line in Coconut source)
                    if _coconut_match_check_13 is False:  #1328 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))', _coconut_match_args, _coconut_match_kwargs)  #1328 (line in Coconut source)
                    return _coconut_tail_call_of(These)(x, y)  #1328 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (_both)(x, y))  #1327 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing These failed, expected 'This' or 'That' or both")  #1328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_these)  #1323 (line in Coconut source)


def _parse_version(text: str) -> Maybe[Version]:  #1331 (line in Coconut source)
    return (nothing if (__coconut_none_coalesce_4__ := next((Just(version) for version, rest in readP_to_S(parseVersion, text) if not rest), None)) is None else __coconut_none_coalesce_4__)  #1332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_version)  #1331 (line in Coconut source)


@instance(Version)  #1335 (line in Coconut source)
class _VersionJSON():  #1336 (line in Coconut source)
    @_coconut_tco  #1337 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1337 (line in Coconut source)
        return _coconut_tail_call_of(showVersion)(T.cast(Version, self))  #1337 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1339 (line in Coconut source)
        return String(showVersion(T.cast(Version, self)))  #1339 (line in Coconut source)


    @staticmethod  #1341 (line in Coconut source)
    @_coconut_tco  #1342 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1342 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("Version", _parse_version, text)  #1342 (line in Coconut source)


    @staticmethod  #1344 (line in Coconut source)
    @_coconut_tco  #1345 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1345 (line in Coconut source)
        return _coconut_tail_call_of(withText)("Version", _coconut_partial(fromJSONKey, Version), v)  #1345 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1345 (line in Coconut source)

__all__ = [  #1348 (line in Coconut source)
    "Value",  #1349 (line in Coconut source)
    "Object",  #1350 (line in Coconut source)
    "Array",  #1351 (line in Coconut source)
    "String",  #1352 (line in Coconut source)
    "Number",  #1353 (line in Coconut source)
    "Bool",  #1354 (line in Coconut source)
    "Null",  #1355 (line in Coconut source)
    "object",  #1356 (line in Coconut source)
    "pair",  #1357 (line in Coconut source)
    "emptyObject",  #1358 (line in Coconut source)
    "emptyArray",  #1359 (line in Coconut source)
    "toJSON",  #1360 (line in Coconut source)
    "encode",  #1361 (line in Coconut source)
    "encodePretty",  #1362 (line in Coconut source)
    "Result",  #1363 (line in Coconut source)
    "Error",  #1364 (line in Coconut source)
    "Success",  #1365 (line in Coconut source)
    "fromJSON",  #1366 (line in Coconut source)
    "parseJSON",  #1367 (line in Coconut source)
    "eitherDecode",  #1368 (line in Coconut source)
    "eitherDecodeStrict",  #1369 (line in Coconut source)
    "decode",  #1370 (line in Coconut source)
    "decodeStrict",  #1371 (line in Coconut source)
    "parseEither",  #1372 (line in Coconut source)
    "parseMaybe",  #1373 (line in Coconut source)
    "withObject",  #1374 (line in Coconut source)
    "withArray",  #1375 (line in Coconut source)
    "withText",  #1376 (line in Coconut source)
    "withScientific",  #1377 (line in Coconut source)
    "withBool",  #1378 (line in Coconut source)
    "field",  #1379 (line in Coconut source)
    "fieldMaybe", "_coconut_op_U2e_U21_U3d",  #1380 (line in Coconut source)
    "pairOmit",  #1382 (line in Coconut source)
    "explicitToField",  #1383 (line in Coconut source)
    "isEmptyArray",  #1384 (line in Coconut source)
    "SumEncoding",  #1385 (line in Coconut source)
    "TaggedObject",  #1386 (line in Coconut source)
    "UntaggedValue",  #1387 (line in Coconut source)
    "ObjectWithSingleField",  #1388 (line in Coconut source)
    "TwoElemArray",  #1389 (line in Coconut source)
    "defaultTaggedObject",  #1390 (line in Coconut source)
    "Options",  #1391 (line in Coconut source)
    "defaultOptions",  #1392 (line in Coconut source)
    "camelTo2",  #1393 (line in Coconut source)
    "omitField",  #1394 (line in Coconut source)
    "genericToJSON",  #1395 (line in Coconut source)
    "toJSONKey",  #1396 (line in Coconut source)
    "fromJSONKey",  #1397 (line in Coconut source)
    "genericParseJSON",  #1398 (line in Coconut source)
    "omittedField",  #1399 (line in Coconut source)
    "deriveJSON",  #1400 (line in Coconut source)
    "decodeStrictText",  #1401 (line in Coconut source)
    "eitherDecodeStrictText",  #1402 (line in Coconut source)
    "decode_",  #1403 (line in Coconut source)
    "eitherDecode_",  #1404 (line in Coconut source)
    "decodeStrict_",  #1405 (line in Coconut source)
    "eitherDecodeStrict_",  #1406 (line in Coconut source)
    "AesonException",  #1407 (line in Coconut source)
    "throwDecode",  #1408 (line in Coconut source)
    "throwDecodeStrict",  #1409 (line in Coconut source)
    "throwDecodeStrictText",  #1410 (line in Coconut source)
    "encodeFile",  #1411 (line in Coconut source)
    "decodeFileStrict",  #1412 (line in Coconut source)
    "eitherDecodeFileStrict",  #1413 (line in Coconut source)
    "decodeFileStrict_",  #1414 (line in Coconut source)
    "eitherDecodeFileStrict_",  #1415 (line in Coconut source)
    "withEmbeddedJSON",  #1416 (line in Coconut source)
    "typeMismatch",  #1417 (line in Coconut source)
    "unexpected",  #1418 (line in Coconut source)
    "parseFail",  #1419 (line in Coconut source)
    "modifyFailure",  #1420 (line in Coconut source)
    "prependFailure",  #1421 (line in Coconut source)
    "withPath", "_coconut_op_U3c_U3f_U3e",  #1422 (line in Coconut source)
    "explicitParseField",  #1424 (line in Coconut source)
    "explicitParseFieldMaybe",  #1425 (line in Coconut source)
    "explicitParseFieldMaybe_",  #1426 (line in Coconut source)
    "fieldMaybe_",  #1427 (line in Coconut source)
    "fieldOmit",  #1428 (line in Coconut source)
    "parseField",  #1429 (line in Coconut source)
    "parseFieldMaybe",  #1430 (line in Coconut source)
    "parseFieldMaybe_",  #1431 (line in Coconut source)
    "parseFieldOmit",  #1432 (line in Coconut source)
    "parseIndexedJSON",  #1433 (line in Coconut source)
    "listParser"]  #1434 (line in Coconut source)
