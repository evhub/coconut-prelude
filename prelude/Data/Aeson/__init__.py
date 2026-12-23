#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x90c381e6

# Compiled with Coconut version 3.4.0-post_dev31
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
_coconut_header_info = ('3.4.0-post_dev31', '39', True)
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
from prelude.util import _union_of as _variant_base  #60 (line in Coconut source)
from prelude.util import _union_variants as _cases  #60 (line in Coconut source)
from prelude.util import type_parts  #60 (line in Coconut source)
from prelude.util import field_types  #60 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #61 (line in Coconut source)
from prelude.Data.Aeson.Path import JSONPathElement  #62 (line in Coconut source)
from prelude.Data.Aeson.Path import _element_path  #62 (line in Coconut source)
from prelude.Data.Aeson.Path import _key_path  #62 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #63 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #64 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #65 (line in Coconut source)
from prelude.Data.Scientific import Generic  #65 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #65 (line in Coconut source)
from prelude.Data.Scientific import isInteger  #65 (line in Coconut source)
from prelude.Data.Scientific import _as_scientific  #65 (line in Coconut source)
from prelude.Data.Scientific import _from_text  #65 (line in Coconut source)
from prelude.Data.Scientific import _simplest  #65 (line in Coconut source)
from prelude.Data.Scientific import _terminating  #65 (line in Coconut source)
from prelude.Data.Sequence import Seq  #75 (line in Coconut source)
from prelude.Data.These import These_  #76 (line in Coconut source)
from prelude.Data.These import This  #76 (line in Coconut source)
from prelude.Data.These import That  #76 (line in Coconut source)
from prelude.Data.These import These  #76 (line in Coconut source)
from prelude.Data.Time import Day  #77 (line in Coconut source)
from prelude.Data.Time import DayOfWeek  #77 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #77 (line in Coconut source)
from prelude.Data.Time import LocalTime  #77 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #77 (line in Coconut source)
from prelude.Data.Time import UTCTime  #77 (line in Coconut source)
from prelude.Data.Time import DiffTime  #77 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #77 (line in Coconut source)
from prelude.Data.Time import CalendarDiffDays  #77 (line in Coconut source)
from prelude.Data.Time import CalendarDiffTime  #77 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #77 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #77 (line in Coconut source)
from prelude.Data.Time import secondsToNominalDiffTime  #77 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #92 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #93 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #93 (line in Coconut source)
from prelude.Data.Tree import Node  #94 (line in Coconut source)
from prelude.Data.Version import Version  #95 (line in Coconut source)
from prelude.Data.Version import showVersion  #95 (line in Coconut source)
from prelude.Data.Version import parseVersion  #95 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #96 (line in Coconut source)


# Values:


class _coconut_union_Value(_coconut.union_base):  #102 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int, a
    --  float, or (if a float would change or lose any of its digits) a Scientific
    """  #107 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    if TYPE_CHECKING:  #102 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Object], _coconut.typing.Type[Array], _coconut.typing.Type[String], _coconut.typing.Type[Number], _coconut.typing.Type[Bool], _coconut.typing.Type[Null]], ...]]'  #102 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #102 (line in Coconut source)
    else:  #102 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'String', 'Number', 'Bool', 'Null')  #102 (line in Coconut source)

    @staticmethod  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def __arbitrary__() -> T.Any:  #121 (line in Coconut source)
        """Any JSON value, whose parts share out its size."""  #122 (line in Coconut source)
        from prelude.Test.QuickCheck import sized  #123 (line in Coconut source)
        return _coconut_tail_call_of(sized)(_arbitrary_value)  #124 (line in Coconut source)


    def __shrink__(self: Value) -> _coconut.typing.Iterable[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #126 (line in Coconut source)
        from prelude.Test.QuickCheck import shrink  #127 (line in Coconut source)
        _coconut_case_match_to_0 = self  #128 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #129 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #129 (line in Coconut source)
            items = _coconut_sentinel  #129 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Object):  #129 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Object and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Object, 'Object', 1)  #129 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #129 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_0[0]  #129 (line in Coconut source)
                _coconut_case_match_check_0 = True  #129 (line in Coconut source)
        if _coconut_case_match_check_0:  #129 (line in Coconut source)
            items = _coconut_match_set_name_items  #129 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #129 (line in Coconut source)
            return (map)(_coconut_base_compose(frozendict, (Object, 0, False)), shrink(T.Dict[str, Value], items))  #129 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #130 (line in Coconut source)
                elems = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Array):  #130 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Array and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Array, 'Array', 1)  #130 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #130 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_1[0]  #130 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_case_match_check_0:  #130 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #130 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
                return (map)(_coconut_base_compose(tuple, (Array, 0, False)), shrink(T.List[Value], elems))  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #131 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #131 (line in Coconut source)
                text = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, String):  #131 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is String and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, String, 'String', 1)  #131 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #131 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_2[0]  #131 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_case_match_check_0:  #131 (line in Coconut source)
                text = _coconut_match_set_name_text  #131 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
                return (map)(String, shrink(str, text))  #131 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #132 (line in Coconut source)
                n = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Number):  #132 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Number and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Number, 'Number', 1)  #132 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #132 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3[0]  #132 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_case_match_check_0:  #132 (line in Coconut source)
                n = _coconut_match_set_name_n  #132 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
                return (map)(Number, shrink(type(n), n))  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #133 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #133 (line in Coconut source)
                b = _coconut_sentinel  #133 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Bool):  #133 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Bool and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Bool, 'Bool', 1)  #133 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #133 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_4[0]  #133 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_case_match_check_0:  #133 (line in Coconut source)
                b = _coconut_match_set_name_b  #133 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
                return (map)(Bool, shrink(bool, b))  #133 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Null):  #134 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Null and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, Null, 'Null', 0)  #134 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #134 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
                return ()  #134 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Object) or _coconut.isinstance(_coconut_case_match_to_0, Array) or _coconut.isinstance(_coconut_case_match_to_0, String) or _coconut.isinstance(_coconut_case_match_to_0, Number) or _coconut.isinstance(_coconut_case_match_to_0, Bool) or _coconut.isinstance(_coconut_case_match_to_0, Null):  #128 (line in Coconut source)
                    _coconut.match_already_handled()  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #128 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #128 (line in Coconut source)

        raise _coconut_MatchError('match self:', _coconut_case_match_to_0)  #128 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #102 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #102 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.typing.NamedTuple("Object", [("items", 'T.Mapping[str, T.Any]')]), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('items',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        items: T.Mapping[str, T.Any]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #108 (line in Coconut source)

class Array(_coconut_union_Value, _coconut.typing.NamedTuple("Array", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('elems',)  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        elems: T.Tuple[T.Any, ...]  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)

    @_coconut_tco  #111 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #111 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_forward_compose(showsPrec(11, list(self.elems)), showString("Array ")))  #112 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elems',))  #112 (line in Coconut source)

class String(_coconut_union_Value, _coconut.typing.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('text',)  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        text: str  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #114 (line in Coconut source)
class Number(_coconut_union_Value, _coconut.typing.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float, Scientific]')]), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('n',)  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        n: _coconut.typing.Union[int, float, Scientific]  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #115 (line in Coconut source)
class Bool(_coconut_union_Value, _coconut.typing.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('b',)  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        b: bool  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b',))  #116 (line in Coconut source)
class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ()  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)


if TYPE_CHECKING:  #102 (line in Coconut source)
    Value = Object | Array | String | Number | Bool | Null  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, String, Number, Bool, Null)  #102 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #102 (line in Coconut source)
    Value = _coconut_union_Value  #102 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def _arbitrary_value(size: int) -> T.Any:  #137 (line in Coconut source)
    from prelude.Test.QuickCheck import arbitrary  #138 (line in Coconut source)
    from prelude.Test.QuickCheck import elements  #138 (line in Coconut source)
    from prelude.Test.QuickCheck import listOf  #138 (line in Coconut source)
    from prelude.Test.QuickCheck import oneof  #138 (line in Coconut source)
    from prelude.Test.QuickCheck import resize  #138 (line in Coconut source)
    texts = arbitrary(str)  #139 (line in Coconut source)
    parts = resize(size // 4, arbitrary(Value))  #140 (line in Coconut source)
    leaves = [  #141 (line in Coconut source)
        elements([Null(), Bool(True), Bool(False)]),  #142 (line in Coconut source)
        (fmap)(String, texts),  #143 (line in Coconut source)
        (fmap)(Number, arbitrary(int)),  #144 (line in Coconut source)
        (fmap)(_coconut_base_compose(_plainest, (Number, 0, False)), arbitrary(Scientific))]  #145 (line in Coconut source)
    return _coconut_tail_call_of(oneof)(leaves if size < 2 else leaves + [  #147 (line in Coconut source)
        (fmap)(_coconut_base_compose(tuple, (Array, 0, False)), listOf(parts)),  #148 (line in Coconut source)
        (fmap)(_coconut_base_compose(frozendict, (Object, 0, False)), listOf(liftA2((_coconut_comma_op), texts, parts)))])  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_value)  #137 (line in Coconut source)


def _value_type_name(v: T.Any) -> str:  #153 (line in Coconut source)
    return type(v).__name__ if (isinstance)(v, Value) else "a non-Value"  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #153 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #156 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #161 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(kwargs.items())  #163 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #156 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #166 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #169 (line in Coconut source)
    return (key, toJSON(value))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #166 (line in Coconut source)


def pairOmit(key: str, value: T.Any) -> T.List[(_coconut.typing.Tuple[str, Value])]:  #173 (line in Coconut source)
    """
    (.?=) :: ToJSON v => Key -> v -> [Pair]
    -- no pairs at all if value is Nothing (or None), otherwise one:
    --  object([pair("a", 1), *pairOmit("b", b)])
    """  #178 (line in Coconut source)
    return [] if omitField(value) else [pair(key, value),]  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairOmit)  #173 (line in Coconut source)


def explicitToField(encoder: _coconut.typing.Callable[[T.Any], Value], key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #182 (line in Coconut source)
    """
    explicitToField :: (v -> Value) -> Key -> v -> Pair
    """  #185 (line in Coconut source)
    return (key, encoder(value))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitToField)  #182 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
emptyArray: Value = Array(())  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


def isEmptyArray(v: Value) -> bool:  #193 (line in Coconut source)
    """
    isEmptyArray :: Value -> Bool
    """  #196 (line in Coconut source)
    return v == emptyArray  #197 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyArray)  #193 (line in Coconut source)


class _coconut_union_SumEncoding(_coconut.union_base):  #203 (line in Coconut source)
    """
    data SumEncoding
        = TaggedObject {tagFieldName :: String, contentsFieldName :: String}
        | UntaggedValue | ObjectWithSingleField | TwoElemArray
    -- how to write which variant of a union a value is: in a field beside
    --  the variant's own, not at all, as {name: fields}, or as [name, fields]
    --  (the fields of a data type always have names, so contentsFieldName
    --  goes unused)
    """  #212 (line in Coconut source)
    __slots__ = ()  #203 (line in Coconut source)
    if TYPE_CHECKING:  #203 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TaggedObject], _coconut.typing.Type[UntaggedValue], _coconut.typing.Type[ObjectWithSingleField], _coconut.typing.Type[TwoElemArray]], ...]]'  #203 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SumEncoding]]'  #203 (line in Coconut source)
    else:  #203 (line in Coconut source)
        _coconut_union_variants = ('TaggedObject', 'UntaggedValue', 'ObjectWithSingleField', 'TwoElemArray')  #203 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SumEncoding'))(_coconut_union_SumEncoding)  #203 (line in Coconut source)
class TaggedObject(_coconut_union_SumEncoding, _coconut.typing.NamedTuple("TaggedObject", [("tagFieldName", 'str'), ("contentsFieldName", 'str')]), _coconut.union_variant):  #213 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ('tagFieldName', 'contentsFieldName')  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        tagFieldName: str  #213 (line in Coconut source)
        contentsFieldName: str  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tagFieldName, contentsFieldName,) = _coconut.data_field_getters(2)  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)
    def __new__(cls, tagFieldName: str="tag", contentsFieldName: str="contents"):  #213 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tagFieldName, contentsFieldName))  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #213 (line in Coconut source)
        _field_defaults = {"tagFieldName": __new__.__defaults__[0], "contentsFieldName": __new__.__defaults__[1]}  #213 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tagFieldName', 'contentsFieldName'))  #213 (line in Coconut source)
class UntaggedValue(_coconut_union_SumEncoding, _coconut.collections.namedtuple("UntaggedValue", ()), _coconut.union_variant):  #214 (line in Coconut source)
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ()  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)

class ObjectWithSingleField(_coconut_union_SumEncoding, _coconut.collections.namedtuple("ObjectWithSingleField", ()), _coconut.union_variant):  #215 (line in Coconut source)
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

class TwoElemArray(_coconut_union_SumEncoding, _coconut.collections.namedtuple("TwoElemArray", ()), _coconut.union_variant):  #216 (line in Coconut source)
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



#: defaultTaggedObject :: SumEncoding
if TYPE_CHECKING:  #203 (line in Coconut source)
    SumEncoding = TaggedObject | UntaggedValue | ObjectWithSingleField | TwoElemArray  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    _coconut_union_SumEncoding.__union_variants__ = (TaggedObject, UntaggedValue, ObjectWithSingleField, TwoElemArray)  #203 (line in Coconut source)
    _coconut_union_SumEncoding.__union__ = _coconut_union_SumEncoding  #203 (line in Coconut source)
    SumEncoding = _coconut_union_SumEncoding  #203 (line in Coconut source)

defaultTaggedObject: SumEncoding = TaggedObject("tag", "contents")  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)


class Options(_coconut.typing.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]'), ("constructorTagModifier", '_coconut.typing.Callable[[str], str]'), ("allNullaryToStringTag", 'bool'), ("omitNothingFields", 'bool'), ("allowOmittedFields", 'bool'), ("sumEncoding", 'SumEncoding'), ("unwrapUnaryRecords", 'bool'), ("tagSingleConstructors", 'bool'), ("rejectUnknownFields", 'bool')])):  #223 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String, ...}
    -- how a data type converts to and from JSON, with aeson's fields:
    --  change defaultOptions with _replace
    """  #238 (line in Coconut source)


#: defaultOptions :: Options
    __slots__ = ()  #223 (line in Coconut source)
    _coconut_is_data = True  #223 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields')  #223 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #223 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #223 (line in Coconut source)
    def __eq__(self, other):  #223 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #223 (line in Coconut source)
    def __hash__(self):  #223 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #223 (line in Coconut source)
    if not TYPE_CHECKING:  #223 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #223 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]  #223 (line in Coconut source)
        allNullaryToStringTag: bool  #223 (line in Coconut source)
        omitNothingFields: bool  #223 (line in Coconut source)
        allowOmittedFields: bool  #223 (line in Coconut source)
        sumEncoding: SumEncoding  #223 (line in Coconut source)
        unwrapUnaryRecords: bool  #223 (line in Coconut source)
        tagSingleConstructors: bool  #223 (line in Coconut source)
        rejectUnknownFields: bool  #223 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #223 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #223 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #223 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #223 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #223 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields,) = _coconut.data_field_getters(9)  #223 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #223 (line in Coconut source)
    def __new__(cls,  #223 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident,  #224 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]=ident,  #225 (line in Coconut source)
        allNullaryToStringTag: bool=True,  #226 (line in Coconut source)
        omitNothingFields: bool=False,  #227 (line in Coconut source)
        allowOmittedFields: bool=True,  #228 (line in Coconut source)
        sumEncoding: SumEncoding=defaultTaggedObject,  #229 (line in Coconut source)
        unwrapUnaryRecords: bool=False,  #230 (line in Coconut source)
        tagSingleConstructors: bool=False,  #231 (line in Coconut source)
        rejectUnknownFields: bool=False):  #232 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields))  #223 (line in Coconut source)
    if not TYPE_CHECKING:  #223 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #223 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0], "constructorTagModifier": __new__.__defaults__[1], "allNullaryToStringTag": __new__.__defaults__[2], "omitNothingFields": __new__.__defaults__[3], "allowOmittedFields": __new__.__defaults__[4], "sumEncoding": __new__.__defaults__[5], "unwrapUnaryRecords": __new__.__defaults__[6], "tagSingleConstructors": __new__.__defaults__[7], "rejectUnknownFields": __new__.__defaults__[8]}  #223 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields'))  #223 (line in Coconut source)

defaultOptions = Options()  #242 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def camelTo2(sep: str, name: str) -> str:  #245 (line in Coconut source)
    """
    camelTo2 :: Char -> String -> String
    -- camelTo2("_", "CamelAPICase") == "camel_api_case"
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(((_re.sub)(r"([a-z0-9])([A-Z])", fr"\1{sep}\2",  #250 (line in Coconut source)
        (_re.sub)(r"([^\W_])([A-Z][a-z])", fr"\1{sep}\2", name)))  #252 (line in Coconut source)
        .lower)()  #254 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(camelTo2)  #245 (line in Coconut source)


def _all_nullary(base: T.Any) -> bool:  #261 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #261 (line in Coconut source)


if TYPE_CHECKING:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def toJSON(x: T.Any) -> Value:  #265 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #265 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #265 (line in Coconut source)
else:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #268 (line in Coconut source)
    def toJSON(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #265 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #265 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #265 (line in Coconut source)
        while True:  #265 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #265 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

            if TYPE_CHECKING:  #265 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #265 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #265 (line in Coconut source)
            if not _coconut_match_check_0:  #270 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
                if TYPE_CHECKING:  #270 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #270 (line in Coconut source)
                    x = _coconut_sentinel  #270 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #270 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Value):  #270 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_0 = True  #270 (line in Coconut source)
                if _coconut_match_check_0:  #270 (line in Coconut source)
                    x = _coconut_match_set_name_x  #270 (line in Coconut source)

                    return x  #270 (line in Coconut source)

            if not _coconut_match_check_0:  #271 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
                if TYPE_CHECKING:  #271 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #271 (line in Coconut source)
                    x = _coconut_sentinel  #271 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #271 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #271 (line in Coconut source)
                    if not _coconut_match_kwargs:  #271 (line in Coconut source)
                        _coconut_match_check_0 = True  #271 (line in Coconut source)
                if _coconut_match_check_0:  #271 (line in Coconut source)
                    x = _coconut_match_set_name_x  #271 (line in Coconut source)
                    if (defines)(x, "__toJSON__"):  #271 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toJSON__"))()  #271 (line in Coconut source)
                    else:  #271 (line in Coconut source)
                        _coconut_match_check_0 = False  #271 (line in Coconut source)

            if not _coconut_match_check_0:  #272 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #272 (line in Coconut source)
                if TYPE_CHECKING:  #272 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
                if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_0 = True  #272 (line in Coconut source)
                if _coconut_match_check_0:  #272 (line in Coconut source)

                    return Null()  #272 (line in Coconut source)

            if not _coconut_match_check_0:  #273 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
                if TYPE_CHECKING:  #273 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #273 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #273 (line in Coconut source)
                    x = _coconut_sentinel  #273 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #273 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, bool):  #273 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_0 = True  #273 (line in Coconut source)
                if _coconut_match_check_0:  #273 (line in Coconut source)
                    x = _coconut_match_set_name_x  #273 (line in Coconut source)

                    return Bool(x)  #273 (line in Coconut source)

            if not _coconut_match_check_0:  #274 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
                if TYPE_CHECKING:  #274 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #274 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #274 (line in Coconut source)
                    x = _coconut_sentinel  #274 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #274 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #274 (line in Coconut source)
                    if not _coconut_match_kwargs:  #274 (line in Coconut source)
                        _coconut_match_check_0 = True  #274 (line in Coconut source)
                if _coconut_match_check_0:  #274 (line in Coconut source)
                    x = _coconut_match_set_name_x  #274 (line in Coconut source)
                    if (isinstance)(x, float) and _math.isnan(x):  #274 (line in Coconut source)

                        return Null()  #274 (line in Coconut source)
                    else:  #274 (line in Coconut source)
                        _coconut_match_check_0 = False  #274 (line in Coconut source)

            if not _coconut_match_check_0:  #275 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
                if TYPE_CHECKING:  #275 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #275 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #275 (line in Coconut source)
                    x = _coconut_sentinel  #275 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #275 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_0 = True  #275 (line in Coconut source)
                if _coconut_match_check_0:  #275 (line in Coconut source)
                    x = _coconut_match_set_name_x  #275 (line in Coconut source)
                    if (isinstance)(x, float) and _math.isinf(x):  #275 (line in Coconut source)

                        return String("+inf" if x > 0 else "-inf")  #275 (line in Coconut source)
                    else:  #275 (line in Coconut source)
                        _coconut_match_check_0 = False  #275 (line in Coconut source)

            if not _coconut_match_check_0:  #276 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
                if TYPE_CHECKING:  #276 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #276 (line in Coconut source)
                    x = _coconut_sentinel  #276 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #276 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, (int, float)):  #276 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_0 = True  #276 (line in Coconut source)
                if _coconut_match_check_0:  #276 (line in Coconut source)
                    x = _coconut_match_set_name_x  #276 (line in Coconut source)

                    return Number(x)  #276 (line in Coconut source)

            if not _coconut_match_check_0:  #277 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #277 (line in Coconut source)
                if TYPE_CHECKING:  #277 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #277 (line in Coconut source)
                    x = _coconut_sentinel  #277 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #277 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, str):  #277 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_0 = True  #277 (line in Coconut source)
                if _coconut_match_check_0:  #277 (line in Coconut source)
                    x = _coconut_match_set_name_x  #277 (line in Coconut source)

                    return String(x)  #277 (line in Coconut source)

            if not _coconut_match_check_0:  #278 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #278 (line in Coconut source)
                if TYPE_CHECKING:  #278 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #278 (line in Coconut source)
                    y = _coconut_sentinel  #278 (line in Coconut source)
                if _coconut_match_args_len == 1:  #278 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #278 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Just):  #278 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut.matched_fields  #278 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #278 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_14[0]  #278 (line in Coconut source)
                            if not _coconut_match_kwargs:  #278 (line in Coconut source)
                                _coconut_match_check_0 = True  #278 (line in Coconut source)
                if _coconut_match_check_0:  #278 (line in Coconut source)
                    y = _coconut_match_set_name_y  #278 (line in Coconut source)

                    try:  #278 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #278 (line in Coconut source)
                    except _coconut.NameError:  #278 (line in Coconut source)
                        _coconut_tre_check_0 = False  #278 (line in Coconut source)
                    if _coconut_tre_check_0:  #278 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #278 (line in Coconut source)
                        continue  #278 (line in Coconut source)
                    else:  #278 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(y)  #278 (line in Coconut source)


            if not _coconut_match_check_0:  #279 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
                if TYPE_CHECKING:  #279 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                if _coconut_match_args_len == 1:  #279 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #279 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #279 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut.matched_fields  #279 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #279 (line in Coconut source)
                            if not _coconut_match_kwargs:  #279 (line in Coconut source)
                                _coconut_match_check_0 = True  #279 (line in Coconut source)
                if _coconut_match_check_0:  #279 (line in Coconut source)

                    return Null()  #279 (line in Coconut source)

            if not _coconut_match_check_0:  #280 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
                if TYPE_CHECKING:  #280 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #280 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #280 (line in Coconut source)
                    l = _coconut_sentinel  #280 (line in Coconut source)
                if _coconut_match_args_len == 1:  #280 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #280 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Left):  #280 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut.matched_fields  #280 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #280 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_18[0]  #280 (line in Coconut source)
                            if not _coconut_match_kwargs:  #280 (line in Coconut source)
                                _coconut_match_check_0 = True  #280 (line in Coconut source)
                if _coconut_match_check_0:  #280 (line in Coconut source)
                    l = _coconut_match_set_name_l  #280 (line in Coconut source)

                    return Object(_coconut_frozendict({"Left": toJSON(l)}))  #280 (line in Coconut source)

            if not _coconut_match_check_0:  #281 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
                if TYPE_CHECKING:  #281 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #281 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #281 (line in Coconut source)
                    r = _coconut_sentinel  #281 (line in Coconut source)
                if _coconut_match_args_len == 1:  #281 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #281 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Right):  #281 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Right, 'Right', 1)  # type: _coconut.matched_fields  #281 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #281 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_20[0]  #281 (line in Coconut source)
                            if not _coconut_match_kwargs:  #281 (line in Coconut source)
                                _coconut_match_check_0 = True  #281 (line in Coconut source)
                if _coconut_match_check_0:  #281 (line in Coconut source)
                    r = _coconut_match_set_name_r  #281 (line in Coconut source)

                    return Object(_coconut_frozendict({"Right": toJSON(r)}))  #281 (line in Coconut source)

            if not _coconut_match_check_0:  #282 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #282 (line in Coconut source)
                if TYPE_CHECKING:  #282 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #282 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #282 (line in Coconut source)
                    x = _coconut_sentinel  #282 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #282 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, Wrapper):  #282 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_0 = True  #282 (line in Coconut source)
                if _coconut_match_check_0:  #282 (line in Coconut source)
                    x = _coconut_match_set_name_x  #282 (line in Coconut source)

                    try:  #282 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #282 (line in Coconut source)
                    except _coconut.NameError:  #282 (line in Coconut source)
                        _coconut_tre_check_0 = False  #282 (line in Coconut source)
                    if _coconut_tre_check_0:  #282 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #282 (line in Coconut source)
                        continue  #282 (line in Coconut source)
                    else:  #282 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(x.unwrap())  #282 (line in Coconut source)


            if not _coconut_match_check_0:  #283 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
                if TYPE_CHECKING:  #283 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #283 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #283 (line in Coconut source)
                    x = _coconut_sentinel  #283 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #283 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #283 (line in Coconut source)
                        _coconut_match_check_0 = True  #283 (line in Coconut source)
                if _coconut_match_check_0:  #283 (line in Coconut source)
                    x = _coconut_match_set_name_x  #283 (line in Coconut source)
                    if (hasattr)(x, "_fields"):  #283 (line in Coconut source)

                        return _coconut_tail_call_of(genericToJSON)(defaultOptions, x)  #283 (line in Coconut source)
                    else:  #283 (line in Coconut source)
                        _coconut_match_check_0 = False  #283 (line in Coconut source)

            if not _coconut_match_check_0:  #284 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
                if TYPE_CHECKING:  #284 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #284 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #284 (line in Coconut source)
                    x = _coconut_sentinel  #284 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #284 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, _abc.Mapping):  #284 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_0 = True  #284 (line in Coconut source)
                if _coconut_match_check_0:  #284 (line in Coconut source)
                    x = _coconut_match_set_name_x  #284 (line in Coconut source)

                    return _coconut_tail_call_of(_mapping_to_json)(x)  #284 (line in Coconut source)

            if not _coconut_match_check_0:  #285 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
                if TYPE_CHECKING:  #285 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #285 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #285 (line in Coconut source)
                    x = _coconut_sentinel  #285 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #285 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_24, (frozenset, set)):  #285 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_0 = True  #285 (line in Coconut source)
                if _coconut_match_check_0:  #285 (line in Coconut source)
                    x = _coconut_match_set_name_x  #285 (line in Coconut source)

                    return Array(tuple(map(toJSON, _sorted_if_possible(x))))  #285 (line in Coconut source)

            if not _coconut_match_check_0:  #286 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
                if TYPE_CHECKING:  #286 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #286 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #286 (line in Coconut source)
                    x = _coconut_sentinel  #286 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #286 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, _abc.Iterable):  #286 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_0 = True  #286 (line in Coconut source)
                if _coconut_match_check_0:  #286 (line in Coconut source)
                    x = _coconut_match_set_name_x  #286 (line in Coconut source)
                    if not (isinstance)(x, (bytes, bytearray)):  #286 (line in Coconut source)

                        return Array(tuple(map(toJSON, x)))  #286 (line in Coconut source)
                    else:  #286 (line in Coconut source)
                        _coconut_match_check_0 = False  #286 (line in Coconut source)

            if not _coconut_match_check_0:  #287 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #287 (line in Coconut source)
                if TYPE_CHECKING:  #287 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #287 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #287 (line in Coconut source)
                    x = _coconut_sentinel  #287 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #287 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_0 = True  #287 (line in Coconut source)
                if _coconut_match_check_0:  #287 (line in Coconut source)
                    x = _coconut_match_set_name_x  #287 (line in Coconut source)

                    raise TypeError(f"no ToJSON instance for {type(x).__name__}")  #288 (line in Coconut source)



            if _coconut_match_check_0 is False:  #265 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON:', _coconut_match_args)  #265 (line in Coconut source)
            return None  #265 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #265 (line in Coconut source)



def omitField(x: T.Any) -> bool:  #291 (line in Coconut source)
    """
    omitField :: ToJSON a => a -> Bool
    -- whether omitNothingFields and pairOmit leave x out
    """  #295 (line in Coconut source)
    return x is None or (isinstance)(x, Nothing)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omitField)  #291 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #299 (line in Coconut source)
    return sorted(xs) if all(((isinstance)(x, (int, float, str, Scientific)) for x in xs)) else list(xs)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #299 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def genericToJSON(opts: Options, x: T.Any) -> Value:  #303 (line in Coconut source)
    """
    genericToJSON :: (Generic a, GToJSON (Rep a)) => Options -> a -> Value
    -- the Value for a data type (or a variant of a union), as opts say
    """  #307 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #309 (line in Coconut source)
    _coconut_where_name_0 = opts.constructorTagModifier(type(x).__name__)  #310 (line in Coconut source)


    if _coconut_where_base_0 is not None or opts.tagSingleConstructors:  #308 (line in Coconut source)
        return _coconut_tail_call_of(_encode_variant)(opts, _coconut_where_name_0, x)  #308 (line in Coconut source)
    return _coconut_tail_call_of(_encode_fields)(opts, x)  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToJSON)  #303 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def _encode_fields(opts: Options, x: T.Any) -> Value:  #313 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(x._fields) == 1 and _variant_base(type(x)) is None:  #315 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(getattr(x, x._fields[0]))  #314 (line in Coconut source)
    return Object(  #316 (line in Coconut source)
                _coconut_frozendict({opts.fieldLabelModifier(name): toJSON(getattr(x, name)) for name in x._fields  #318 (line in Coconut source)
                if not (opts.omitNothingFields and omitField(getattr(x, name)))}))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_fields)  #313 (line in Coconut source)


def _encode_variant(opts: Options, name: str, x: T.Any) -> Value:  #325 (line in Coconut source)
    if opts.allNullaryToStringTag and _all_nullary((type(x) if (__coconut_none_coalesce_0__ := _variant_base(type(x))) is None else __coconut_none_coalesce_0__)) and not x._fields:  #326 (line in Coconut source)
        return String(name)  #327 (line in Coconut source)
    fields = _encode_fields(opts, x)  #328 (line in Coconut source)
    _coconut_case_match_to_1 = opts.sumEncoding  #329 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #330 (line in Coconut source)
    if TYPE_CHECKING:  #330 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #330 (line in Coconut source)
        _coconut_match_set_name_tag = _coconut_sentinel  #330 (line in Coconut source)
        tag = _coconut_sentinel  #330 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject):  #330 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TaggedObject and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, TaggedObject, 'TaggedObject', 2)  #330 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #330 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_match_temp_27[0]  #330 (line in Coconut source)
            _coconut_case_match_check_1 = True  #330 (line in Coconut source)
    if _coconut_case_match_check_1:  #330 (line in Coconut source)
        tag = _coconut_match_set_name_tag  #330 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #330 (line in Coconut source)
        return Object(_coconut_frozendict({tag: String(name)}) | T.cast(T.Any, fields).items)  #330 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #331 (line in Coconut source)
        if TYPE_CHECKING:  #331 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #331 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue):  #331 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is UntaggedValue and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, UntaggedValue, 'UntaggedValue', 0)  #331 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #331 (line in Coconut source)
                _coconut_case_match_check_1 = True  #331 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #331 (line in Coconut source)
            return fields if x._fields else String(name)  #331 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #332 (line in Coconut source)
        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #332 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField):  #332 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ObjectWithSingleField and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #332 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #332 (line in Coconut source)
                _coconut_case_match_check_1 = True  #332 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #332 (line in Coconut source)
            return Object(_coconut_frozendict({name: fields if x._fields else emptyArray}))  #332 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #333 (line in Coconut source)
        if TYPE_CHECKING:  #333 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #333 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #333 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TwoElemArray and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, TwoElemArray, 'TwoElemArray', 0)  #333 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #333 (line in Coconut source)
                _coconut_case_match_check_1 = True  #333 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #333 (line in Coconut source)
            return Array((String(name), fields if x._fields else emptyArray))  #333 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #329 (line in Coconut source)
        if TYPE_CHECKING:  #329 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #329 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject) or _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue) or _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField) or _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #329 (line in Coconut source)
                _coconut.match_already_handled()  #329 (line in Coconut source)
            else:  #329 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #329 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #329 (line in Coconut source)

    raise _coconut_MatchError('return match opts.sumEncoding:', _coconut_case_match_to_1)  #329 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_variant)  #325 (line in Coconut source)


if TYPE_CHECKING:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def toJSONKey(x: T.Any) -> Maybe[str]:  #336 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #336 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #336 (line in Coconut source)
else:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Maybe[str]'})  #343 (line in Coconut source)
    def toJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #336 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #336 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #336 (line in Coconut source)
        while True:  #336 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #336 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #336 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #336 (line in Coconut source)
            if not _coconut_match_check_1:  #345 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
                if TYPE_CHECKING:  #345 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #345 (line in Coconut source)
                    x = _coconut_sentinel  #345 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #345 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #345 (line in Coconut source)
                    if not _coconut_match_kwargs:  #345 (line in Coconut source)
                        _coconut_match_check_1 = True  #345 (line in Coconut source)
                if _coconut_match_check_1:  #345 (line in Coconut source)
                    x = _coconut_match_set_name_x  #345 (line in Coconut source)
                    if (defines)(x, "__toJSONKey__"):  #345 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(method(x, "__toJSONKey__")())  #345 (line in Coconut source)
                    else:  #345 (line in Coconut source)
                        _coconut_match_check_1 = False  #345 (line in Coconut source)

            if not _coconut_match_check_1:  #346 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
                if TYPE_CHECKING:  #346 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #346 (line in Coconut source)
                    x = _coconut_sentinel  #346 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #346 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, str):  #346 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_1 = True  #346 (line in Coconut source)
                if _coconut_match_check_1:  #346 (line in Coconut source)
                    x = _coconut_match_set_name_x  #346 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #346 (line in Coconut source)

            if not _coconut_match_check_1:  #347 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
                if TYPE_CHECKING:  #347 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #347 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #347 (line in Coconut source)
                    x = _coconut_sentinel  #347 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #347 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, bool):  #347 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #347 (line in Coconut source)
                        if not _coconut_match_kwargs:  #347 (line in Coconut source)
                            _coconut_match_check_1 = True  #347 (line in Coconut source)
                if _coconut_match_check_1:  #347 (line in Coconut source)
                    x = _coconut_match_set_name_x  #347 (line in Coconut source)

                    return _coconut_tail_call_of(Just)("true" if x else "false")  #347 (line in Coconut source)

            if not _coconut_match_check_1:  #348 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #348 (line in Coconut source)
                if TYPE_CHECKING:  #348 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #348 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #348 (line in Coconut source)
                    x = _coconut_sentinel  #348 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #348 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #348 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_34, (int, float)):  #348 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_1 = True  #348 (line in Coconut source)
                if _coconut_match_check_1:  #348 (line in Coconut source)
                    x = _coconut_match_set_name_x  #348 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(repr(x))  #348 (line in Coconut source)

            if not _coconut_match_check_1:  #349 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #349 (line in Coconut source)
                if TYPE_CHECKING:  #349 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #349 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #349 (line in Coconut source)
                    x = _coconut_sentinel  #349 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #349 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_35, Wrapper):  #349 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35  #349 (line in Coconut source)
                        if not _coconut_match_kwargs:  #349 (line in Coconut source)
                            _coconut_match_check_1 = True  #349 (line in Coconut source)
                if _coconut_match_check_1:  #349 (line in Coconut source)
                    x = _coconut_match_set_name_x  #349 (line in Coconut source)

                    try:  #349 (line in Coconut source)
                        _coconut_tre_check_0 = toJSONKey is _coconut_recursive_func_1  #349 (line in Coconut source)
                    except _coconut.NameError:  #349 (line in Coconut source)
                        _coconut_tre_check_0 = False  #349 (line in Coconut source)
                    if _coconut_tre_check_0:  #349 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x.unwrap())  #349 (line in Coconut source)
                        continue  #349 (line in Coconut source)
                    else:  #349 (line in Coconut source)
                        return _coconut_tail_call_of(toJSONKey)(x.unwrap())  #349 (line in Coconut source)


            if not _coconut_match_check_1:  #350 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #350 (line in Coconut source)
                if TYPE_CHECKING:  #350 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #350 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #350 (line in Coconut source)
                    x = _coconut_sentinel  #350 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #350 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #350 (line in Coconut source)
                    if not _coconut_match_kwargs:  #350 (line in Coconut source)
                        _coconut_match_check_1 = True  #350 (line in Coconut source)
                if _coconut_match_check_1:  #350 (line in Coconut source)
                    x = _coconut_match_set_name_x  #350 (line in Coconut source)
                    if _variant_base(type(x)) is not None and _all_nullary(_variant_base(type(x))):  #350 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(type(x).__name__)  #350 (line in Coconut source)
                    else:  #350 (line in Coconut source)
                        _coconut_match_check_1 = False  #350 (line in Coconut source)

            if not _coconut_match_check_1:  #351 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #351 (line in Coconut source)
                if TYPE_CHECKING:  #351 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #351 (line in Coconut source)
                if _coconut_match_args_len == 1:  #351 (line in Coconut source)
                    if not _coconut_match_kwargs:  #351 (line in Coconut source)
                        _coconut_match_check_1 = True  #351 (line in Coconut source)
                if _coconut_match_check_1:  #351 (line in Coconut source)

                    return nothing  #351 (line in Coconut source)



            if _coconut_match_check_1 is False:  #336 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSONKey:', _coconut_match_args)  #336 (line in Coconut source)
            return None  #336 (line in Coconut source)

    _coconut_recursive_func_1 = toJSONKey  #336 (line in Coconut source)



def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #354 (line in Coconut source)
    _coconut_where_keys_0 = (  #359 (line in Coconut source)
        (tuple)(  #362 (line in Coconut source)
        (map)(toJSONKey,  #361 (line in Coconut source)
        m.keys())))  #360 (line in Coconut source)


    return (Object(_coconut_frozendict({T.cast(T.Any, k).x: toJSON(v) for k, v in zip(_coconut_where_keys_0, m.values())}))  #355 (line in Coconut source)
        if all(((isinstance)(k, Just) for k in _coconut_where_keys_0))  #356 (line in Coconut source)
        else Array(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items()))))  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #354 (line in Coconut source)


def _python_number(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float]:  #366 (line in Coconut source)
    return float(n) if (isinstance)(n, Scientific) else n  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_number)  #366 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _plain(v: Value, number: _coconut.typing.Callable[[T.Any], T.Any]=_python_number) -> T.Any:  #369 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #370 (line in Coconut source)
    _coconut_case_match_to_2 = v  #371 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #372 (line in Coconut source)
    if TYPE_CHECKING:  #372 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #372 (line in Coconut source)
        _coconut_match_set_name_items = _coconut_sentinel  #372 (line in Coconut source)
        items = _coconut_sentinel  #372 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Object):  #372 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Object and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Object, 'Object', 1)  #372 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #372 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_37[0]  #372 (line in Coconut source)
            _coconut_case_match_check_2 = True  #372 (line in Coconut source)
    if _coconut_case_match_check_2:  #372 (line in Coconut source)
        items = _coconut_match_set_name_items  #372 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #372 (line in Coconut source)
        return {k: _plain(item, number) for k, item in items.items()}  #373 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #374 (line in Coconut source)
        if TYPE_CHECKING:  #374 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #374 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #374 (line in Coconut source)
            elems = _coconut_sentinel  #374 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Array):  #374 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Array and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Array, 'Array', 1)  #374 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #374 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_38[0]  #374 (line in Coconut source)
                _coconut_case_match_check_2 = True  #374 (line in Coconut source)
        if _coconut_case_match_check_2:  #374 (line in Coconut source)
            elems = _coconut_match_set_name_elems  #374 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #374 (line in Coconut source)
            return [_plain(e, number) for e in elems]  #375 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #376 (line in Coconut source)
        if TYPE_CHECKING:  #376 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #376 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #376 (line in Coconut source)
            text = _coconut_sentinel  #376 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, String):  #376 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is String and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, String, 'String', 1)  #376 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #376 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_39[0]  #376 (line in Coconut source)
                _coconut_case_match_check_2 = True  #376 (line in Coconut source)
        if _coconut_case_match_check_2:  #376 (line in Coconut source)
            text = _coconut_match_set_name_text  #376 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #376 (line in Coconut source)
            return text  #377 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #378 (line in Coconut source)
        if TYPE_CHECKING:  #378 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #378 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #378 (line in Coconut source)
            n = _coconut_sentinel  #378 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Number):  #378 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Number and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Number, 'Number', 1)  #378 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #378 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_40[0]  #378 (line in Coconut source)
                _coconut_case_match_check_2 = True  #378 (line in Coconut source)
        if _coconut_case_match_check_2:  #378 (line in Coconut source)
            n = _coconut_match_set_name_n  #378 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #378 (line in Coconut source)
            return _coconut_tail_call_of(number)(n)  #379 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #380 (line in Coconut source)
        if TYPE_CHECKING:  #380 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #380 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #380 (line in Coconut source)
            b = _coconut_sentinel  #380 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Bool):  #380 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Bool and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Bool, 'Bool', 1)  #380 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #380 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_41[0]  #380 (line in Coconut source)
                _coconut_case_match_check_2 = True  #380 (line in Coconut source)
        if _coconut_case_match_check_2:  #380 (line in Coconut source)
            b = _coconut_match_set_name_b  #380 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #380 (line in Coconut source)
            return b  #381 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #382 (line in Coconut source)
        return None  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #369 (line in Coconut source)


def _from_plain(x: T.Any) -> Value:  #386 (line in Coconut source)
    """The Value for json.loads's result."""  #387 (line in Coconut source)
    _coconut_case_match_to_3 = x  #388 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #389 (line in Coconut source)
    if TYPE_CHECKING:  #389 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #389 (line in Coconut source)
    if _coconut_case_match_to_3 is None:  #389 (line in Coconut source)
        _coconut_case_match_check_3 = True  #389 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #389 (line in Coconut source)
        return Null()  #390 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #391 (line in Coconut source)
        if TYPE_CHECKING:  #391 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #391 (line in Coconut source)
            try: assert x is not None  #391 (line in Coconut source)
            finally: pass  #391 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_3, bool, 'bool', 0) is not None)):  #391 (line in Coconut source)
            _coconut_case_match_check_3 = True  #391 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                try: assert _coconut.isinstance(x, bool)  #391 (line in Coconut source)
                finally: pass  #391 (line in Coconut source)
            return Bool(x)  #392 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #393 (line in Coconut source)
        if TYPE_CHECKING:  #393 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #393 (line in Coconut source)
            try: assert not _coconut.isinstance(x, bool)  #393 (line in Coconut source)
            finally: pass  #393 (line in Coconut source)
        _coconut_case_match_check_3 = True  #393 (line in Coconut source)
        if _coconut_case_match_check_3:  #393 (line in Coconut source)
            _coconut_case_match_check_3 = False  #393 (line in Coconut source)
            if not _coconut_case_match_check_3:  #393 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_3, int, 'int', 0) is not None)):  #393 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #393 (line in Coconut source)

            if not _coconut_case_match_check_3:  #393 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_3, float, 'float', 0) is not None)):  #393 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #393 (line in Coconut source)

            if not _coconut_case_match_check_3:  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Scientific):  #393 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_3, Scientific, 'Scientific', 2)  # type: _coconut.matched_fields  #393 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #393 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #393 (line in Coconut source)


        if _coconut_case_match_check_3 is True:  #393 (line in Coconut source)
            if TYPE_CHECKING:  #393 (line in Coconut source)
                try: assert _coconut.isinstance(x, (int, float, Scientific))  #393 (line in Coconut source)
                finally: pass  #393 (line in Coconut source)
            return Number(x)  #394 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #395 (line in Coconut source)
        if TYPE_CHECKING:  #395 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #395 (line in Coconut source)
            try: assert not _coconut.isinstance(x, (int, float, _coconut.unhandled_data_type(Scientific, 2)[0] or Scientific))  #395 (line in Coconut source)
            finally: pass  #395 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_3, str, 'str', 0) is not None)):  #395 (line in Coconut source)
            _coconut_case_match_check_3 = True  #395 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #395 (line in Coconut source)
            if TYPE_CHECKING:  #395 (line in Coconut source)
                try: assert _coconut.isinstance(x, str)  #395 (line in Coconut source)
                finally: pass  #395 (line in Coconut source)
            return String(x)  #396 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #397 (line in Coconut source)
        if TYPE_CHECKING:  #397 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #397 (line in Coconut source)
            try: assert not _coconut.isinstance(x, str)  #397 (line in Coconut source)
            finally: pass  #397 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, list)) and ((list is _coconut.list or _coconut_match_fields(_coconut_case_match_to_3, list, 'list', 0) is not None)):  #397 (line in Coconut source)
            _coconut_case_match_check_3 = True  #397 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #397 (line in Coconut source)
            if TYPE_CHECKING:  #397 (line in Coconut source)
                try: assert _coconut.isinstance(x, list)  #397 (line in Coconut source)
                finally: pass  #397 (line in Coconut source)
            return Array(tuple(map(_from_plain, x)))  #398 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #399 (line in Coconut source)
        if TYPE_CHECKING:  #399 (line in Coconut source)
            try: assert not _coconut.isinstance(x, list)  #399 (line in Coconut source)
            finally: pass  #399 (line in Coconut source)
        return Object(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #386 (line in Coconut source)


class _NeedsAllDigits(Exception):  #403 (line in Coconut source)
    """Raised for a Value with a number that json.dumps would write as a different one."""  #404 (line in Coconut source)


if TYPE_CHECKING:  #407 (line in Coconut source)
    @_coconut_tco  #407 (line in Coconut source)
    def _plainest(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float, Scientific]:  #407 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #407 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #407 (line in Coconut source)
else:  #407 (line in Coconut source)
    @_coconut_tco  #407 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": '_coconut.typing.Union[int, float, Scientific]'})  #408 (line in Coconut source)
    def _plainest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #407 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #407 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #407 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #407 (line in Coconut source)

        if TYPE_CHECKING:  #407 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #407 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #407 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #407 (line in Coconut source)
        if not _coconut_match_check_2:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #410 (line in Coconut source)
            if TYPE_CHECKING:  #410 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #410 (line in Coconut source)
                n = _coconut_sentinel  #410 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #410 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_43  #410 (line in Coconut source)
                if not _coconut_match_kwargs:  #410 (line in Coconut source)
                    _coconut_match_check_2 = True  #410 (line in Coconut source)
            if _coconut_match_check_2:  #410 (line in Coconut source)
                n = _coconut_match_set_name_n  #410 (line in Coconut source)
                if not (isinstance)(n, Scientific):  #410 (line in Coconut source)
# (up to the exponent that aeson writes an integer out in full for)
                    return n  #410 (line in Coconut source)

                else:  #410 (line in Coconut source)
                    _coconut_match_check_2 = False  #410 (line in Coconut source)

        if not _coconut_match_check_2:  #412 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #412 (line in Coconut source)
            if TYPE_CHECKING:  #412 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #412 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #412 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #412 (line in Coconut source)
                n = _coconut_sentinel  #412 (line in Coconut source)
                e = _coconut_sentinel  #412 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #412 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Scientific):  #412 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_44  #412 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Scientific, 'Scientific', 2)  # type: _coconut.matched_fields  #412 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_45[1]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_2 = True  #412 (line in Coconut source)
            if _coconut_match_check_2:  #412 (line in Coconut source)
                n = _coconut_match_set_name_n  #412 (line in Coconut source)
                e = _coconut_match_set_name_e  #412 (line in Coconut source)
                if e <= 1024 and isInteger(n):  #412 (line in Coconut source)

                    return int(n)  #412 (line in Coconut source)
                else:  #412 (line in Coconut source)
                    _coconut_match_check_2 = False  #412 (line in Coconut source)

        if not _coconut_match_check_2:  #413 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #413 (line in Coconut source)
            if TYPE_CHECKING:  #413 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #413 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #413 (line in Coconut source)
                n = _coconut_sentinel  #413 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #413 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #413 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_46  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_2 = True  #413 (line in Coconut source)
            if _coconut_match_check_2:  #413 (line in Coconut source)
                n = _coconut_match_set_name_n  #413 (line in Coconut source)

                return _coconut_tail_call_of(_simplest)(n)  #413 (line in Coconut source)



        if _coconut_match_check_2 is False:  #407 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plainest:', _coconut_match_args)  #407 (line in Coconut source)




def _dumpable(n: _coconut.typing.Union[int, float, Scientific]) -> T.Any:  #416 (line in Coconut source)
    """A number for json.dumps to write."""  #417 (line in Coconut source)
    plain = _plainest(n)  #418 (line in Coconut source)
    if (isinstance)(plain, Scientific):  #419 (line in Coconut source)
        raise _NeedsAllDigits()  #420 (line in Coconut source)
    return plain  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumpable)  #416 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def _dumps(v: Value, indent: _coconut.typing.Optional[int]) -> bytes:  #424 (line in Coconut source)
    try:  #425 (line in Coconut source)
        text = _json.dumps(_plain(v, _dumpable), **_style(indent))  #426 (line in Coconut source)
    except _NeedsAllDigits:  #427 (line in Coconut source)
        return _coconut_tail_call_of(_written(indent, "\n", v).encode)("utf-8")  #428 (line in Coconut source)
    return _coconut_tail_call_of(text.encode)("utf-8")  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumps)  #424 (line in Coconut source)


def _style(indent: _coconut.typing.Optional[int]) -> dict[str, T.Any]:  #432 (line in Coconut source)
    return {"indent": indent, "separators": (",", ":" if indent is None else ": "), "ensure_ascii": False, "allow_nan": False}  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style)  #432 (line in Coconut source)


if TYPE_CHECKING:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    def _written(indent: _coconut.typing.Optional[int], margin: str, v: Value) -> str:  #436 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #436 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #436 (line in Coconut source)
else:  #436 (line in Coconut source)
    @_coconut_tco  #436 (line in Coconut source)
    @_coconut_match_params('0 indent, margin, v', {"indent": '_coconut.typing.Optional[int]', "margin": 'str', "v": 'Value', "return": 'str'})  #437 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #436 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #436 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #436 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #436 (line in Coconut source)

        if TYPE_CHECKING:  #436 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #436 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #436 (line in Coconut source)
        if not _coconut_match_check_3:  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #439 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_sentinel  #439 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #439 (line in Coconut source)
                indent = _coconut_sentinel  #439 (line in Coconut source)
                margin = _coconut_sentinel  #439 (line in Coconut source)
                items = _coconut_sentinel  #439 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #439 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #439 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #439 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #439 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Object):  #439 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Object and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, Object, 'Object', 1)  #439 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #439 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_48[0]  #439 (line in Coconut source)
                        if not _coconut_match_kwargs:  #439 (line in Coconut source)
                            _coconut_match_check_3 = True  #439 (line in Coconut source)
            if _coconut_match_check_3:  #439 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #439 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #439 (line in Coconut source)
                items = _coconut_match_set_name_items  #439 (line in Coconut source)
                if items:  #439 (line in Coconut source)

                    colon = ":" if indent is None else ": "  #440 (line in Coconut source)
                    inner = margin + " " * ((0 if indent is None else indent))  #441 (line in Coconut source)
                    return _coconut_tail_call_of(_bracketed)("{", "}", indent, margin, [  #442 (line in Coconut source)
                        _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item) for k, item in items.items()])  #443 (line in Coconut source)
                else:  #439 (line in Coconut source)
                    _coconut_match_check_3 = False  #439 (line in Coconut source)

        if not _coconut_match_check_3:  #445 (line in Coconut source)
            if TYPE_CHECKING:  #445 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #445 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #445 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_sentinel  #445 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #445 (line in Coconut source)
                indent = _coconut_sentinel  #445 (line in Coconut source)
                margin = _coconut_sentinel  #445 (line in Coconut source)
                elems = _coconut_sentinel  #445 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #445 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #445 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #445 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #445 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Array):  #445 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Array and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Array, 'Array', 1)  #445 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #445 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_50[0]  #445 (line in Coconut source)
                        if not _coconut_match_kwargs:  #445 (line in Coconut source)
                            _coconut_match_check_3 = True  #445 (line in Coconut source)
            if _coconut_match_check_3:  #445 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #445 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #445 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #445 (line in Coconut source)
                if elems:  #445 (line in Coconut source)

                    return _coconut_tail_call_of(_bracketed)("[", "]", indent, margin, [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #446 (line in Coconut source)
                else:  #445 (line in Coconut source)
                    _coconut_match_check_3 = False  #445 (line in Coconut source)

        if not _coconut_match_check_3:  #447 (line in Coconut source)
            if TYPE_CHECKING:  #447 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #447 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #447 (line in Coconut source)
                n = _coconut_sentinel  #447 (line in Coconut source)
            if _coconut_match_args_len == 3:  #447 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #447 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Number):  #447 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Number and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, Number, 'Number', 1)  #447 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #447 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_52[0]  #447 (line in Coconut source)
                        if not _coconut_match_kwargs:  #447 (line in Coconut source)
                            _coconut_match_check_3 = True  #447 (line in Coconut source)
            if _coconut_match_check_3:  #447 (line in Coconut source)
                n = _coconut_match_set_name_n  #447 (line in Coconut source)
                if (isinstance)(_plainest(n), Scientific):  #448 (line in Coconut source)

                    return _coconut_tail_call_of(formatScientific)(Generic(), nothing, T.cast(T.Any, n))  #449 (line in Coconut source)
                else:  #448 (line in Coconut source)
                    _coconut_match_check_3 = False  #447 (line in Coconut source)

        if not _coconut_match_check_3:  #450 (line in Coconut source)
            if TYPE_CHECKING:  #450 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #450 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #450 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #450 (line in Coconut source)
                indent = _coconut_sentinel  #450 (line in Coconut source)
                v = _coconut_sentinel  #450 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("indent" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #450 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #450 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #450 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_53  #450 (line in Coconut source)
                if not _coconut_match_kwargs:  #450 (line in Coconut source)
                    _coconut_match_check_3 = True  #450 (line in Coconut source)
            if _coconut_match_check_3:  #450 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #450 (line in Coconut source)
                v = _coconut_match_set_name_v  #450 (line in Coconut source)

                return _coconut_tail_call_of(_json.dumps)(_plain(v, _dumpable), **_style(indent))  #450 (line in Coconut source)



        if _coconut_match_check_3 is False:  #436 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written:', _coconut_match_args)  #436 (line in Coconut source)




def _bracketed(start: str, end: str, indent: _coconut.typing.Optional[int], margin: str, items: T.List[str]) -> str:  #453 (line in Coconut source)
    _coconut_where_gap_0 = "" if indent is None else margin + " " * indent  #455 (line in Coconut source)


    return start + f",{_coconut_where_gap_0}".join(["", *items])[1:] + ("" if indent is None else margin) + end  #454 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #453 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #458 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), None)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #458 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #467 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #471 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), indent)  #472 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #467 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #478 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #481 (line in Coconut source)
    __slots__ = ()  #478 (line in Coconut source)
    if TYPE_CHECKING:  #478 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Error], _coconut.typing.Type[Success]], ...]]'  #478 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #478 (line in Coconut source)
    else:  #478 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #478 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #478 (line in Coconut source)
class Error(_coconut_union_Result, _coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.union_variant):  #482 (line in Coconut source)
    __slots__ = ()  #482 (line in Coconut source)
    _coconut_is_data = True  #482 (line in Coconut source)
    __match_args__ = ('msg',)  #482 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #482 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #482 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #482 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #482 (line in Coconut source)
    def __eq__(self, other):  #482 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #482 (line in Coconut source)
    def __hash__(self):  #482 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #482 (line in Coconut source)
    if not TYPE_CHECKING:  #482 (line in Coconut source)
        msg: str  #482 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #482 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #482 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #482 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #482 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #482 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #482 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #482 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #482 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("x", 'T.Any')]), _coconut.union_variant):  #483 (line in Coconut source)
    __slots__ = ()  #483 (line in Coconut source)
    _coconut_is_data = True  #483 (line in Coconut source)
    __match_args__ = ('x',)  #483 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #483 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #483 (line in Coconut source)
    def __eq__(self, other):  #483 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #483 (line in Coconut source)
    def __hash__(self):  #483 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #483 (line in Coconut source)
    if not TYPE_CHECKING:  #483 (line in Coconut source)
        x: T.Any  #483 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #483 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #483 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #483 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #483 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #483 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #483 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #483 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #483 (line in Coconut source)


if TYPE_CHECKING:  #478 (line in Coconut source)
    Result = Error | Success  #478 (line in Coconut source)
else:  #478 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #478 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #478 (line in Coconut source)
    Result = _coconut_union_Result  #478 (line in Coconut source)

@_coconut_tco  #486 (line in Coconut source)
def _type_name(tp: T.Any) -> str:  #486 (line in Coconut source)
    if TYPE_CHECKING:  #487 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #487 (line in Coconut source)
    else:  #487 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #487 (line in Coconut source)
        if _coconut_tail_operand_0:  #487 (line in Coconut source)
            return _coconut_tail_operand_0  #487 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)("typing.", "")  #487 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #486 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #490 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"parsing {tp_name} failed, expected {expected}, but encountered {_value_type_name(v)}")  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #490 (line in Coconut source)


@_coconut_tco  #494 (line in Coconut source)
def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #494 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #495 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #497 (line in Coconut source)


    if (__coconut_none_coalesce_1__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None:  #496 (line in Coconut source)
        return _coconut_tail_call_of(Right)([r.x for r in _coconut_where_items_1])  #496 (line in Coconut source)
    return __coconut_none_coalesce_1__  #496 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #494 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #500 (line in Coconut source)
# prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #502 (line in Coconut source)
        return _coconut_tail_call_of(Left)(path + _path_sep(result.x))  #502 (line in Coconut source)
    return result  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #500 (line in Coconut source)


def _path_sep(msg: str) -> str:  #505 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #505 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #509 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #511 (line in Coconut source)


    return _coconut_where_origin_0 is Maybe or _coconut_where_origin_0 is Just or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp))  #510 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #509 (line in Coconut source)


def _is_value_type(origin: T.Any) -> bool:  #514 (line in Coconut source)
    return origin is Value or (isinstance)(origin, type) and (issubclass)(origin, Value)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_value_type)  #514 (line in Coconut source)


def _is_array_type(origin: T.Any) -> bool:  #518 (line in Coconut source)
    return origin is tuple or origin in _SEQUENCES or origin in _SETS  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array_type)  #518 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def _parse(tp: T.Any, v: Value) -> Either:  #522 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #523 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_0 = type_parts(tp)  #525 (line in Coconut source)


    return _coconut_tail_call_of(_parse_as)(_coconut_where_origin_1, _coconut_where_args_0, tp, v)  #524 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #522 (line in Coconut source)


if TYPE_CHECKING:  #528 (line in Coconut source)
    @_coconut_tco  #528 (line in Coconut source)
    def _parse_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, v: Value) -> Either:  #528 (line in Coconut source)
        """_parse, given tp's origin and args."""  #528 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #528 (line in Coconut source)
else:  #528 (line in Coconut source)
    @_coconut_tco  #528 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, v', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "v": 'Value', "return": 'Either'})  #529 (line in Coconut source)
    def _parse_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #528 (line in Coconut source)
        """_parse, given tp's origin and args."""  #528 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #528 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #528 (line in Coconut source)

        if TYPE_CHECKING:  #528 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #528 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #528 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #528 (line in Coconut source)
        if not _coconut_match_check_4:  #531 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #531 (line in Coconut source)
            if TYPE_CHECKING:  #531 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #531 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #531 (line in Coconut source)
                origin = _coconut_sentinel  #531 (line in Coconut source)
                v = _coconut_sentinel  #531 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #531 (line in Coconut source)
                if (_is_value_type)(_coconut_match_args[0]):  #531 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #531 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #531 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_54  #531 (line in Coconut source)
                    if not _coconut_match_kwargs:  #531 (line in Coconut source)
                        _coconut_match_check_4 = True  #531 (line in Coconut source)
            if _coconut_match_check_4:  #531 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #531 (line in Coconut source)
                v = _coconut_match_set_name_v  #531 (line in Coconut source)

                if (isinstance)(v, origin):  #532 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(v)  #532 (line in Coconut source)
                return _coconut_tail_call_of(_mismatch)(_type_name(origin), origin.__name__, v)  #532 (line in Coconut source)

        if not _coconut_match_check_4:  #534 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #534 (line in Coconut source)
            if TYPE_CHECKING:  #534 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #534 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #534 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #534 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #534 (line in Coconut source)
                origin = _coconut_sentinel  #534 (line in Coconut source)
                args = _coconut_sentinel  #534 (line in Coconut source)
                v = _coconut_sentinel  #534 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #534 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #534 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #534 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #534 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_55  #534 (line in Coconut source)
                if not _coconut_match_kwargs:  #534 (line in Coconut source)
                    _coconut_match_check_4 = True  #534 (line in Coconut source)
            if _coconut_match_check_4:  #534 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #534 (line in Coconut source)
                args = _coconut_match_set_name_args  #534 (line in Coconut source)
                v = _coconut_match_set_name_v  #534 (line in Coconut source)
                if (defines)(origin, "__parseJSON__"):  #534 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseJSON__"))(v, *args)  #534 (line in Coconut source)
                else:  #534 (line in Coconut source)
                    _coconut_match_check_4 = False  #534 (line in Coconut source)

        if not _coconut_match_check_4:  #535 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #535 (line in Coconut source)
            if TYPE_CHECKING:  #535 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #535 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #535 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #535 (line in Coconut source)
                origin = _coconut_sentinel  #535 (line in Coconut source)
                v = _coconut_sentinel  #535 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #535 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #535 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #535 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_56  #535 (line in Coconut source)
                if not _coconut_match_kwargs:  #535 (line in Coconut source)
                    _coconut_match_check_4 = True  #535 (line in Coconut source)
            if _coconut_match_check_4:  #535 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #535 (line in Coconut source)
                v = _coconut_match_set_name_v  #535 (line in Coconut source)
                if origin is T.Any or origin is object:  #535 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_plain(v))  #535 (line in Coconut source)
                else:  #535 (line in Coconut source)
                    _coconut_match_check_4 = False  #535 (line in Coconut source)

        if not _coconut_match_check_4:  #536 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #536 (line in Coconut source)
            if TYPE_CHECKING:  #536 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #536 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #536 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #536 (line in Coconut source)
                origin = _coconut_sentinel  #536 (line in Coconut source)
                tp = _coconut_sentinel  #536 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #536 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #536 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #536 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[3]  #536 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Null):  #536 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Null and _coconut.len(_coconut_match_temp_57) == 0 else _coconut_match_data_fields(_coconut_match_temp_57, Null, 'Null', 0)  #536 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #536 (line in Coconut source)
                        if not _coconut_match_kwargs:  #536 (line in Coconut source)
                            _coconut_match_check_4 = True  #536 (line in Coconut source)
            if _coconut_match_check_4:  #536 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #536 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #536 (line in Coconut source)
                if origin is type(None) or tp is None:  #536 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #536 (line in Coconut source)
                else:  #536 (line in Coconut source)
                    _coconut_match_check_4 = False  #536 (line in Coconut source)

        if not _coconut_match_check_4:  #537 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #537 (line in Coconut source)
            if TYPE_CHECKING:  #537 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #537 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #537 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #537 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #537 (line in Coconut source)
                origin = _coconut_sentinel  #537 (line in Coconut source)
                tp = _coconut_sentinel  #537 (line in Coconut source)
                v = _coconut_sentinel  #537 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #537 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #537 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #537 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #537 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_59  #537 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_60  #537 (line in Coconut source)
                if not _coconut_match_kwargs:  #537 (line in Coconut source)
                    _coconut_match_check_4 = True  #537 (line in Coconut source)
            if _coconut_match_check_4:  #537 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #537 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #537 (line in Coconut source)
                v = _coconut_match_set_name_v  #537 (line in Coconut source)
                if origin is type(None) or tp is None:  #537 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("()", "Null", v)  #537 (line in Coconut source)
                else:  #537 (line in Coconut source)
                    _coconut_match_check_4 = False  #537 (line in Coconut source)

        if not _coconut_match_check_4:  #538 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #538 (line in Coconut source)
            if TYPE_CHECKING:  #538 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #538 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #538 (line in Coconut source)
                b = _coconut_sentinel  #538 (line in Coconut source)
            if _coconut_match_args_len == 4:  #538 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #538 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[3]  #538 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, Bool):  #538 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is Bool and _coconut.len(_coconut_match_temp_61) == 1 else _coconut_match_data_fields(_coconut_match_temp_61, Bool, 'Bool', 1)  #538 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #538 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_62[0]  #538 (line in Coconut source)
                            if not _coconut_match_kwargs:  #538 (line in Coconut source)
                                _coconut_match_check_4 = True  #538 (line in Coconut source)
            if _coconut_match_check_4:  #538 (line in Coconut source)
                b = _coconut_match_set_name_b  #538 (line in Coconut source)

                return _coconut_tail_call_of(Right)(b)  #538 (line in Coconut source)

        if not _coconut_match_check_4:  #539 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #539 (line in Coconut source)
            if TYPE_CHECKING:  #539 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #539 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #539 (line in Coconut source)
                v = _coconut_sentinel  #539 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #539 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #539 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #539 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_63  #539 (line in Coconut source)
                    if not _coconut_match_kwargs:  #539 (line in Coconut source)
                        _coconut_match_check_4 = True  #539 (line in Coconut source)
            if _coconut_match_check_4:  #539 (line in Coconut source)
                v = _coconut_match_set_name_v  #539 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Bool", "Bool", v)  #539 (line in Coconut source)

        if not _coconut_match_check_4:  #540 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #540 (line in Coconut source)
            if TYPE_CHECKING:  #540 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #540 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #540 (line in Coconut source)
                n = _coconut_sentinel  #540 (line in Coconut source)
            if _coconut_match_args_len == 4:  #540 (line in Coconut source)
                if _coconut_match_args[0] == int:  #540 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3]  #540 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Number):  #540 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Number and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, Number, 'Number', 1)  #540 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #540 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_65[0]  #540 (line in Coconut source)
                            if not _coconut_match_kwargs:  #540 (line in Coconut source)
                                _coconut_match_check_4 = True  #540 (line in Coconut source)
            if _coconut_match_check_4:  #540 (line in Coconut source)
                n = _coconut_match_set_name_n  #540 (line in Coconut source)
                if (isinstance)(n, Scientific):  #540 (line in Coconut source)

                    return _coconut_tail_call_of(_bounded(n).__bind__)(_parse_integral)  #540 (line in Coconut source)
                else:  #540 (line in Coconut source)
                    _coconut_match_check_4 = False  #540 (line in Coconut source)

        if not _coconut_match_check_4:  #541 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #541 (line in Coconut source)
            if TYPE_CHECKING:  #541 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #541 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #541 (line in Coconut source)
                n = _coconut_sentinel  #541 (line in Coconut source)
            if _coconut_match_args_len == 4:  #541 (line in Coconut source)
                if _coconut_match_args[0] == int:  #541 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[3]  #541 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, Number):  #541 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Number and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, Number, 'Number', 1)  #541 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #541 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_67[0]  #541 (line in Coconut source)
                            if not _coconut_match_kwargs:  #541 (line in Coconut source)
                                _coconut_match_check_4 = True  #541 (line in Coconut source)
            if _coconut_match_check_4:  #541 (line in Coconut source)
                n = _coconut_match_set_name_n  #541 (line in Coconut source)
                if (isinstance)(n, int) or n.is_integer():  #541 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(int(n))  #541 (line in Coconut source)
                else:  #541 (line in Coconut source)
                    _coconut_match_check_4 = False  #541 (line in Coconut source)

        if not _coconut_match_check_4:  #542 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #542 (line in Coconut source)
            if TYPE_CHECKING:  #542 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #542 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #542 (line in Coconut source)
                m = _coconut_sentinel  #542 (line in Coconut source)
            if _coconut_match_args_len == 4:  #542 (line in Coconut source)
                if _coconut_match_args[0] == int:  #542 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[3]  #542 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, Number):  #542 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is Number and _coconut.len(_coconut_match_temp_68) == 1 else _coconut_match_data_fields(_coconut_match_temp_68, Number, 'Number', 1)  #542 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #542 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_69[0]  #542 (line in Coconut source)
                            if not _coconut_match_kwargs:  #542 (line in Coconut source)
                                _coconut_match_check_4 = True  #542 (line in Coconut source)
            if _coconut_match_check_4:  #542 (line in Coconut source)
                m = _coconut_match_set_name_m  #542 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f"parsing Int failed, unexpected floating number {m}")  #542 (line in Coconut source)

        if not _coconut_match_check_4:  #543 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #543 (line in Coconut source)
            if TYPE_CHECKING:  #543 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #543 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #543 (line in Coconut source)
                v = _coconut_sentinel  #543 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #543 (line in Coconut source)
                if _coconut_match_args[0] == int:  #543 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #543 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_70  #543 (line in Coconut source)
                    if not _coconut_match_kwargs:  #543 (line in Coconut source)
                        _coconut_match_check_4 = True  #543 (line in Coconut source)
            if _coconut_match_check_4:  #543 (line in Coconut source)
                v = _coconut_match_set_name_v  #543 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Int", "Number", v)  #543 (line in Coconut source)

        if not _coconut_match_check_4:  #544 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #544 (line in Coconut source)
            if TYPE_CHECKING:  #544 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #544 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #544 (line in Coconut source)
                f = _coconut_sentinel  #544 (line in Coconut source)
            if _coconut_match_args_len == 4:  #544 (line in Coconut source)
                if _coconut_match_args[0] == float:  #544 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3]  #544 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Number):  #544 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Number and _coconut.len(_coconut_match_temp_71) == 1 else _coconut_match_data_fields(_coconut_match_temp_71, Number, 'Number', 1)  #544 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #544 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_72[0]  #544 (line in Coconut source)
                            if not _coconut_match_kwargs:  #544 (line in Coconut source)
                                _coconut_match_check_4 = True  #544 (line in Coconut source)
            if _coconut_match_check_4:  #544 (line in Coconut source)
                f = _coconut_match_set_name_f  #544 (line in Coconut source)
# (as toJSON writes the ones that JSON doesn't have)
                return _coconut_tail_call_of(Right)(float(f))  #544 (line in Coconut source)


        if not _coconut_match_check_4:  #546 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #546 (line in Coconut source)
            if TYPE_CHECKING:  #546 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #546 (line in Coconut source)
            if _coconut_match_args_len == 4:  #546 (line in Coconut source)
                if _coconut_match_args[0] == float:  #546 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[3]  #546 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Null):  #546 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Null and _coconut.len(_coconut_match_temp_73) == 0 else _coconut_match_data_fields(_coconut_match_temp_73, Null, 'Null', 0)  #546 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #546 (line in Coconut source)
                            if not _coconut_match_kwargs:  #546 (line in Coconut source)
                                _coconut_match_check_4 = True  #546 (line in Coconut source)
            if _coconut_match_check_4:  #546 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float("nan"))  #546 (line in Coconut source)

        if not _coconut_match_check_4:  #547 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #547 (line in Coconut source)
            if TYPE_CHECKING:  #547 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #547 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #547 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_sentinel  #547 (line in Coconut source)
                s = _coconut_sentinel  #547 (line in Coconut source)
            if _coconut_match_args_len == 4:  #547 (line in Coconut source)
                if _coconut_match_args[0] == float:  #547 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[3]  #547 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_76, String):  #547 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_temp_76 if _coconut_type(_coconut_match_temp_76) is String and _coconut.len(_coconut_match_temp_76) == 1 else _coconut_match_data_fields(_coconut_match_temp_76, String, 'String', 1)  #547 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #547 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_75[0]  #547 (line in Coconut source)
                            if not _coconut_match_kwargs:  #547 (line in Coconut source)
                                _coconut_match_check_4 = True  #547 (line in Coconut source)
            if _coconut_match_check_4:  #547 (line in Coconut source)
                _coconut_match_check_4 = False  #547 (line in Coconut source)
                if not _coconut_match_check_4:  #547 (line in Coconut source)
                    if _coconut_match_temp_75[0] == "+inf":  #547 (line in Coconut source)
                        _coconut_match_check_4 = True  #547 (line in Coconut source)

                if not _coconut_match_check_4:  #547 (line in Coconut source)
                    if _coconut_match_temp_75[0] == "-inf":  #547 (line in Coconut source)
                        _coconut_match_check_4 = True  #547 (line in Coconut source)


            if _coconut_match_check_4:  #547 (line in Coconut source)
                s = _coconut_match_set_name_s  #547 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(s))  #547 (line in Coconut source)

        if not _coconut_match_check_4:  #548 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #548 (line in Coconut source)
            if TYPE_CHECKING:  #548 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #548 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #548 (line in Coconut source)
                v = _coconut_sentinel  #548 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #548 (line in Coconut source)
                if _coconut_match_args[0] == float:  #548 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #548 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_77  #548 (line in Coconut source)
                    if not _coconut_match_kwargs:  #548 (line in Coconut source)
                        _coconut_match_check_4 = True  #548 (line in Coconut source)
            if _coconut_match_check_4:  #548 (line in Coconut source)
                v = _coconut_match_set_name_v  #548 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #548 (line in Coconut source)

        if not _coconut_match_check_4:  #549 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #549 (line in Coconut source)
            if TYPE_CHECKING:  #549 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #549 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #549 (line in Coconut source)
                text = _coconut_sentinel  #549 (line in Coconut source)
            if _coconut_match_args_len == 4:  #549 (line in Coconut source)
                if _coconut_match_args[0] == str:  #549 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[3]  #549 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_78, String):  #549 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is String and _coconut.len(_coconut_match_temp_78) == 1 else _coconut_match_data_fields(_coconut_match_temp_78, String, 'String', 1)  #549 (line in Coconut source)
                        if _coconut_match_temp_79 is not None:  #549 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_79[0]  #549 (line in Coconut source)
                            if not _coconut_match_kwargs:  #549 (line in Coconut source)
                                _coconut_match_check_4 = True  #549 (line in Coconut source)
            if _coconut_match_check_4:  #549 (line in Coconut source)
                text = _coconut_match_set_name_text  #549 (line in Coconut source)

                return _coconut_tail_call_of(Right)(text)  #549 (line in Coconut source)

        if not _coconut_match_check_4:  #550 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #550 (line in Coconut source)
            if TYPE_CHECKING:  #550 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #550 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #550 (line in Coconut source)
                v = _coconut_sentinel  #550 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #550 (line in Coconut source)
                if _coconut_match_args[0] == str:  #550 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #550 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_80  #550 (line in Coconut source)
                    if not _coconut_match_kwargs:  #550 (line in Coconut source)
                        _coconut_match_check_4 = True  #550 (line in Coconut source)
            if _coconut_match_check_4:  #550 (line in Coconut source)
                v = _coconut_match_set_name_v  #550 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #550 (line in Coconut source)

        if not _coconut_match_check_4:  #551 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #551 (line in Coconut source)
            if TYPE_CHECKING:  #551 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #551 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #551 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #551 (line in Coconut source)
                origin = _coconut_sentinel  #551 (line in Coconut source)
                v = _coconut_sentinel  #551 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #551 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #551 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #551 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_81  #551 (line in Coconut source)
                if not _coconut_match_kwargs:  #551 (line in Coconut source)
                    _coconut_match_check_4 = True  #551 (line in Coconut source)
            if _coconut_match_check_4:  #551 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #551 (line in Coconut source)
                v = _coconut_match_set_name_v  #551 (line in Coconut source)
                if (_is_subclass)(origin, int):  #551 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_int_type)(origin, v)  #551 (line in Coconut source)
                else:  #551 (line in Coconut source)
                    _coconut_match_check_4 = False  #551 (line in Coconut source)

        if not _coconut_match_check_4:  #552 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #552 (line in Coconut source)
            if TYPE_CHECKING:  #552 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #552 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #552 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #552 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #552 (line in Coconut source)
                args = _coconut_sentinel  #552 (line in Coconut source)
                tp = _coconut_sentinel  #552 (line in Coconut source)
                v = _coconut_sentinel  #552 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #552 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #552 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #552 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #552 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #552 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_82  #552 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_83  #552 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_84  #552 (line in Coconut source)
                    if not _coconut_match_kwargs:  #552 (line in Coconut source)
                        _coconut_match_check_4 = True  #552 (line in Coconut source)
            if _coconut_match_check_4:  #552 (line in Coconut source)
                args = _coconut_match_set_name_args  #552 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #552 (line in Coconut source)
                v = _coconut_match_set_name_v  #552 (line in Coconut source)

                return _coconut_tail_call_of(_parse_union)(tp, args, v)  #552 (line in Coconut source)

        if not _coconut_match_check_4:  #553 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #553 (line in Coconut source)
            if TYPE_CHECKING:  #553 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #553 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #553 (line in Coconut source)
                origin = _coconut_sentinel  #553 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #553 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #553 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[3]  #553 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, Null):  #553 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_temp_85 if _coconut_type(_coconut_match_temp_85) is Null and _coconut.len(_coconut_match_temp_85) == 0 else _coconut_match_data_fields(_coconut_match_temp_85, Null, 'Null', 0)  #553 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #553 (line in Coconut source)
                        if not _coconut_match_kwargs:  #553 (line in Coconut source)
                            _coconut_match_check_4 = True  #553 (line in Coconut source)
            if _coconut_match_check_4:  #553 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #553 (line in Coconut source)
                if origin is Maybe or origin is Just:  #553 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #553 (line in Coconut source)
                else:  #553 (line in Coconut source)
                    _coconut_match_check_4 = False  #553 (line in Coconut source)

        if not _coconut_match_check_4:  #554 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #554 (line in Coconut source)
            if TYPE_CHECKING:  #554 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #554 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #554 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #554 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #554 (line in Coconut source)
                origin = _coconut_sentinel  #554 (line in Coconut source)
                args = _coconut_sentinel  #554 (line in Coconut source)
                v = _coconut_sentinel  #554 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #554 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #554 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #554 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #554 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_87  #554 (line in Coconut source)
                if not _coconut_match_kwargs:  #554 (line in Coconut source)
                    _coconut_match_check_4 = True  #554 (line in Coconut source)
            if _coconut_match_check_4:  #554 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #554 (line in Coconut source)
                args = _coconut_match_set_name_args  #554 (line in Coconut source)
                v = _coconut_match_set_name_v  #554 (line in Coconut source)
                if origin is Maybe or origin is Just:  #554 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Just, _parse(args[0] if args else T.Any, v))  #554 (line in Coconut source)
                else:  #554 (line in Coconut source)
                    _coconut_match_check_4 = False  #554 (line in Coconut source)

        if not _coconut_match_check_4:  #557 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #557 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #557 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #557 (line in Coconut source)
                args = _coconut_sentinel  #557 (line in Coconut source)
                items = _coconut_sentinel  #557 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #557 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #557 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #557 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[3]  #557 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_88, Object):  #557 (line in Coconut source)
                        _coconut_match_temp_89 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is Object and _coconut.len(_coconut_match_temp_88) == 1 else _coconut_match_data_fields(_coconut_match_temp_88, Object, 'Object', 1)  #557 (line in Coconut source)
                        if _coconut_match_temp_89 is not None:  #557 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_89[0]  #557 (line in Coconut source)
                            if not _coconut_match_kwargs:  #557 (line in Coconut source)
                                _coconut_match_check_4 = True  #557 (line in Coconut source)
            if _coconut_match_check_4:  #557 (line in Coconut source)
                args = _coconut_match_set_name_args  #557 (line in Coconut source)
                items = _coconut_match_set_name_items  #557 (line in Coconut source)
                if len(items) == 1 and ("Left" in items or "Right" in items):  #557 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_either)(args, items)  #558 (line in Coconut source)
                else:  #557 (line in Coconut source)
                    _coconut_match_check_4 = False  #557 (line in Coconut source)

        if not _coconut_match_check_4:  #560 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #560 (line in Coconut source)
            if TYPE_CHECKING:  #560 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #560 (line in Coconut source)
            if _coconut_match_args_len == 4:  #560 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #560 (line in Coconut source)
                    if not _coconut_match_kwargs:  #560 (line in Coconut source)
                        _coconut_match_check_4 = True  #560 (line in Coconut source)
            if _coconut_match_check_4:  #560 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #560 (line in Coconut source)
                    'parsing Either failed, expected an object with a single property "Left" or "Right"')  #561 (line in Coconut source)

        if not _coconut_match_check_4:  #563 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #563 (line in Coconut source)
            if TYPE_CHECKING:  #563 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #563 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #563 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #563 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #563 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #563 (line in Coconut source)
                origin = _coconut_sentinel  #563 (line in Coconut source)
                args = _coconut_sentinel  #563 (line in Coconut source)
                tp = _coconut_sentinel  #563 (line in Coconut source)
                elems = _coconut_sentinel  #563 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #563 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #563 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #563 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #563 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[2]  #563 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[3]  #563 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_90, Array):  #563 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_match_temp_90 if _coconut_type(_coconut_match_temp_90) is Array and _coconut.len(_coconut_match_temp_90) == 1 else _coconut_match_data_fields(_coconut_match_temp_90, Array, 'Array', 1)  #563 (line in Coconut source)
                        if _coconut_match_temp_91 is not None:  #563 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_91[0]  #563 (line in Coconut source)
                            if not _coconut_match_kwargs:  #563 (line in Coconut source)
                                _coconut_match_check_4 = True  #563 (line in Coconut source)
            if _coconut_match_check_4:  #563 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #563 (line in Coconut source)
                args = _coconut_match_set_name_args  #563 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #563 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #563 (line in Coconut source)

                return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #563 (line in Coconut source)

        if not _coconut_match_check_4:  #564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #564 (line in Coconut source)
            if TYPE_CHECKING:  #564 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #564 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #564 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #564 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #564 (line in Coconut source)
                origin = _coconut_sentinel  #564 (line in Coconut source)
                tp = _coconut_sentinel  #564 (line in Coconut source)
                v = _coconut_sentinel  #564 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #564 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #564 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #564 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #564 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #564 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_92  #564 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_93  #564 (line in Coconut source)
                    if not _coconut_match_kwargs:  #564 (line in Coconut source)
                        _coconut_match_check_4 = True  #564 (line in Coconut source)
            if _coconut_match_check_4:  #564 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #564 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #564 (line in Coconut source)
                v = _coconut_match_set_name_v  #564 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #564 (line in Coconut source)

        if not _coconut_match_check_4:  #565 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #565 (line in Coconut source)
            if TYPE_CHECKING:  #565 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #565 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #565 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #565 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #565 (line in Coconut source)
                origin = _coconut_sentinel  #565 (line in Coconut source)
                args = _coconut_sentinel  #565 (line in Coconut source)
                items = _coconut_sentinel  #565 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #565 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #565 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #565 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[3]  #565 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_94, Object):  #565 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_temp_94 if _coconut_type(_coconut_match_temp_94) is Object and _coconut.len(_coconut_match_temp_94) == 1 else _coconut_match_data_fields(_coconut_match_temp_94, Object, 'Object', 1)  #565 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #565 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_95[0]  #565 (line in Coconut source)
                        if not _coconut_match_kwargs:  #565 (line in Coconut source)
                            _coconut_match_check_4 = True  #565 (line in Coconut source)
            if _coconut_match_check_4:  #565 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #565 (line in Coconut source)
                args = _coconut_match_set_name_args  #565 (line in Coconut source)
                items = _coconut_match_set_name_items  #565 (line in Coconut source)
                if origin in _MAPPINGS:  #565 (line in Coconut source)
# (keys that aren't text are written as an Array of pairs)
                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #565 (line in Coconut source)

                else:  #565 (line in Coconut source)
                    _coconut_match_check_4 = False  #565 (line in Coconut source)

        if not _coconut_match_check_4:  #567 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #567 (line in Coconut source)
            if TYPE_CHECKING:  #567 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #567 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #567 (line in Coconut source)
                _coconut_match_set_name_key_tp = _coconut_sentinel  #567 (line in Coconut source)
                _coconut_match_set_name_value_tp = _coconut_sentinel  #567 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #567 (line in Coconut source)
                origin = _coconut_sentinel  #567 (line in Coconut source)
                key_tp = _coconut_sentinel  #567 (line in Coconut source)
                value_tp = _coconut_sentinel  #567 (line in Coconut source)
                elems = _coconut_sentinel  #567 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #567 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #567 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1]  #567 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[3]  #567 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_96, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_96, _coconut.list) or _coconut.isinstance(_coconut_match_temp_96, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_96) == 2) and (_coconut.isinstance(_coconut_match_temp_97, Array)):  #567 (line in Coconut source)
                    _coconut_match_set_name_key_tp = _coconut_match_temp_96[0]  #567 (line in Coconut source)
                    _coconut_match_set_name_value_tp = _coconut_match_temp_96[1]  #567 (line in Coconut source)
                    _coconut_match_temp_98 = _coconut_match_temp_97 if _coconut_type(_coconut_match_temp_97) is Array and _coconut.len(_coconut_match_temp_97) == 1 else _coconut_match_data_fields(_coconut_match_temp_97, Array, 'Array', 1)  #567 (line in Coconut source)
                    if _coconut_match_temp_98 is not None:  #567 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_98[0]  #567 (line in Coconut source)
                        if not _coconut_match_kwargs:  #567 (line in Coconut source)
                            _coconut_match_check_4 = True  #567 (line in Coconut source)
            if _coconut_match_check_4:  #567 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #567 (line in Coconut source)
                key_tp = _coconut_match_set_name_key_tp  #567 (line in Coconut source)
                value_tp = _coconut_match_set_name_value_tp  #567 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #567 (line in Coconut source)
                if origin in _MAPPINGS and key_tp not in (str, int):  #567 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_96, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_96, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_96, _coconut.str_like_types)):  #567 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #567 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(elems)))  #568 (line in Coconut source)
                else:  #567 (line in Coconut source)
                    _coconut_match_check_4 = False  #567 (line in Coconut source)

        if not _coconut_match_check_4:  #569 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #569 (line in Coconut source)
            if TYPE_CHECKING:  #569 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #569 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #569 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #569 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #569 (line in Coconut source)
                origin = _coconut_sentinel  #569 (line in Coconut source)
                tp = _coconut_sentinel  #569 (line in Coconut source)
                v = _coconut_sentinel  #569 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #569 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #569 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #569 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #569 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_99  #569 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_100  #569 (line in Coconut source)
                if not _coconut_match_kwargs:  #569 (line in Coconut source)
                    _coconut_match_check_4 = True  #569 (line in Coconut source)
            if _coconut_match_check_4:  #569 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #569 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #569 (line in Coconut source)
                v = _coconut_match_set_name_v  #569 (line in Coconut source)
                if origin in _MAPPINGS:  #569 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #569 (line in Coconut source)
                else:  #569 (line in Coconut source)
                    _coconut_match_check_4 = False  #569 (line in Coconut source)

        if not _coconut_match_check_4:  #570 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #570 (line in Coconut source)
            if TYPE_CHECKING:  #570 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #570 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #570 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #570 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #570 (line in Coconut source)
                origin = _coconut_sentinel  #570 (line in Coconut source)
                args = _coconut_sentinel  #570 (line in Coconut source)
                v = _coconut_sentinel  #570 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #570 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #570 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #570 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #570 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_101  #570 (line in Coconut source)
                if not _coconut_match_kwargs:  #570 (line in Coconut source)
                    _coconut_match_check_4 = True  #570 (line in Coconut source)
            if _coconut_match_check_4:  #570 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #570 (line in Coconut source)
                args = _coconut_match_set_name_args  #570 (line in Coconut source)
                v = _coconut_match_set_name_v  #570 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #570 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin, _parse(_wrapped(origin, args), v))  #570 (line in Coconut source)
                else:  #570 (line in Coconut source)
                    _coconut_match_check_4 = False  #570 (line in Coconut source)

        if not _coconut_match_check_4:  #571 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #571 (line in Coconut source)
            if TYPE_CHECKING:  #571 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #571 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #571 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #571 (line in Coconut source)
                tp = _coconut_sentinel  #571 (line in Coconut source)
                v = _coconut_sentinel  #571 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #571 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #571 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #571 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_102  #571 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_103  #571 (line in Coconut source)
                if not _coconut_match_kwargs:  #571 (line in Coconut source)
                    _coconut_match_check_4 = True  #571 (line in Coconut source)
            if _coconut_match_check_4:  #571 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #571 (line in Coconut source)
                v = _coconut_match_set_name_v  #571 (line in Coconut source)
                if _is_data(tp):  #571 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseJSON)(defaultOptions, tp, v)  #571 (line in Coconut source)
                else:  #571 (line in Coconut source)
                    _coconut_match_check_4 = False  #571 (line in Coconut source)

        if not _coconut_match_check_4:  #572 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #572 (line in Coconut source)
            if TYPE_CHECKING:  #572 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #572 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #572 (line in Coconut source)
                tp = _coconut_sentinel  #572 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #572 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #572 (line in Coconut source)
                if not _coconut_match_kwargs:  #572 (line in Coconut source)
                    _coconut_match_check_4 = True  #572 (line in Coconut source)
            if _coconut_match_check_4:  #572 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #572 (line in Coconut source)

                raise TypeError("no FromJSON instance for " + _type_name(tp))  #573 (line in Coconut source)



        if _coconut_match_check_4 is False:  #528 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as:', _coconut_match_args)  #528 (line in Coconut source)




def _is_subclass(origin: T.Any, cls: type) -> bool:  #576 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, cls)  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #576 (line in Coconut source)


def _wrapped(newtype: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #579 (line in Coconut source)
    """The type that a newtype wraps."""  #580 (line in Coconut source)
    return (  #581 (line in Coconut source)
        (next)(  #584 (line in Coconut source)
        (iter)(  #583 (line in Coconut source)
        field_types(newtype, args).values())))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #579 (line in Coconut source)


def _is_data(tp: T.Any) -> bool:  #588 (line in Coconut source)
    """Whether tp is a data type or a union."""  #589 (line in Coconut source)
    _coconut_where_origin_2 = type_parts(tp)[0]  #591 (line in Coconut source)


    return (hasattr)(_coconut_where_origin_2, "_fields") or (isinstance)(_coconut_where_origin_2, type) and bool(_cases(_coconut_where_origin_2))  #590 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #588 (line in Coconut source)


if TYPE_CHECKING:  #594 (line in Coconut source)
    @_coconut_tco  #594 (line in Coconut source)
    def _bounded(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _coconut.typing.Union[int, float, Scientific]]:  #594 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #594 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #594 (line in Coconut source)
else:  #594 (line in Coconut source)
    @_coconut_tco  #594 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _coconut.typing.Union[int, float, Scientific]]'})  #595 (line in Coconut source)
    def _bounded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #594 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #594 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #594 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #594 (line in Coconut source)

        if TYPE_CHECKING:  #594 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #594 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #594 (line in Coconut source)
        if not _coconut_match_check_5:  #597 (line in Coconut source)
            if TYPE_CHECKING:  #597 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #597 (line in Coconut source)
                e = _coconut_sentinel  #597 (line in Coconut source)
            if _coconut_match_args_len == 1:  #597 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[0]  #597 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, Scientific):  #597 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_fields(_coconut_match_temp_104, Scientific, 'Scientific', 2)  # type: _coconut.matched_fields  #597 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #597 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_105[1]  #597 (line in Coconut source)
                        if not _coconut_match_kwargs:  #597 (line in Coconut source)
                            _coconut_match_check_5 = True  #597 (line in Coconut source)
            if _coconut_match_check_5:  #597 (line in Coconut source)
                e = _coconut_match_set_name_e  #597 (line in Coconut source)
                if abs(e) > 1024:  #597 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #597 (line in Coconut source)
                        f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #598 (line in Coconut source)
                else:  #597 (line in Coconut source)
                    _coconut_match_check_5 = False  #597 (line in Coconut source)

        if not _coconut_match_check_5:  #600 (line in Coconut source)
            if TYPE_CHECKING:  #600 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #600 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #600 (line in Coconut source)
                n = _coconut_sentinel  #600 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #600 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #600 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_106  #600 (line in Coconut source)
                if not _coconut_match_kwargs:  #600 (line in Coconut source)
                    _coconut_match_check_5 = True  #600 (line in Coconut source)
            if _coconut_match_check_5:  #600 (line in Coconut source)
                n = _coconut_match_set_name_n  #600 (line in Coconut source)

                return _coconut_tail_call_of(Right)(n)  #600 (line in Coconut source)



        if _coconut_match_check_5 is False:  #594 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounded:', _coconut_match_args)  #594 (line in Coconut source)




@_coconut_tco  #603 (line in Coconut source)
def _parse_integral(n: T.Any) -> Either:  #603 (line in Coconut source)
    if isInteger(n):  #604 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(n))  #604 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"parsing Int failed, unexpected floating number {n}")  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_integral)  #603 (line in Coconut source)


if TYPE_CHECKING:  #607 (line in Coconut source)
    @_coconut_tco  #607 (line in Coconut source)
    def _exact(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _Fraction]:  #607 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #607 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #607 (line in Coconut source)
else:  #607 (line in Coconut source)
    @_coconut_tco  #607 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _Fraction]'})  #608 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #607 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #607 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #607 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #607 (line in Coconut source)

        if TYPE_CHECKING:  #607 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #607 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #607 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #607 (line in Coconut source)
        if not _coconut_match_check_6:  #610 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #610 (line in Coconut source)
            if TYPE_CHECKING:  #610 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #610 (line in Coconut source)
                n = _coconut_sentinel  #610 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #610 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #610 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_107, Scientific):  #610 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_107  #610 (line in Coconut source)
                    if not _coconut_match_kwargs:  #610 (line in Coconut source)
                        _coconut_match_check_6 = True  #610 (line in Coconut source)
            if _coconut_match_check_6:  #610 (line in Coconut source)
                n = _coconut_match_set_name_n  #610 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_Fraction, _bounded(n))  #610 (line in Coconut source)

        if not _coconut_match_check_6:  #611 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #611 (line in Coconut source)
            if TYPE_CHECKING:  #611 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #611 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #611 (line in Coconut source)
                n = _coconut_sentinel  #611 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #611 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #611 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_108  #611 (line in Coconut source)
                if not _coconut_match_kwargs:  #611 (line in Coconut source)
                    _coconut_match_check_6 = True  #611 (line in Coconut source)
            if _coconut_match_check_6:  #611 (line in Coconut source)
                n = _coconut_match_set_name_n  #611 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(str(n)))  #611 (line in Coconut source)



        if _coconut_match_check_6 is False:  #607 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact:', _coconut_match_args)  #607 (line in Coconut source)




@_coconut_tco  #614 (line in Coconut source)
def _parse_int_type(tp: T.Any, v: Value) -> Either:  #614 (line in Coconut source)
    """Natural, or one of the sized integers of Data.Int and Data.Word."""  #615 (line in Coconut source)
    return _coconut_tail_call_of(_parse(int, v).__bind__)(lambda n:  #616 (line in Coconut source)
        (lambda x: (  #617 (line in Coconut source)
            Right(x) if x is not None and int(x) == n  #618 (line in Coconut source)
            else Left(f"parsing {tp.__name__} failed, value is out of range: {n}")))(  #619 (line in Coconut source)
        (safe_call(tp, n)).result_or(None)))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_int_type)  #614 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #624 (line in Coconut source)
    if (__coconut_none_coalesce_2__ := next((r for r in (_parse(a, v) for a in args) if (isinstance)(r, Right)), None)) is None:  #625 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #625 (line in Coconut source)
            f"parsing {_type_name(tp)} failed, no alternative matched {_value_type_name(v)}")  #626 (line in Coconut source)
    return __coconut_none_coalesce_2__  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #624 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #630 (line in Coconut source)
    if "Left" in items:  #632 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"])))  #631 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Right, _at('.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"])))  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #630 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #637 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #638 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping, frozendict)  #639 (line in Coconut source)


if TYPE_CHECKING:  #642 (line in Coconut source)
    @_coconut_tco  #642 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #642 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #642 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #642 (line in Coconut source)
else:  #642 (line in Coconut source)
    @_coconut_tco  #642 (line in Coconut source)
    @_coconut_match_params('1 tp, origin, args, elems', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "elems": 'T.Tuple[Value, ...]', "return": 'Either'})  #643 (line in Coconut source)
    def _parse_array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #642 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #642 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #642 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #642 (line in Coconut source)

        if TYPE_CHECKING:  #642 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #642 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #642 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #642 (line in Coconut source)
        if not _coconut_match_check_7:  #646 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #646 (line in Coconut source)
            if TYPE_CHECKING:  #646 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #646 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #646 (line in Coconut source)
                elem_tp = _coconut_sentinel  #646 (line in Coconut source)
                elems = _coconut_sentinel  #646 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #646 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #646 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_args[2]  #646 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #646 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_109, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_109, _coconut.list) or _coconut.isinstance(_coconut_match_temp_109, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_109) == 2) and (_coconut_match_temp_109[1] == Ellipsis):  #646 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_109[0]  #646 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_110  #646 (line in Coconut source)
                        if not _coconut_match_kwargs:  #646 (line in Coconut source)
                            _coconut_match_check_7 = True  #646 (line in Coconut source)
            if _coconut_match_check_7:  #646 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #646 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #646 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_109, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_109, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_109, _coconut.str_like_types)):  #646 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_array:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #646 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #646 (line in Coconut source)

        if not _coconut_match_check_7:  #647 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #647 (line in Coconut source)
            if TYPE_CHECKING:  #647 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #647 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #647 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #647 (line in Coconut source)
                args = _coconut_sentinel  #647 (line in Coconut source)
                elems = _coconut_sentinel  #647 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #647 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #647 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #647 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #647 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_111  #647 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_112  #647 (line in Coconut source)
                    if not _coconut_match_kwargs:  #647 (line in Coconut source)
                        _coconut_match_check_7 = True  #647 (line in Coconut source)
            if _coconut_match_check_7:  #647 (line in Coconut source)
                args = _coconut_match_set_name_args  #647 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #647 (line in Coconut source)
                if args and len(args) != len(elems):  #647 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #647 (line in Coconut source)
                        f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #648 (line in Coconut source)
                else:  #647 (line in Coconut source)
                    _coconut_match_check_7 = False  #647 (line in Coconut source)

        if not _coconut_match_check_7:  #650 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #650 (line in Coconut source)
            if TYPE_CHECKING:  #650 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #650 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #650 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #650 (line in Coconut source)
                args = _coconut_sentinel  #650 (line in Coconut source)
                elems = _coconut_sentinel  #650 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #650 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #650 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #650 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #650 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_113  #650 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_114  #650 (line in Coconut source)
                    if not _coconut_match_kwargs:  #650 (line in Coconut source)
                        _coconut_match_check_7 = True  #650 (line in Coconut source)
            if _coconut_match_check_7:  #650 (line in Coconut source)
                args = _coconut_match_set_name_args  #650 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #650 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #650 (line in Coconut source)

        if not _coconut_match_check_7:  #651 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #651 (line in Coconut source)
            if TYPE_CHECKING:  #651 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #651 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #651 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #651 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #651 (line in Coconut source)
                origin = _coconut_sentinel  #651 (line in Coconut source)
                args = _coconut_sentinel  #651 (line in Coconut source)
                elems = _coconut_sentinel  #651 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #651 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #651 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #651 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #651 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_115  #651 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_116  #651 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_117  #651 (line in Coconut source)
                if not _coconut_match_kwargs:  #651 (line in Coconut source)
                    _coconut_match_check_7 = True  #651 (line in Coconut source)
            if _coconut_match_check_7:  #651 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #651 (line in Coconut source)
                args = _coconut_match_set_name_args  #651 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #651 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #651 (line in Coconut source)
                    origin if origin in (list, frozenset, set) else list if origin in _SEQUENCES else frozenset,  #652 (line in Coconut source)
                    _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #651 (line in Coconut source)



        if _coconut_match_check_7 is False:  #642 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array:', _coconut_match_args)  #642 (line in Coconut source)




@_coconut_tco  #656 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #656 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at(f"[{i}]", _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #656 (line in Coconut source)


if TYPE_CHECKING:  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    def fromJSONKey(tp: T.Any, key: str) -> Either:  #660 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #660 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #660 (line in Coconut source)
else:  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    @_coconut_match_params('0 tp, key', {"tp": 'T.Any', "key": 'str', "return": 'Either'})  #666 (line in Coconut source)
    def fromJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #660 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #660 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #660 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #660 (line in Coconut source)

        if TYPE_CHECKING:  #660 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #660 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #660 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #660 (line in Coconut source)
        if not _coconut_match_check_8:  #668 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #668 (line in Coconut source)
            if TYPE_CHECKING:  #668 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #668 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #668 (line in Coconut source)
                tp = _coconut_sentinel  #668 (line in Coconut source)
                key = _coconut_sentinel  #668 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #668 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #668 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #668 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_118  #668 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_119  #668 (line in Coconut source)
                if not _coconut_match_kwargs:  #668 (line in Coconut source)
                    _coconut_match_check_8 = True  #668 (line in Coconut source)
            if _coconut_match_check_8:  #668 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #668 (line in Coconut source)
                key = _coconut_match_set_name_key  #668 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__parseJSONKey__"):  #669 (line in Coconut source)

                    return _coconut_tail_call_of(method(type_parts(tp)[0], "__parseJSONKey__"))(key)  #670 (line in Coconut source)
                else:  #669 (line in Coconut source)
                    _coconut_match_check_8 = False  #668 (line in Coconut source)

        if not _coconut_match_check_8:  #671 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #671 (line in Coconut source)
            if TYPE_CHECKING:  #671 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #671 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #671 (line in Coconut source)
                key = _coconut_sentinel  #671 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #671 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #671 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #671 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_120  #671 (line in Coconut source)
                    if not _coconut_match_kwargs:  #671 (line in Coconut source)
                        _coconut_match_check_8 = True  #671 (line in Coconut source)
            if _coconut_match_check_8:  #671 (line in Coconut source)
                key = _coconut_match_set_name_key  #671 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(  #671 (line in Coconut source)
                    key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #672 (line in Coconut source)

        if not _coconut_match_check_8:  #674 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #674 (line in Coconut source)
            if TYPE_CHECKING:  #674 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #674 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #674 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #674 (line in Coconut source)
                tp = _coconut_sentinel  #674 (line in Coconut source)
                key = _coconut_sentinel  #674 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #674 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #674 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #674 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_121  #674 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_122  #674 (line in Coconut source)
                if not _coconut_match_kwargs:  #674 (line in Coconut source)
                    _coconut_match_check_8 = True  #674 (line in Coconut source)
            if _coconut_match_check_8:  #674 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #674 (line in Coconut source)
                key = _coconut_match_set_name_key  #674 (line in Coconut source)
                if (_is_subclass)(tp, int) or tp is float:  #674 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right,  #676 (line in Coconut source)
                        safe_call(tp, key)))  #675 (line in Coconut source)
                        .result_or)(Left(f"parsing {_haskell_names.get(tp, tp.__name__)} failed, could not parse key {key!r}"))  #677 (line in Coconut source)
                else:  #674 (line in Coconut source)
                    _coconut_match_check_8 = False  #674 (line in Coconut source)

        if not _coconut_match_check_8:  #679 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #679 (line in Coconut source)
            if TYPE_CHECKING:  #679 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #679 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #679 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #679 (line in Coconut source)
                tp = _coconut_sentinel  #679 (line in Coconut source)
                key = _coconut_sentinel  #679 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #679 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #679 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #679 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_123  #679 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_124  #679 (line in Coconut source)
                if not _coconut_match_kwargs:  #679 (line in Coconut source)
                    _coconut_match_check_8 = True  #679 (line in Coconut source)
            if _coconut_match_check_8:  #679 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #679 (line in Coconut source)
                key = _coconut_match_set_name_key  #679 (line in Coconut source)
                if (_is_subclass)(type_parts(tp)[0], Wrapper):  #679 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type_parts(tp)[0], fromJSONKey(_wrapped(*type_parts(tp)), key))  #680 (line in Coconut source)
                else:  #679 (line in Coconut source)
                    _coconut_match_check_8 = False  #679 (line in Coconut source)

        if not _coconut_match_check_8:  #682 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #682 (line in Coconut source)
            if TYPE_CHECKING:  #682 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #682 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #682 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #682 (line in Coconut source)
                tp = _coconut_sentinel  #682 (line in Coconut source)
                key = _coconut_sentinel  #682 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #682 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #682 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #682 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_125  #682 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_126  #682 (line in Coconut source)
                if not _coconut_match_kwargs:  #682 (line in Coconut source)
                    _coconut_match_check_8 = True  #682 (line in Coconut source)
            if _coconut_match_check_8:  #682 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #682 (line in Coconut source)
                key = _coconut_match_set_name_key  #682 (line in Coconut source)
                if _is_data(tp):  #682 (line in Coconut source)

                    return _coconut_tail_call_of(_parse)(tp, String(key))  #682 (line in Coconut source)
                else:  #682 (line in Coconut source)
                    _coconut_match_check_8 = False  #682 (line in Coconut source)

        if not _coconut_match_check_8:  #683 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #683 (line in Coconut source)
            if TYPE_CHECKING:  #683 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #683 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #683 (line in Coconut source)
                key = _coconut_sentinel  #683 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #683 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #683 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_127  #683 (line in Coconut source)
                if not _coconut_match_kwargs:  #683 (line in Coconut source)
                    _coconut_match_check_8 = True  #683 (line in Coconut source)
            if _coconut_match_check_8:  #683 (line in Coconut source)
                key = _coconut_match_set_name_key  #683 (line in Coconut source)

                return _coconut_tail_call_of(Right)(key)  #683 (line in Coconut source)



        if _coconut_match_check_8 is False:  #660 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromJSONKey:', _coconut_match_args)  #660 (line in Coconut source)




_haskell_names = {int: "Int", float: "Double"}  #686 (line in Coconut source)


@_coconut_tco  #689 (line in Coconut source)
def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #689 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #694 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #695 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(dict, _sequence(  #690 (line in Coconut source)
        (_at(_key_path(k), (_both)(fromJSONKey(_coconut_where_key_tp_0, k), _parse(_coconut_where_value_tp_0, item)))  #691 (line in Coconut source)
        for k, item in items.items())))  #692 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #689 (line in Coconut source)


@_coconut_tco  #698 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #698 (line in Coconut source)
    if (isinstance)(a, Left):  #699 (line in Coconut source)
        return a  #699 (line in Coconut source)
    if (isinstance)(b, Left):  #699 (line in Coconut source)
        return b  #699 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #698 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def genericParseJSON(opts: Options, tp: T.Any, v: Value) -> Either:  #702 (line in Coconut source)
    """
    genericParseJSON :: (Generic a, GFromJSON (Rep a)) => Options -> Value -> Parser a
    -- parses a data type, or a union, as opts say
    """  #706 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_1 = type_parts(tp)  #712 (line in Coconut source)


    if (hasattr)(_coconut_where_origin_3, "_fields") and not opts.tagSingleConstructors:  #709 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(opts, _coconut_where_origin_3, _coconut_where_args_1, _coconut_where_origin_3, v)  #708 (line in Coconut source)
    return _coconut_tail_call_of(_parse_variant)(opts, _coconut_where_origin_3, _coconut_where_args_1, _cases(_coconut_where_origin_3) or (_coconut_where_origin_3,), v)  #710 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseJSON)  #702 (line in Coconut source)


@_coconut_tco  #715 (line in Coconut source)
def _parse_data(opts: Options, cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any, v: Value) -> Either:  #715 (line in Coconut source)
    """A data type (or a variant of the union owner) from an Object of its fields."""  #716 (line in Coconut source)
    types = field_types(cls, args, owner)  #717 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(types) == 1 and _variant_base(cls) is None:  #718 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, _parse(types[cls._fields[0]], v))  #719 (line in Coconut source)
    if not (isinstance)(v, Object):  #720 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #721 (line in Coconut source)
    unknown = v.items.keys() - {*map(opts.fieldLabelModifier, types), _tag_field(opts.sumEncoding)}  #722 (line in Coconut source)
    if opts.rejectUnknownFields and unknown:  #723 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"parsing {cls.__name__} failed, unknown fields: {sorted(unknown)!r}")  #724 (line in Coconut source)
    fields = (_parse_field(opts, cls, tp, v.items, name) for name, tp in types.items())  #725 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda values: cls(*values), _sequence(fields))  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #715 (line in Coconut source)


def _tag_field(encoding: SumEncoding) -> _coconut.typing.Optional[str]:  #729 (line in Coconut source)
    return encoding.tagFieldName if (isinstance)(encoding, TaggedObject) else None  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_field)  #729 (line in Coconut source)


@_coconut_tco  #732 (line in Coconut source)
def _parse_field(opts: Options, cls: T.Any, tp: T.Any, items: T.Mapping[str, Value], name: str) -> Either:  #732 (line in Coconut source)
    """The field called name (of type tp) of a cls, from the items of an Object."""  #733 (line in Coconut source)
    label = opts.fieldLabelModifier(name)  #734 (line in Coconut source)
    if label in items:  #735 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(label), _parse(tp, items[label]))  #736 (line in Coconut source)
    if name in cls._field_defaults:  #737 (line in Coconut source)
        return _coconut_tail_call_of(Right)(cls._field_defaults[name])  #738 (line in Coconut source)
    if opts.allowOmittedFields and _is_optional(tp):  #739 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(Just[T.Any], omittedField(tp)).x)  #740 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'parsing {cls.__name__} failed, key "{label}" not found')  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #732 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def omittedField(tp: T.Any) -> Maybe:  #744 (line in Coconut source)
    """
    omittedField :: FromJSON a => Maybe a
    -- what a missing field of type tp is, if it can be missing
    """  #748 (line in Coconut source)
    if not _is_optional(tp):  #749 (line in Coconut source)
        return nothing  #749 (line in Coconut source)
    return _coconut_tail_call_of(Just)(nothing if type_parts(tp)[0] in (Maybe, Just) else None)  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omittedField)  #744 (line in Coconut source)


@_coconut_tco  #752 (line in Coconut source)
def _parse_variant(  #752 (line in Coconut source)
    opts: Options, base: T.Any, args: T.Tuple[T.Any, ...], classes: T.Tuple[T.Any, ...], v: Value  #753 (line in Coconut source)
    ) -> Either:  #754 (line in Coconut source)
    """A union, by the name of its variant, however opts say that's written."""  #755 (line in Coconut source)
    variants = {opts.constructorTagModifier(cls.__name__): cls for cls in classes}  #756 (line in Coconut source)
    if opts.allNullaryToStringTag and _all_nullary(base) and (isinstance)(v, String) and v.text in variants:  #757 (line in Coconut source)
        return _coconut_tail_call_of(Right)(variants[v.text]())  #758 (line in Coconut source)
    if (isinstance)(opts.sumEncoding, UntaggedValue):  #759 (line in Coconut source)
        return _coconut_tail_call_of(_parse_untagged)(opts, base, args, variants, v)  #760 (line in Coconut source)
    _coconut_case_match_to_4 = _untag(opts.sumEncoding, v)  #761 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #762 (line in Coconut source)
    if TYPE_CHECKING:  #762 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #762 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #762 (line in Coconut source)
        name = _coconut_sentinel  #762 (line in Coconut source)
        contents = _coconut_sentinel  #762 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #762 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_4[0]  #762 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_case_match_to_4[1]  #762 (line in Coconut source)
        _coconut_case_match_check_4 = True  #762 (line in Coconut source)
    if _coconut_case_match_check_4:  #762 (line in Coconut source)
        name = _coconut_match_set_name_name  #762 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #762 (line in Coconut source)
    if _coconut_case_match_check_4 and not (name in variants):  #762 (line in Coconut source)
        _coconut_case_match_check_4 = False  #762 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #762 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (name, contents) if name in variants:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #762 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #762 (line in Coconut source)
        if TYPE_CHECKING:  #762 (line in Coconut source)
            assert name in variants  #762 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(  #763 (line in Coconut source)
            opts, variants[name], args, base, contents if variants[name]._fields else emptyObject)  #764 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #766 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"parsing {base.__name__} failed, expected one of the tags {sorted(variants)!r}")  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #752 (line in Coconut source)


if TYPE_CHECKING:  #770 (line in Coconut source)
    def _untag(encoding: SumEncoding, v: Value) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]:  #770 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #770 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #770 (line in Coconut source)
else:  #770 (line in Coconut source)
    @_coconut_match_params('2 encoding, v', {"encoding": 'SumEncoding', "v": 'Value', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]'})  #770 (line in Coconut source)
    def _untag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #770 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #770 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #770 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #770 (line in Coconut source)

        if TYPE_CHECKING:  #770 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #770 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #770 (line in Coconut source)
        if not _coconut_match_check_9:  #773 (line in Coconut source)
            if TYPE_CHECKING:  #773 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_sentinel  #773 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #773 (line in Coconut source)
                tag = _coconut_sentinel  #773 (line in Coconut source)
                items = _coconut_sentinel  #773 (line in Coconut source)
            if _coconut_match_args_len == 2:  #773 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0]  #773 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[1]  #773 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_128, TaggedObject)) and (_coconut.isinstance(_coconut_match_temp_129, Object)):  #773 (line in Coconut source)
                    _coconut_match_temp_130 = _coconut_match_temp_128 if _coconut_type(_coconut_match_temp_128) is TaggedObject and _coconut.len(_coconut_match_temp_128) == 2 else _coconut_match_data_fields(_coconut_match_temp_128, TaggedObject, 'TaggedObject', 2)  #773 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_temp_129 if _coconut_type(_coconut_match_temp_129) is Object and _coconut.len(_coconut_match_temp_129) == 1 else _coconut_match_data_fields(_coconut_match_temp_129, Object, 'Object', 1)  #773 (line in Coconut source)
                    if (_coconut_match_temp_130 is not None) and (_coconut_match_temp_131 is not None):  #773 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_130[0]  #773 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_131[0]  #773 (line in Coconut source)
                        if not _coconut_match_kwargs:  #773 (line in Coconut source)
                            _coconut_match_check_9 = True  #773 (line in Coconut source)
            if _coconut_match_check_9:  #773 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #773 (line in Coconut source)
                items = _coconut_match_set_name_items  #773 (line in Coconut source)
                if tag in items and (isinstance)(items[tag], String):  #773 (line in Coconut source)

                    return (items[tag].text, Object(items))  #774 (line in Coconut source)
                else:  #773 (line in Coconut source)
                    _coconut_match_check_9 = False  #773 (line in Coconut source)

        if not _coconut_match_check_9:  #775 (line in Coconut source)
            if TYPE_CHECKING:  #775 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #775 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #775 (line in Coconut source)
                items = _coconut_sentinel  #775 (line in Coconut source)
            if _coconut_match_args_len == 2:  #775 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0]  #775 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[1]  #775 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_132, ObjectWithSingleField)) and (_coconut.isinstance(_coconut_match_temp_133, Object)):  #775 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_match_temp_132 if _coconut_type(_coconut_match_temp_132) is ObjectWithSingleField and _coconut.len(_coconut_match_temp_132) == 0 else _coconut_match_data_fields(_coconut_match_temp_132, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #775 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_temp_133 if _coconut_type(_coconut_match_temp_133) is Object and _coconut.len(_coconut_match_temp_133) == 1 else _coconut_match_data_fields(_coconut_match_temp_133, Object, 'Object', 1)  #775 (line in Coconut source)
                    if (_coconut_match_temp_134 is not None) and (_coconut_match_temp_135 is not None):  #775 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_135[0]  #775 (line in Coconut source)
                        if not _coconut_match_kwargs:  #775 (line in Coconut source)
                            _coconut_match_check_9 = True  #775 (line in Coconut source)
            if _coconut_match_check_9:  #775 (line in Coconut source)
                items = _coconut_match_set_name_items  #775 (line in Coconut source)
                if len(items) == 1:  #775 (line in Coconut source)

                    return tuple(items.items())[0]  #775 (line in Coconut source)
                else:  #775 (line in Coconut source)
                    _coconut_match_check_9 = False  #775 (line in Coconut source)

        if not _coconut_match_check_9:  #776 (line in Coconut source)
            if TYPE_CHECKING:  #776 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #776 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #776 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_sentinel  #776 (line in Coconut source)
                name = _coconut_sentinel  #776 (line in Coconut source)
                contents = _coconut_sentinel  #776 (line in Coconut source)
            if _coconut_match_args_len == 2:  #776 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0]  #776 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[1]  #776 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_136, TwoElemArray)) and (_coconut.isinstance(_coconut_match_temp_137, Array)):  #776 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_temp_136 if _coconut_type(_coconut_match_temp_136) is TwoElemArray and _coconut.len(_coconut_match_temp_136) == 0 else _coconut_match_data_fields(_coconut_match_temp_136, TwoElemArray, 'TwoElemArray', 0)  #776 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_temp_137 if _coconut_type(_coconut_match_temp_137) is Array and _coconut.len(_coconut_match_temp_137) == 1 else _coconut_match_data_fields(_coconut_match_temp_137, Array, 'Array', 1)  #776 (line in Coconut source)
                    if (_coconut_match_temp_138 is not None) and (_coconut_match_temp_139 is not None):  #776 (line in Coconut source)
                        _coconut_match_temp_140 = _coconut_match_temp_139[0]  #776 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_140, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_140, _coconut.list) or _coconut.isinstance(_coconut_match_temp_140, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_140) == 2):  #776 (line in Coconut source)
                            _coconut_match_temp_141 = _coconut_match_temp_140[0]  #776 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_140[1]  #776 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_141, String):  #776 (line in Coconut source)
                                _coconut_match_temp_142 = _coconut_match_temp_141 if _coconut_type(_coconut_match_temp_141) is String and _coconut.len(_coconut_match_temp_141) == 1 else _coconut_match_data_fields(_coconut_match_temp_141, String, 'String', 1)  #776 (line in Coconut source)
                                if _coconut_match_temp_142 is not None:  #776 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_142[0]  #776 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #776 (line in Coconut source)
                                        _coconut_match_check_9 = True  #776 (line in Coconut source)
            if _coconut_match_check_9:  #776 (line in Coconut source)
                name = _coconut_match_set_name_name  #776 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #776 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_140, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_140, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_140, _coconut.str_like_types)):  #776 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _untag:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #776 (line in Coconut source)

                return (name, contents)  #776 (line in Coconut source)

        if not _coconut_match_check_9:  #777 (line in Coconut source)
            if TYPE_CHECKING:  #777 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #777 (line in Coconut source)
            if _coconut_match_args_len == 2:  #777 (line in Coconut source)
                if not _coconut_match_kwargs:  #777 (line in Coconut source)
                    _coconut_match_check_9 = True  #777 (line in Coconut source)
            if _coconut_match_check_9:  #777 (line in Coconut source)

                return None  #777 (line in Coconut source)



        if _coconut_match_check_9 is False:  #770 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _untag:', _coconut_match_args)  #770 (line in Coconut source)




@_coconut_tco  #780 (line in Coconut source)
def _parse_untagged(  #780 (line in Coconut source)
    opts: Options, base: T.Any, args: T.Tuple[T.Any, ...], variants: T.Mapping[str, T.Any], v: Value  #781 (line in Coconut source)
    ) -> Either:  #782 (line in Coconut source)
    """The first variant that v can be."""  #783 (line in Coconut source)
    _coconut_where_results_0 = (  #785 (line in Coconut source)
        _parse_data(opts, cls, args, base, v) if cls._fields  #786 (line in Coconut source)
        else Right(cls()) if v == String(name) else Left(name)  #787 (line in Coconut source)
        for name, cls in variants.items())  #788 (line in Coconut source)
    _coconut_where_successes_0 = (result for result in _coconut_where_results_0 if (isinstance)(result, Right))  #790 (line in Coconut source)


    if (__coconut_none_coalesce_3__ := next(_coconut_where_successes_0, None)) is None:  #784 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"parsing {base.__name__} failed, no variant matched {_value_type_name(v)}")  #784 (line in Coconut source)
    return __coconut_none_coalesce_3__  #784 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_untagged)  #780 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #796 (line in Coconut source)
class _Deriver(T.Protocol):  #793 (line in Coconut source)
    """A decorator that returns the type it's given."""  #794 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_0, /) -> _coconut_typevar_A_0:  #796 (line in Coconut source)
        ...  #796 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #796 (line in Coconut source)

def deriveJSON(opts: Options) -> _Deriver:  #799 (line in Coconut source)
    """
    deriveJSON :: Options -> Name -> Q [Dec]
    -- (from Data.Aeson.TH) a decorator for a data type, or a function to
    --  call on a union, that makes it convert to and from JSON as opts say:
    --      instance ToJSON a where toJSON = genericToJSON opts
    --      instance FromJSON a where parseJSON = genericParseJSON opts
    """  #806 (line in Coconut source)
    return _coconut_partial(_derive_json, opts)  #807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveJSON)  #799 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #810 (line in Coconut source)

def _derive_json(opts: Options, tp: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #810 (line in Coconut source)
    @instance(tp)  #811 (line in Coconut source)
    class _Derived():  #812 (line in Coconut source)
        @_coconut_tco  #813 (line in Coconut source)
        def __toJSON__(self) -> Value:  #813 (line in Coconut source)
            return _coconut_tail_call_of(genericToJSON)(opts, self)  #813 (line in Coconut source)


        @classmethod  #815 (line in Coconut source)
        @_coconut_tco  #816 (line in Coconut source)
        def __parseJSON__(cls, v: Value, *args: T.Any) -> Either:  #816 (line in Coconut source)
            return _coconut_tail_call_of(genericParseJSON)(opts, T.cast(T.Any, cls)[args] if args else cls, v)  #817 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Value": lambda: Value, "T": lambda: T, "Either": lambda: Either})  #817 (line in Coconut source)

    return tp  #819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_json)  #810 (line in Coconut source)


@_coconut_tco  #822 (line in Coconut source)
def fromJSON(tp: T.Any, v: Value) -> Result:  #822 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #825 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #822 (line in Coconut source)


@_coconut_tco  #829 (line in Coconut source)
def parseJSON(tp: T.Any, v: Value) -> Either:  #829 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #833 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #834 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #829 (line in Coconut source)


@_coconut_tco  #837 (line in Coconut source)
def _float_or_exact(s: str) -> _coconut.typing.Union[float, Scientific]:  #837 (line in Coconut source)
    """The number that s is, as a float if that has the same digits."""  #838 (line in Coconut source)
    near = float(s)  #839 (line in Coconut source)
# (every number of up to 15 digits does)
    if len(s) <= 16 and 1e-300 < abs(near) < 1e300:  #841 (line in Coconut source)
        return near  #842 (line in Coconut source)
    exact = T.cast(Just[Scientific], _from_text(s)).x  #843 (line in Coconut source)
    if near == 0 and not exact:  #844 (line in Coconut source)
        return near  #844 (line in Coconut source)
    return _coconut_tail_call_of(_simplest)(exact)  #844 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_or_exact)  #837 (line in Coconut source)


@_coconut_tco  #847 (line in Coconut source)
def _loads(s: _coconut.typing.Union[bytes, str]) -> Either[str, Value]:  #847 (line in Coconut source)
    """The Value for some JSON, or what's wrong with it."""  #848 (line in Coconut source)
    try:  #849 (line in Coconut source)
        plain = _json.loads(s, parse_constant=_no_constant, parse_float=_float_or_exact)  #850 (line in Coconut source)
    except ValueError as err:  #851 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #852 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_from_plain(plain))  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loads)  #847 (line in Coconut source)


def _no_constant(name: str) -> T.NoReturn:  #856 (line in Coconut source)
    raise ValueError(f"{name} isn't JSON")  #857 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_constant)  #856 (line in Coconut source)


@_coconut_tco  #860 (line in Coconut source)
def eitherDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Either:  #860 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #863 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_loads(s).__bind__(_coconut_partial(_parse, tp)))  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #860 (line in Coconut source)


@_coconut_tco  #867 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #867 (line in Coconut source)
# aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #869 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #869 (line in Coconut source)
    return result  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #867 (line in Coconut source)


@_coconut_tco  #872 (line in Coconut source)
def decode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Maybe:  #872 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #875 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #876 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #872 (line in Coconut source)


decodeStrict = decode  #879 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #880 (line in Coconut source)
decodeStrictText = decode  #881 (line in Coconut source)
eitherDecodeStrictText = eitherDecode  #882 (line in Coconut source)
# (the versions with a prime parse eagerly, as these always do)
decode_ = decode  #884 (line in Coconut source)
eitherDecode_ = eitherDecode  #885 (line in Coconut source)
decodeStrict_ = decode  #886 (line in Coconut source)
eitherDecodeStrict_ = eitherDecode  #887 (line in Coconut source)


class AesonException(Exception):  #890 (line in Coconut source)
    """
    newtype AesonException = AesonException String
    -- what throwDecode throws
    """  #894 (line in Coconut source)


@_coconut_tco  #897 (line in Coconut source)
def throwDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> T.Any:  #897 (line in Coconut source)
    """
    throwDecode :: (FromJSON a, MonadThrow m) => ByteString -> m a
    """  #900 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: pure(r.x) if (isinstance)(r, Right) else throwM(AesonException(r.x)))))(eitherDecode(tp, s))  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwDecode)  #897 (line in Coconut source)


throwDecodeStrict = throwDecode  #904 (line in Coconut source)
throwDecodeStrictText = throwDecode  #905 (line in Coconut source)


@_coconut_tco  #908 (line in Coconut source)
def encodeFile(path: str, x: T.Any) -> IO[Unit]:  #908 (line in Coconut source)
    """
    encodeFile :: ToJSON a => FilePath -> a -> IO ()
    """  #911 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, encode(x)))  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #908 (line in Coconut source)


def _write_file(path: str, contents: bytes) -> Unit:  #915 (line in Coconut source)
    with open(path, "wb") as handle:  #916 (line in Coconut source)
        handle.write(contents)  #917 (line in Coconut source)
    return ()  #918 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #915 (line in Coconut source)


def _read_file(path: str) -> bytes:  #921 (line in Coconut source)
    with open(path, "rb") as handle:  #922 (line in Coconut source)
        return handle.read()  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #921 (line in Coconut source)


@_coconut_tco  #926 (line in Coconut source)
def decodeFileStrict(tp: T.Any, path: str) -> IO[Maybe]:  #926 (line in Coconut source)
    """
    decodeFileStrict :: FromJSON a => FilePath -> IO (Maybe a)
    """  #929 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: decode(tp, _read_file(path)))  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileStrict)  #926 (line in Coconut source)


@_coconut_tco  #933 (line in Coconut source)
def eitherDecodeFileStrict(tp: T.Any, path: str) -> IO[Either]:  #933 (line in Coconut source)
    """
    eitherDecodeFileStrict :: FromJSON a => FilePath -> IO (Either String a)
    """  #936 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: eitherDecode(tp, _read_file(path)))  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecodeFileStrict)  #933 (line in Coconut source)


decodeFileStrict_ = decodeFileStrict  #940 (line in Coconut source)
eitherDecodeFileStrict_ = eitherDecodeFileStrict  #941 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #947 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #947 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #950 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #947 (line in Coconut source)


@_coconut_tco  #954 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #954 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #957 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #958 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #954 (line in Coconut source)


@_coconut_tco  #961 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #961 (line in Coconut source)
    if (isinstance)(v, kind):  #962 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #962 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #962 (line in Coconut source)
        f"parsing {name} failed, expected {kind.__name__}, but encountered {_value_type_name(v)}")  #963 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #961 (line in Coconut source)


@_coconut_tco  #967 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #967 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #970 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #971 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #967 (line in Coconut source)


@_coconut_tco  #974 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #974 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #977 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #978 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #974 (line in Coconut source)


@_coconut_tco  #981 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #981 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #984 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #981 (line in Coconut source)


@_coconut_tco  #988 (line in Coconut source)
def withScientific(name: str, func: _coconut.typing.Callable[[_coconut.typing.Union[int, float, Scientific]], Either], v: Value) -> Either:  #988 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #991 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #992 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #988 (line in Coconut source)


@_coconut_tco  #995 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #995 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #998 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #999 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #995 (line in Coconut source)


@_coconut_tco  #1002 (line in Coconut source)
def withEmbeddedJSON(name: str, func: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1002 (line in Coconut source)
    """
    withEmbeddedJSON :: String -> (Value -> Parser a) -> Value -> Parser a
    -- for a String that itself holds JSON
    """  #1006 (line in Coconut source)
    return _coconut_tail_call_of(withText)(name, lambda s: _loads(s).__bind__(func), v)  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEmbeddedJSON)  #1002 (line in Coconut source)


@_coconut_tco  #1010 (line in Coconut source)
def typeMismatch(expected: str, v: Value) -> Either:  #1010 (line in Coconut source)
    """
    typeMismatch :: String -> Value -> Parser a
    -- fails, saying what kind of JSON value was expected instead of v
    """  #1014 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"expected {expected}, but encountered {_value_type_name(v)}")  #1015 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeMismatch)  #1010 (line in Coconut source)


@_coconut_tco  #1018 (line in Coconut source)
def unexpected(v: Value) -> Either:  #1018 (line in Coconut source)
    """
    unexpected :: Value -> Parser a
    """  #1021 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"unexpected {_value_type_name(v)}")  #1022 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #1018 (line in Coconut source)


@_coconut_tco  #1025 (line in Coconut source)
def parseFail(msg: str) -> Either:  #1025 (line in Coconut source)
    """
    parseFail :: String -> Parser a
    """  #1028 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #1029 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFail)  #1025 (line in Coconut source)


@_coconut_tco  #1032 (line in Coconut source)
def modifyFailure(func: _coconut.typing.Callable[[str], str], parser: Either) -> Either:  #1032 (line in Coconut source)
    """
    modifyFailure :: (String -> String) -> Parser a -> Parser a
    -- changes the message of a failure (but not where it happened)
    """  #1036 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_msg_0 = _split_path(parser.x) if (isinstance)(parser, Left) else ("", "")  #1038 (line in Coconut source)


    if (isinstance)(parser, Left):  #1037 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_path_0 + (": " if _coconut_where_path_0 else "") + func(_coconut_where_msg_0))  #1037 (line in Coconut source)
    return parser  #1037 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyFailure)  #1032 (line in Coconut source)


def _split_path(msg: str) -> (_coconut.typing.Tuple[str, str]):  #1041 (line in Coconut source)
    """Where a failure happened, and its message."""  #1042 (line in Coconut source)
    _coconut_where_found_0 = _re.match(r"((?:\.\w+|\[\d+\]|\['.*?'\])+): (.*)", msg, _re.DOTALL)  #1044 (line in Coconut source)


    return (_coconut_where_found_0.group(1), _coconut_where_found_0.group(2)) if _coconut_where_found_0 else ("", msg)  #1043 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path)  #1041 (line in Coconut source)


@_coconut_tco  #1047 (line in Coconut source)
def prependFailure(prefix: str, parser: Either) -> Either:  #1047 (line in Coconut source)
    """
    prependFailure :: String -> Parser a -> Parser a
    """  #1050 (line in Coconut source)
    return _coconut_tail_call_of(modifyFailure)((_coconut_left_section(_coconut.operator.add, prefix)), parser)  #1051 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependFailure)  #1047 (line in Coconut source)


@_coconut_tco  #1054 (line in Coconut source)
def withPath(parser: Either, elem: JSONPathElement) -> Either:  #1054 (line in Coconut source)
    """
    (<?>) :: Parser a -> JSONPathElement -> Parser a
    -- adds where in a value parser was parsing to its error message
    """  #1058 (line in Coconut source)
    return _coconut_tail_call_of(_at)(_element_path(elem), parser)  #1059 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPath)  #1054 (line in Coconut source)


_coconut_op_U3c_U3f_U3e = withPath  #1063 (line in Coconut source)


@_coconut_tco  #1066 (line in Coconut source)
def explicitParseField(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1066 (line in Coconut source)
    """
    explicitParseField :: (Value -> Parser a) -> Object -> Key -> Parser a
    -- the key's value, parsed with parser
    """  #1070 (line in Coconut source)
    if key in obj:  #1071 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(key), parser(obj[key]))  #1071 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'key "{key}" not found')  #1071 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseField)  #1066 (line in Coconut source)


@_coconut_tco  #1074 (line in Coconut source)
def explicitParseFieldMaybe(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1074 (line in Coconut source)
    """
    explicitParseFieldMaybe :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1078 (line in Coconut source)
    if (isinstance)(obj.get(key), Null):  #1079 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #1079 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(parser, obj, key)  #1079 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe)  #1074 (line in Coconut source)


@_coconut_tco  #1082 (line in Coconut source)
def explicitParseFieldMaybe_(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1082 (line in Coconut source)
    """
    explicitParseFieldMaybe' :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing
    """  #1086 (line in Coconut source)
    if key in obj:  #1087 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Just, explicitParseField(parser, obj, key))  #1087 (line in Coconut source)
    return _coconut_tail_call_of(Right)(nothing)  #1087 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe_)  #1082 (line in Coconut source)


@_coconut_tco  #1090 (line in Coconut source)
def field(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #1090 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #1094 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseField)(_coconut_partial(_parse, tp), obj, key)  #1095 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #1090 (line in Coconut source)


@_coconut_tco  #1098 (line in Coconut source)
def fieldMaybe(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #1098 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1102 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe)(_coconut_partial(_parse, tp), obj, key)  #1103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #1098 (line in Coconut source)


@_coconut_tco  #1106 (line in Coconut source)
def fieldMaybe_(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #1106 (line in Coconut source)
    """
    (.:!) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing (a null has to parse as a tp)
    """  #1110 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(_coconut_partial(_parse, tp), obj, key)  #1111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe_)  #1106 (line in Coconut source)


@_coconut_tco  #1114 (line in Coconut source)
def fieldOmit(obj: T.Mapping[str, Value], key: str, tp: T.Any) -> Either:  #1114 (line in Coconut source)
    """
    (.:?=) :: FromJSON a => Object -> Key -> Parser a
    -- the omittedField of tp if the key is missing or null
    """  #1118 (line in Coconut source)
    _coconut_case_match_to_5 = omittedField(tp)  #1119 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1120 (line in Coconut source)
    if TYPE_CHECKING:  #1120 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1120 (line in Coconut source)
        _coconut_match_set_name_default = _coconut_sentinel  #1120 (line in Coconut source)
        default = _coconut_sentinel  #1120 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #1120 (line in Coconut source)
        _coconut_match_temp_143 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut.matched_fields  #1120 (line in Coconut source)
        if _coconut_match_temp_143 is not None:  #1120 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_143[0]  #1120 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1120 (line in Coconut source)
    if _coconut_case_match_check_5:  #1120 (line in Coconut source)
        default = _coconut_match_set_name_default  #1120 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1120 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, fieldMaybe(obj, key, tp))  #1120 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1121 (line in Coconut source)
        if TYPE_CHECKING:  #1121 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1121 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1121 (line in Coconut source)
            _coconut_match_temp_144 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut.matched_fields  #1121 (line in Coconut source)
            if _coconut_match_temp_144 is not None:  #1121 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1121 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1121 (line in Coconut source)
            return _coconut_tail_call_of(field)(obj, key, tp)  #1121 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1119 (line in Coconut source)
        if TYPE_CHECKING:  #1119 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1119 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1119 (line in Coconut source)
                _coconut.match_already_handled()  #1119 (line in Coconut source)
            else:  #1119 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1119 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1119 (line in Coconut source)

    raise _coconut_MatchError('match omittedField(tp):', _coconut_case_match_to_5)  #1119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldOmit)  #1114 (line in Coconut source)


parseField = field  #1124 (line in Coconut source)
parseFieldMaybe = fieldMaybe  #1125 (line in Coconut source)
parseFieldMaybe_ = fieldMaybe_  #1126 (line in Coconut source)
parseFieldOmit = fieldOmit  #1127 (line in Coconut source)


@_coconut_tco  #1130 (line in Coconut source)
def parseIndexedJSON(parser: _coconut.typing.Callable[[Value], Either], i: int, v: Value) -> Either:  #1130 (line in Coconut source)
    """
    parseIndexedJSON :: (Value -> Parser a) -> Int -> Value -> Parser a
    -- parses an element of an Array, adding its index to an error
    """  #1134 (line in Coconut source)
    return _coconut_tail_call_of(_at)(f"[{i}]", parser(v))  #1135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIndexedJSON)  #1130 (line in Coconut source)


@_coconut_tco  #1138 (line in Coconut source)
def listParser(parser: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1138 (line in Coconut source)
    """
    listParser :: (Value -> Parser a) -> Value -> Parser [a]
    """  #1141 (line in Coconut source)
    return _coconut_tail_call_of(withArray)("[]", lambda xs: _sequence((parseIndexedJSON(parser, i, x) for i, x in enumerate(xs))), v)  #1142 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(listParser)  #1138 (line in Coconut source)


@_coconut_tco  #1148 (line in Coconut source)
def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #1148 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #1152 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #1153 (line in Coconut source)


# Instances for the prelude's own types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #1148 (line in Coconut source)


@_coconut_tco  #1159 (line in Coconut source)
def _parse_text(name: str, parser: _coconut.typing.Callable[[str], Maybe[T.Any]], text: str) -> Either:  #1159 (line in Coconut source)
    _coconut_case_match_to_6 = parser(text)  #1160 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1161 (line in Coconut source)
    if TYPE_CHECKING:  #1161 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1161 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1161 (line in Coconut source)
        x = _coconut_sentinel  #1161 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Just):  #1161 (line in Coconut source)
        _coconut_match_temp_145 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut.matched_fields  #1161 (line in Coconut source)
        if _coconut_match_temp_145 is not None:  #1161 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_145[0]  #1161 (line in Coconut source)
            _coconut_case_match_check_6 = True  #1161 (line in Coconut source)
    if _coconut_case_match_check_6:  #1161 (line in Coconut source)
        x = _coconut_match_set_name_x  #1161 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1161 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #1161 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1162 (line in Coconut source)
        if TYPE_CHECKING:  #1162 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1162 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Nothing):  #1162 (line in Coconut source)
            _coconut_match_temp_146 = _coconut_match_fields(_coconut_case_match_to_6, Nothing, 'Nothing', 0)  # type: _coconut.matched_fields  #1162 (line in Coconut source)
            if _coconut_match_temp_146 is not None:  #1162 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1162 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1162 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"could not parse {name}: {text!r}")  #1162 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #1160 (line in Coconut source)
        if TYPE_CHECKING:  #1160 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1160 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1160 (line in Coconut source)
                _coconut.match_already_handled()  #1160 (line in Coconut source)
            else:  #1160 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #1160 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1160 (line in Coconut source)

    raise _coconut_MatchError('match parser(text):', _coconut_case_match_to_6)  #1160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_text)  #1159 (line in Coconut source)


@_coconut_tco  #1165 (line in Coconut source)
def _parse_iso(tp: T.Any, text: str) -> Maybe[T.Any]:  #1165 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(iso8601ParseM(tp, text), nothing)  #1165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_iso)  #1165 (line in Coconut source)


@instance(Day, TimeOfDay, LocalTime, Month, CalendarDiffDays, CalendarDiffTime)  #1168 (line in Coconut source)
class _ISO8601JSON():  #1169 (line in Coconut source)
    """The types that are written in their ISO 8601 formats."""  #1170 (line in Coconut source)

    @_coconut_tco  #1172 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1172 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1172 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1174 (line in Coconut source)
        return String(iso8601Show(self))  #1174 (line in Coconut source)


    @classmethod  #1176 (line in Coconut source)
    @_coconut_tco  #1177 (line in Coconut source)
    def __parseJSONKey__(cls, text: str) -> Either:  #1177 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(cls.__name__, _coconut_partial(_parse_iso, cls), text)  #1177 (line in Coconut source)


    @classmethod  #1179 (line in Coconut source)
    @_coconut_tco  #1180 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1180 (line in Coconut source)
        return _coconut_tail_call_of(withText)(cls.__name__, _coconut_partial(fromJSONKey, cls), v)  #1180 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1180 (line in Coconut source)

@_coconut_tco  #1183 (line in Coconut source)
def _parse_zoned(text: str) -> Maybe[ZonedTime]:  #1183 (line in Coconut source)
    """A time with an offset, which can be Z, and with a space for the T."""  #1184 (line in Coconut source)
    return _coconut_tail_call_of(_parse_iso)(ZonedTime, _re.sub("Z$", "+00:00", text.replace(" ", "T", 1)))  #1185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_zoned)  #1183 (line in Coconut source)


@instance(ZonedTime)  #1188 (line in Coconut source)
class _ZonedTimeJSON():  #1189 (line in Coconut source)
    @_coconut_tco  #1190 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1190 (line in Coconut source)
        return _coconut_tail_call_of((_re.sub))(r"\+00:00$", "Z", iso8601Show(self))  #1190 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1192 (line in Coconut source)
        return String(_ZonedTimeJSON.__toJSONKey__(self))  #1192 (line in Coconut source)


    @staticmethod  #1194 (line in Coconut source)
    @_coconut_tco  #1195 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1195 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("ZonedTime", _parse_zoned, text)  #1195 (line in Coconut source)


    @staticmethod  #1197 (line in Coconut source)
    @_coconut_tco  #1198 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1198 (line in Coconut source)
        return _coconut_tail_call_of(withText)("ZonedTime", _coconut_partial(fromJSONKey, ZonedTime), v)  #1198 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1198 (line in Coconut source)

@instance(UTCTime)  #1201 (line in Coconut source)
class _UTCTimeJSON():  #1202 (line in Coconut source)
    @_coconut_tco  #1203 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1203 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1203 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1205 (line in Coconut source)
        return String(iso8601Show(self))  #1205 (line in Coconut source)


    @staticmethod  #1207 (line in Coconut source)
    @_coconut_tco  #1208 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1208 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("UTCTime", lambda s: (fmap)(zonedTimeToUTC, _parse_zoned(s)), text)  #1209 (line in Coconut source)


    @staticmethod  #1211 (line in Coconut source)
    @_coconut_tco  #1212 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1212 (line in Coconut source)
        return _coconut_tail_call_of(withText)("UTCTime", _coconut_partial(fromJSONKey, UTCTime), v)  #1212 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1212 (line in Coconut source)

def _number(x: _Fraction) -> Value:  #1215 (line in Coconut source)
    """The Number for x, or the nearest one to it if its digits never end."""  #1216 (line in Coconut source)
    return Number(x.numerator if x.denominator == 1 else maybe(float(x), _simplest, _terminating(x)))  #1217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #1215 (line in Coconut source)


@instance(Scientific)  #1220 (line in Coconut source)
class _ScientificJSON():  #1221 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1222 (line in Coconut source)
        return str(self)  #1222 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1224 (line in Coconut source)
        return Number(_plainest(T.cast(Scientific, self)))  #1224 (line in Coconut source)


    @staticmethod  #1226 (line in Coconut source)
    @_coconut_tco  #1227 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1227 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("Scientific", _from_text, text)  #1227 (line in Coconut source)


    @staticmethod  #1229 (line in Coconut source)
    @_coconut_tco  #1230 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1230 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)("Scientific", _coconut_base_compose(_as_scientific, (Right, 0, False)), v)  #1230 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1230 (line in Coconut source)

@instance(DiffTime, NominalDiffTime)  #1233 (line in Coconut source)
class _DiffTimeJSON():  #1234 (line in Coconut source)
    """Lengths of time, as numbers of seconds."""  #1235 (line in Coconut source)

    @_coconut_tco  #1237 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1237 (line in Coconut source)
        return _coconut_tail_call_of(_number)(T.cast(DiffTime, self).seconds())  #1237 (line in Coconut source)


    @classmethod  #1239 (line in Coconut source)
    @_coconut_tco  #1240 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1240 (line in Coconut source)
        _coconut_where_to_diff_time_0: T.Any = secondsToDiffTime if (issubclass)(cls, DiffTime) else secondsToNominalDiffTime  #1242 (line in Coconut source)


        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, _coconut_where_to_diff_time_0), 0, False)), v)  #1241 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1240 (line in Coconut source)

deriveJSON(defaultOptions._replace(constructorTagModifier=((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))))(DayOfWeek)  #1245 (line in Coconut source)


@instance(Fixed)  #1248 (line in Coconut source)
class _FixedJSON():  #1249 (line in Coconut source)
    @_coconut_tco  #1250 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1250 (line in Coconut source)
        return _coconut_tail_call_of(_number)(_Fraction(T.cast(Fixed, self)))  #1250 (line in Coconut source)


    @classmethod  #1252 (line in Coconut source)
    @_coconut_tco  #1253 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1253 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, cls), 0, False)), v)  #1253 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1253 (line in Coconut source)

@instance(_Fraction)  #1256 (line in Coconut source)
class _RatioJSON():  #1257 (line in Coconut source)
    @_coconut_tco  #1258 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1258 (line in Coconut source)
        return _coconut_tail_call_of(object)(numerator=T.cast(_Fraction, self).numerator, denominator=T.cast(_Fraction, self).denominator)  #1259 (line in Coconut source)


    @staticmethod  #1261 (line in Coconut source)
    @_coconut_tco  #1262 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1262 (line in Coconut source)
        return _coconut_tail_call_of(withObject("Rational", lambda o: (_both)(field(o, "numerator", int), field(o, "denominator", int)), v).__bind__)(  #1263 (line in Coconut source)
            _ratio)  #1264 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1263 (line in Coconut source)

if TYPE_CHECKING:  #1268 (line in Coconut source)
    @_coconut_tco  #1268 (line in Coconut source)
    def _ratio(parts: (_coconut.typing.Tuple[int, int])) -> Either:  #1268 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1268 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(parts: (_coconut.typing.Tuple[int, int])) -> None:  #1268 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #1268 (line in Coconut source)
            pass  #1268 (line in Coconut source)
        else:  #1268 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1268 (line in Coconut source)

else:  #1268 (line in Coconut source)
    @_coconut_tco  #1268 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[int, int])', "return": 'Either'})  #1269 (line in Coconut source)
    def _ratio(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1268 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #1268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1268 (line in Coconut source)

        if TYPE_CHECKING:  #1268 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1268 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1268 (line in Coconut source)
        if not _coconut_match_check_10:  #1270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1270 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[0]  #1270 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list) or _coconut.isinstance(_coconut_match_temp_147, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_147) == 2) and (_coconut_match_temp_147[1] == 0):  #1270 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1270 (line in Coconut source)
                        _coconut_match_check_10 = True  #1270 (line in Coconut source)
            if _coconut_match_check_10:  #1270 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_147, _coconut.str_like_types)):  #1270 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1270 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Ratio has zero denominator")  #1270 (line in Coconut source)

        if not _coconut_match_check_10:  #1271 (line in Coconut source)
            if TYPE_CHECKING:  #1271 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1271 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #1271 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #1271 (line in Coconut source)
                n = _coconut_sentinel  #1271 (line in Coconut source)
                d = _coconut_sentinel  #1271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1271 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[0]  #1271 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list) or _coconut.isinstance(_coconut_match_temp_148, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_148) == 2):  #1271 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_148[0]  #1271 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_148[1]  #1271 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1271 (line in Coconut source)
                        _coconut_match_check_10 = True  #1271 (line in Coconut source)
            if _coconut_match_check_10:  #1271 (line in Coconut source)
                n = _coconut_match_set_name_n  #1271 (line in Coconut source)
                d = _coconut_match_set_name_d  #1271 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_148, _coconut.str_like_types)):  #1271 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1271 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(n, d))  #1271 (line in Coconut source)



        if _coconut_match_check_10 is False:  #1268 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ratio:', _coconut_match_args)  #1268 (line in Coconut source)




@instance(NonEmpty)  #1274 (line in Coconut source)
class _NonEmptyJSON():  #1275 (line in Coconut source)
    @_coconut_tco  # type: ignore  #1276 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1276 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)([self.head, *self.tail])  # type: ignore  #1276 (line in Coconut source)


    @staticmethod  #1278 (line in Coconut source)
    @_coconut_tco  #1279 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1279 (line in Coconut source)
        return _coconut_tail_call_of(_parse(T.List[tp], v).__bind__)(_nonempty)  #1279 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1279 (line in Coconut source)

if TYPE_CHECKING:  #1282 (line in Coconut source)
    @_coconut_tco  #1282 (line in Coconut source)
    def _nonempty(xs: T.List[T.Any]) -> Either:  #1282 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1282 (line in Coconut source)
else:  #1282 (line in Coconut source)
    @_coconut_tco  #1282 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Either'})  #1283 (line in Coconut source)
    def _nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1282 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #1282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1282 (line in Coconut source)

        if TYPE_CHECKING:  #1282 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1282 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1282 (line in Coconut source)
        if not _coconut_match_check_11:  #1284 (line in Coconut source)
            if TYPE_CHECKING:  #1284 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1284 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #1284 (line in Coconut source)
                x = _coconut_sentinel  #1284 (line in Coconut source)
                xs = _coconut_sentinel  #1284 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1284 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0]  #1284 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list) or _coconut.isinstance(_coconut_match_temp_149, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_149) >= 1):  #1284 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_149[0]  #1284 (line in Coconut source)
                    _coconut_match_temp_150 = _coconut.list(_coconut_match_temp_149)[1:]  #1284 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_150  #1284 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1284 (line in Coconut source)
                        _coconut_match_check_11 = True  #1284 (line in Coconut source)
            if _coconut_match_check_11:  #1284 (line in Coconut source)
                x = _coconut_match_set_name_x  #1284 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1284 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_149, _coconut.str_like_types)):  #1284 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _nonempty:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1284 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NonEmpty(x, xs))  #1284 (line in Coconut source)

        if not _coconut_match_check_11:  #1285 (line in Coconut source)
            if TYPE_CHECKING:  #1285 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1285 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1285 (line in Coconut source)
                if not _coconut_match_kwargs:  #1285 (line in Coconut source)
                    _coconut_match_check_11 = True  #1285 (line in Coconut source)
            if _coconut_match_check_11:  #1285 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing NonEmpty failed, unexpected empty list")  #1285 (line in Coconut source)



        if _coconut_match_check_11 is False:  #1282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonempty:', _coconut_match_args)  #1282 (line in Coconut source)




@instance(Seq)  #1288 (line in Coconut source)
class _SeqJSON():  #1289 (line in Coconut source)
    @_coconut_tco  #1290 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1290 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(T.cast(T.Any, self)))  #1290 (line in Coconut source)


    @staticmethod  #1292 (line in Coconut source)
    @_coconut_tco  #1293 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1293 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: Seq(*xs), _parse(T.List[tp], v))  #1293 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1293 (line in Coconut source)

@instance(Node)  #1296 (line in Coconut source)
class _TreeJSON():  #1297 (line in Coconut source)
    """A Tree, as [its label, [its subtrees]]."""  #1298 (line in Coconut source)

    @_coconut_tco  # type: ignore  #1300 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1300 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)((self.rootLabel, self.subForest))  # type: ignore  #1300 (line in Coconut source)


    @staticmethod  #1302 (line in Coconut source)
    @_coconut_tco  #1303 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1303 (line in Coconut source)
        if TYPE_CHECKING:  #1304 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1304 (line in Coconut source)
        else:  #1304 (line in Coconut source)
            @_coconut_tco  #1304 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1304 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1304 (line in Coconut source)
                _coconut_match_check_12 = False  #1304 (line in Coconut source)
                if TYPE_CHECKING:  #1304 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_sentinel  #1304 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_sentinel  #1304 (line in Coconut source)
                    label = _coconut_sentinel  #1304 (line in Coconut source)
                    forest = _coconut_sentinel  #1304 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1304 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #1304 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1304 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1304 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1304 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut_match_args[0]  #1304 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_151, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_151, _coconut.list) or _coconut.isinstance(_coconut_match_temp_151, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_151) == 2):  #1304 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_151[0]  #1304 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_151[1]  #1304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1304 (line in Coconut source)
                            _coconut_match_check_12 = True  #1304 (line in Coconut source)
                if _coconut_match_check_12:  #1304 (line in Coconut source)
                    label = _coconut_match_set_name_label  #1304 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #1304 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_151, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_151, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_151, _coconut.str_like_types)):  #1304 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_parse(T.Tuple[tp, T.List[Node[tp]]], v) |> fmap$(def ((label, forest)) => Node(label, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1304 (line in Coconut source)
                if _coconut_match_check_12 is False:  #1304 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_parse(T.Tuple[tp, T.List[Node[tp]]], v) |> fmap$(def ((label, forest)) => Node(label, forest))', _coconut_match_args)  #1304 (line in Coconut source)
                return _coconut_tail_call_of(Node)(label, forest)  #1304 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), _parse(T.Tuple[tp, T.List[Node[tp]]], v))  #1304 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1304 (line in Coconut source)

@instance(These_)  #1307 (line in Coconut source)
class _TheseJSON():  #1308 (line in Coconut source)
    """{"This": x}, {"That": y}, or both."""  #1309 (line in Coconut source)

    @_coconut_tco  #1311 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1311 (line in Coconut source)
        _coconut_case_match_to_7 = T.cast(These_[T.Any, T.Any], self)  #1312 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #1313 (line in Coconut source)
        if TYPE_CHECKING:  #1313 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1313 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1313 (line in Coconut source)
            x = _coconut_sentinel  #1313 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, This):  #1313 (line in Coconut source)
            _coconut_match_temp_152 = _coconut_match_fields(_coconut_case_match_to_7, This, 'This', 1)  # type: _coconut.matched_fields  #1313 (line in Coconut source)
            if _coconut_match_temp_152 is not None:  #1313 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_152[0]  #1313 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1313 (line in Coconut source)
        if _coconut_case_match_check_7:  #1313 (line in Coconut source)
            x = _coconut_match_set_name_x  #1313 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1313 (line in Coconut source)
            return _coconut_tail_call_of(object)(This=x)  #1313 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1314 (line in Coconut source)
            if TYPE_CHECKING:  #1314 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1314 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1314 (line in Coconut source)
                y = _coconut_sentinel  #1314 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, That):  #1314 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_fields(_coconut_case_match_to_7, That, 'That', 1)  # type: _coconut.matched_fields  #1314 (line in Coconut source)
                if _coconut_match_temp_153 is not None:  #1314 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_153[0]  #1314 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1314 (line in Coconut source)
            if _coconut_case_match_check_7:  #1314 (line in Coconut source)
                y = _coconut_match_set_name_y  #1314 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1314 (line in Coconut source)
                return _coconut_tail_call_of(object)(That=y)  #1314 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1315 (line in Coconut source)
            if TYPE_CHECKING:  #1315 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1315 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1315 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1315 (line in Coconut source)
                x = _coconut_sentinel  #1315 (line in Coconut source)
                y = _coconut_sentinel  #1315 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, These):  #1315 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_fields(_coconut_case_match_to_7, These, 'These', 2)  # type: _coconut.matched_fields  #1315 (line in Coconut source)
                if _coconut_match_temp_154 is not None:  #1315 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_154[0]  #1315 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_154[1]  #1315 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1315 (line in Coconut source)
            if _coconut_case_match_check_7:  #1315 (line in Coconut source)
                x = _coconut_match_set_name_x  #1315 (line in Coconut source)
                y = _coconut_match_set_name_y  #1315 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1315 (line in Coconut source)
                return _coconut_tail_call_of(object)(This=x, That=y)  #1315 (line in Coconut source)

        if _coconut_case_match_check_7 is False:  #1312 (line in Coconut source)
            if TYPE_CHECKING:  #1312 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1312 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(These, 2)[0] or These):  #1312 (line in Coconut source)
                    _coconut.match_already_handled()  #1312 (line in Coconut source)
                else:  #1312 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_7)  #1312 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_7)  #1312 (line in Coconut source)

        raise _coconut_MatchError('match T.cast(These_[T.Any, T.Any], self):', _coconut_case_match_to_7)  #1312 (line in Coconut source)


    @staticmethod  #1317 (line in Coconut source)
    @_coconut_tco  #1318 (line in Coconut source)
    def __parseJSON__(v: Value, a: T.Any=T.Any, b: T.Any=T.Any) -> Either:  #1318 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("These", _coconut_partial(_parse_these, a, b), v)  #1319 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1319 (line in Coconut source)

@_coconut_tco  #1322 (line in Coconut source)
def _parse_these(a: T.Any, b: T.Any, obj: T.Mapping[str, Value]) -> Either:  #1322 (line in Coconut source)
    _coconut_case_match_to_8 = (set(obj), field(obj, "This", a), field(obj, "That", b))  #1323 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #1324 (line in Coconut source)
    if TYPE_CHECKING:  #1324 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1324 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1324 (line in Coconut source)
        x = _coconut_sentinel  #1324 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("This" in _coconut_case_match_to_8[0]):  #1324 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1324 (line in Coconut source)
        _coconut_case_match_check_8 = True  #1324 (line in Coconut source)
    if _coconut_case_match_check_8:  #1324 (line in Coconut source)
        x = _coconut_match_set_name_x  #1324 (line in Coconut source)
    if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1324 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", *()}, x, _) = x |> fmap$(This)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1324 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #1324 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(This, x)  #1324 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1325 (line in Coconut source)
        if not TYPE_CHECKING:  #1325 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_8) if (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence)) else -1  #1325 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1325 (line in Coconut source)
            if TYPE_CHECKING:  #1325 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1325 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1325 (line in Coconut source)
                y = _coconut_sentinel  #1325 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("That" in _coconut_case_match_to_8[0]):  #1325 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1325 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1325 (line in Coconut source)
            if _coconut_case_match_check_8:  #1325 (line in Coconut source)
                y = _coconut_match_set_name_y  #1325 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1325 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"That", *()}, _, y) = y |> fmap$(That)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1325 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1325 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(That, y)  #1325 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1326 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1326 (line in Coconut source)
            if TYPE_CHECKING:  #1326 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1326 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1326 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1326 (line in Coconut source)
                x = _coconut_sentinel  #1326 (line in Coconut source)
                y = _coconut_sentinel  #1326 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 2) and ("This" in _coconut_case_match_to_8[0]) and ("That" in _coconut_case_match_to_8[0]):  #1326 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1326 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1326 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1326 (line in Coconut source)
            if _coconut_case_match_check_8:  #1326 (line in Coconut source)
                x = _coconut_match_set_name_x  #1326 (line in Coconut source)
                y = _coconut_match_set_name_y  #1326 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1326 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1326 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1326 (line in Coconut source)
            if TYPE_CHECKING:  #1327 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1327 (line in Coconut source)
            else:  #1327 (line in Coconut source)
                @_coconut_tco  #1327 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1327 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1327 (line in Coconut source)
                    _coconut_match_check_13 = False  #1327 (line in Coconut source)
                    if TYPE_CHECKING:  #1327 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #1327 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #1327 (line in Coconut source)
                        x = _coconut_sentinel  #1327 (line in Coconut source)
                        y = _coconut_sentinel  #1327 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1327 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1327 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #1327 (line in Coconut source)
                        _coconut_match_temp_155 = _coconut_match_args[0]  #1327 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_155, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_155, _coconut.list) or _coconut.isinstance(_coconut_match_temp_155, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_155) == 2):  #1327 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_155[0]  #1327 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_155[1]  #1327 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1327 (line in Coconut source)
                                _coconut_match_check_13 = True  #1327 (line in Coconut source)
                    if _coconut_match_check_13:  #1327 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1327 (line in Coconut source)
                        y = _coconut_match_set_name_y  #1327 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_155, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_155, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_155, _coconut.str_like_types)):  #1327 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1327 (line in Coconut source)
                    if _coconut_match_check_13 is False:  #1327 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))', _coconut_match_args)  #1327 (line in Coconut source)
                    return _coconut_tail_call_of(These)(x, y)  #1327 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (_both)(x, y))  #1326 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing These failed, expected 'This' or 'That' or both")  #1327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_these)  #1322 (line in Coconut source)


def _parse_version(text: str) -> Maybe[Version]:  #1330 (line in Coconut source)
    return (nothing if (__coconut_none_coalesce_4__ := next((Just(version) for version, rest in readP_to_S(parseVersion, text) if not rest), None)) is None else __coconut_none_coalesce_4__)  #1331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_version)  #1330 (line in Coconut source)


@instance(Version)  #1334 (line in Coconut source)
class _VersionJSON():  #1335 (line in Coconut source)
    @_coconut_tco  #1336 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1336 (line in Coconut source)
        return _coconut_tail_call_of(showVersion)(T.cast(Version, self))  #1336 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1338 (line in Coconut source)
        return String(showVersion(T.cast(Version, self)))  #1338 (line in Coconut source)


    @staticmethod  #1340 (line in Coconut source)
    @_coconut_tco  #1341 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1341 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("Version", _parse_version, text)  #1341 (line in Coconut source)


    @staticmethod  #1343 (line in Coconut source)
    @_coconut_tco  #1344 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1344 (line in Coconut source)
        return _coconut_tail_call_of(withText)("Version", _coconut_partial(fromJSONKey, Version), v)  #1344 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1344 (line in Coconut source)

__all__ = [  #1347 (line in Coconut source)
    "Value",  #1348 (line in Coconut source)
    "Object",  #1349 (line in Coconut source)
    "Array",  #1350 (line in Coconut source)
    "String",  #1351 (line in Coconut source)
    "Number",  #1352 (line in Coconut source)
    "Bool",  #1353 (line in Coconut source)
    "Null",  #1354 (line in Coconut source)
    "object",  #1355 (line in Coconut source)
    "pair",  #1356 (line in Coconut source)
    "emptyObject",  #1357 (line in Coconut source)
    "emptyArray",  #1358 (line in Coconut source)
    "toJSON",  #1359 (line in Coconut source)
    "encode",  #1360 (line in Coconut source)
    "encodePretty",  #1361 (line in Coconut source)
    "Result",  #1362 (line in Coconut source)
    "Error",  #1363 (line in Coconut source)
    "Success",  #1364 (line in Coconut source)
    "fromJSON",  #1365 (line in Coconut source)
    "parseJSON",  #1366 (line in Coconut source)
    "eitherDecode",  #1367 (line in Coconut source)
    "eitherDecodeStrict",  #1368 (line in Coconut source)
    "decode",  #1369 (line in Coconut source)
    "decodeStrict",  #1370 (line in Coconut source)
    "parseEither",  #1371 (line in Coconut source)
    "parseMaybe",  #1372 (line in Coconut source)
    "withObject",  #1373 (line in Coconut source)
    "withArray",  #1374 (line in Coconut source)
    "withText",  #1375 (line in Coconut source)
    "withScientific",  #1376 (line in Coconut source)
    "withBool",  #1377 (line in Coconut source)
    "field",  #1378 (line in Coconut source)
    "fieldMaybe", "_coconut_op_U2e_U21_U3d",  #1379 (line in Coconut source)
    "pairOmit",  #1381 (line in Coconut source)
    "explicitToField",  #1382 (line in Coconut source)
    "isEmptyArray",  #1383 (line in Coconut source)
    "SumEncoding",  #1384 (line in Coconut source)
    "TaggedObject",  #1385 (line in Coconut source)
    "UntaggedValue",  #1386 (line in Coconut source)
    "ObjectWithSingleField",  #1387 (line in Coconut source)
    "TwoElemArray",  #1388 (line in Coconut source)
    "defaultTaggedObject",  #1389 (line in Coconut source)
    "Options",  #1390 (line in Coconut source)
    "defaultOptions",  #1391 (line in Coconut source)
    "camelTo2",  #1392 (line in Coconut source)
    "omitField",  #1393 (line in Coconut source)
    "genericToJSON",  #1394 (line in Coconut source)
    "toJSONKey",  #1395 (line in Coconut source)
    "fromJSONKey",  #1396 (line in Coconut source)
    "genericParseJSON",  #1397 (line in Coconut source)
    "omittedField",  #1398 (line in Coconut source)
    "deriveJSON",  #1399 (line in Coconut source)
    "decodeStrictText",  #1400 (line in Coconut source)
    "eitherDecodeStrictText",  #1401 (line in Coconut source)
    "decode_",  #1402 (line in Coconut source)
    "eitherDecode_",  #1403 (line in Coconut source)
    "decodeStrict_",  #1404 (line in Coconut source)
    "eitherDecodeStrict_",  #1405 (line in Coconut source)
    "AesonException",  #1406 (line in Coconut source)
    "throwDecode",  #1407 (line in Coconut source)
    "throwDecodeStrict",  #1408 (line in Coconut source)
    "throwDecodeStrictText",  #1409 (line in Coconut source)
    "encodeFile",  #1410 (line in Coconut source)
    "decodeFileStrict",  #1411 (line in Coconut source)
    "eitherDecodeFileStrict",  #1412 (line in Coconut source)
    "decodeFileStrict_",  #1413 (line in Coconut source)
    "eitherDecodeFileStrict_",  #1414 (line in Coconut source)
    "withEmbeddedJSON",  #1415 (line in Coconut source)
    "typeMismatch",  #1416 (line in Coconut source)
    "unexpected",  #1417 (line in Coconut source)
    "parseFail",  #1418 (line in Coconut source)
    "modifyFailure",  #1419 (line in Coconut source)
    "prependFailure",  #1420 (line in Coconut source)
    "withPath", "_coconut_op_U3c_U3f_U3e",  #1421 (line in Coconut source)
    "explicitParseField",  #1423 (line in Coconut source)
    "explicitParseFieldMaybe",  #1424 (line in Coconut source)
    "explicitParseFieldMaybe_",  #1425 (line in Coconut source)
    "fieldMaybe_",  #1426 (line in Coconut source)
    "fieldOmit",  #1427 (line in Coconut source)
    "parseField",  #1428 (line in Coconut source)
    "parseFieldMaybe",  #1429 (line in Coconut source)
    "parseFieldMaybe_",  #1430 (line in Coconut source)
    "parseFieldOmit",  #1431 (line in Coconut source)
    "parseIndexedJSON",  #1432 (line in Coconut source)
    "listParser"]  #1433 (line in Coconut source)
