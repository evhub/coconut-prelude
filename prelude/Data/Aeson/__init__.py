#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4647df53

# Compiled with Coconut version 3.4.0-post_dev44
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

or define __toJSON__ (returning a Value, or anything that toJSON takes) and a
static __parseJSON__ (taking a Value, and any arguments of the type, and
returning Either an error or the result), in the type or in an @instance for it.

The aeson operators (.:) and (.:?) can't be custom operators (Coconut
operators can't contain ':'), and (.=) is Coconut's own, so they are the
functions field, fieldMaybe, and pair; (.!=) is an operator.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.typevars import TypeForm  #70 (line in Coconut source)
from prelude.util import _union_of as _variant_base  #71 (line in Coconut source)
from prelude.util import _union_variants as _cases  #71 (line in Coconut source)
from prelude.util import type_parts  #71 (line in Coconut source)
from prelude.util import field_types  #71 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #77 (line in Coconut source)
from prelude.Data.Aeson.Path import JSONPathElement  #78 (line in Coconut source)
from prelude.Data.Aeson.Path import _element_path  #78 (line in Coconut source)
from prelude.Data.Aeson.Path import _key_path  #78 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #79 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #80 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #81 (line in Coconut source)
from prelude.Data.Scientific import Generic  #81 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #81 (line in Coconut source)
from prelude.Data.Scientific import isInteger  #81 (line in Coconut source)
from prelude.Data.Scientific import _as_scientific  #81 (line in Coconut source)
from prelude.Data.Scientific import _from_text  #81 (line in Coconut source)
from prelude.Data.Scientific import _simplest  #81 (line in Coconut source)
from prelude.Data.Scientific import _terminating  #81 (line in Coconut source)
from prelude.Data.Sequence import Seq  #91 (line in Coconut source)
from prelude.Data.These import These_  #92 (line in Coconut source)
from prelude.Data.These import This  #92 (line in Coconut source)
from prelude.Data.These import That  #92 (line in Coconut source)
from prelude.Data.These import These  #92 (line in Coconut source)
from prelude.Data.Time import Day  #93 (line in Coconut source)
from prelude.Data.Time import DayOfWeek  #93 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #93 (line in Coconut source)
from prelude.Data.Time import LocalTime  #93 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #93 (line in Coconut source)
from prelude.Data.Time import UTCTime  #93 (line in Coconut source)
from prelude.Data.Time import DiffTime  #93 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #93 (line in Coconut source)
from prelude.Data.Time import CalendarDiffDays  #93 (line in Coconut source)
from prelude.Data.Time import CalendarDiffTime  #93 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #93 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #93 (line in Coconut source)
from prelude.Data.Time import secondsToNominalDiffTime  #93 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #108 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #109 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #109 (line in Coconut source)
from prelude.Data.Tree import Node  #110 (line in Coconut source)
from prelude.Data.Version import Version  #111 (line in Coconut source)
from prelude.Data.Version import showVersion  #111 (line in Coconut source)
from prelude.Data.Version import parseVersion  #111 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #112 (line in Coconut source)


# Values:


class _coconut_union_Value(_coconut.union_base):  #118 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int, a
    --  float, or (if a float would change or lose any of its digits) a Scientific
    """  #123 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    if TYPE_CHECKING:  #118 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Object], _coconut.typing.Type[Array], _coconut.typing.Type[String], _coconut.typing.Type[Number], _coconut.typing.Type[Bool], _coconut.typing.Type[Null]], ...]]'  #118 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #118 (line in Coconut source)
    else:  #118 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'String', 'Number', 'Bool', 'Null')  #118 (line in Coconut source)

    @staticmethod  #136 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def __arbitrary__() -> T.Any:  #137 (line in Coconut source)
        """Any JSON value, whose parts share out its size."""  #138 (line in Coconut source)
        from prelude.Test.QuickCheck import sized  #139 (line in Coconut source)
        return _coconut_tail_call_of(sized)(_arbitrary_value)  #140 (line in Coconut source)


    def __shrink__(self: Value) -> _coconut.typing.Iterable[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)
        from prelude.Test.QuickCheck import shrink  #143 (line in Coconut source)
        _coconut_case_match_to_0 = self  #144 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #145 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #145 (line in Coconut source)
            items = _coconut_sentinel  #145 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Object):  #145 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Object and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Object, 'Object', 1)  #145 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #145 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_0[0]  #145 (line in Coconut source)
                _coconut_case_match_check_0 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_0:  #145 (line in Coconut source)
            items = _coconut_match_set_name_items  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
            return (map)(_coconut_base_compose(frozendict, (Object, 0, False)), shrink(T.Dict[str, Value], items))  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #146 (line in Coconut source)
                elems = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Array):  #146 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Array and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Array, 'Array', 1)  #146 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #146 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_1[0]  #146 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_case_match_check_0:  #146 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #146 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
                return (map)(_coconut_base_compose(tuple, (Array, 0, False)), shrink(T.List[Value], elems))  #146 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #147 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #147 (line in Coconut source)
                text = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, String):  #147 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is String and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, String, 'String', 1)  #147 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #147 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_2[0]  #147 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_case_match_check_0:  #147 (line in Coconut source)
                text = _coconut_match_set_name_text  #147 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
                return (map)(String, shrink(str, text))  #147 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #148 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #148 (line in Coconut source)
                n = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Number):  #148 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Number and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Number, 'Number', 1)  #148 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #148 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3[0]  #148 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_case_match_check_0:  #148 (line in Coconut source)
                n = _coconut_match_set_name_n  #148 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #148 (line in Coconut source)
                return (map)(Number, shrink(type(n), n))  #148 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #149 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #149 (line in Coconut source)
                b = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Bool):  #149 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Bool and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Bool, 'Bool', 1)  #149 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #149 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_4[0]  #149 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_case_match_check_0:  #149 (line in Coconut source)
                b = _coconut_match_set_name_b  #149 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
                return (map)(Bool, shrink(bool, b))  #149 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #150 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Null):  #150 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Null and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, Null, 'Null', 0)  #150 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #150 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #150 (line in Coconut source)
                return ()  #150 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Object) or _coconut.isinstance(_coconut_case_match_to_0, Array) or _coconut.isinstance(_coconut_case_match_to_0, String) or _coconut.isinstance(_coconut_case_match_to_0, Number) or _coconut.isinstance(_coconut_case_match_to_0, Bool) or _coconut.isinstance(_coconut_case_match_to_0, Null):  #144 (line in Coconut source)
                    _coconut.match_already_handled()  #144 (line in Coconut source)
                else:  #144 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #144 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #144 (line in Coconut source)

        raise _coconut_MatchError('match self:', _coconut_case_match_to_0)  #144 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #118 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #118 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.typing.NamedTuple("Object", [("items", 'T.Mapping[str, T.Any]')]), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('items',)  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        items: T.Mapping[str, T.Any]  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #124 (line in Coconut source)

class Array(_coconut_union_Value, _coconut.typing.NamedTuple("Array", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut.union_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('elems',)  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        elems: T.Tuple[T.Any, ...]  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)

    @_coconut_tco  #127 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #127 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_forward_compose(showsPrec(11, list(self.elems)), showString("Array ")))  #128 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elems',))  #128 (line in Coconut source)

class String(_coconut_union_Value, _coconut.typing.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('text',)  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        text: str  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #130 (line in Coconut source)
class Number(_coconut_union_Value, _coconut.typing.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float, Scientific]')]), _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('n',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        n: _coconut.typing.Union[int, float, Scientific]  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #131 (line in Coconut source)
class Bool(_coconut_union_Value, _coconut.typing.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('b',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        b: bool  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b,) = _coconut.data_field_getters(1)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b',))  #132 (line in Coconut source)
class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ()  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    Value = Object | Array | String | Number | Bool | Null  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, String, Number, Bool, Null)  #118 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #118 (line in Coconut source)
    Value = _coconut_union_Value  #118 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def _arbitrary_value(size: int) -> T.Any:  #153 (line in Coconut source)
    from prelude.Test.QuickCheck import arbitrary  #154 (line in Coconut source)
    from prelude.Test.QuickCheck import elements  #154 (line in Coconut source)
    from prelude.Test.QuickCheck import listOf  #154 (line in Coconut source)
    from prelude.Test.QuickCheck import oneof  #154 (line in Coconut source)
    from prelude.Test.QuickCheck import resize  #154 (line in Coconut source)
    texts = arbitrary(str)  #155 (line in Coconut source)
    parts = resize(size // 4, arbitrary(Value))  #156 (line in Coconut source)
    leaves = [  #157 (line in Coconut source)
        elements([Null(), Bool(True), Bool(False)]),  #158 (line in Coconut source)
        (fmap)(String, texts),  #159 (line in Coconut source)
        (fmap)(Number, arbitrary(int)),  #160 (line in Coconut source)
        (fmap)(_coconut_base_compose(_plainest, (Number, 0, False)), arbitrary(Scientific))]  #161 (line in Coconut source)
    return _coconut_tail_call_of(oneof)(leaves if size < 2 else leaves + [  #163 (line in Coconut source)
        (fmap)(_coconut_base_compose(tuple, (Array, 0, False)), listOf(parts)),  #164 (line in Coconut source)
        (fmap)(_coconut_base_compose(frozendict, (Object, 0, False)), listOf(liftA2((_coconut_comma_op), texts, parts)))])  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_value)  #153 (line in Coconut source)


def _value_type_name(v: T.Any) -> str:  #169 (line in Coconut source)
    return (type(v).__name__ if (isinstance)(v, Value) else "a non-Value")  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #169 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #174 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #179 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(  #181 (line in Coconut source)
        kwargs.items())  #182 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #180 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #174 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #186 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #189 (line in Coconut source)
    return (key, toJSON(value))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #186 (line in Coconut source)


def pairOmit(key: str, value: T.Any) -> T.List[(_coconut.typing.Tuple[str, Value])]:  #193 (line in Coconut source)
    """
    (.?=) :: ToJSON v => Key -> v -> [Pair]
    -- no pairs at all if value is Nothing (or None), otherwise one:
    --  object([pair("a", 1), *pairOmit("b", b)])
    """  #198 (line in Coconut source)
    return [] if omitField(value) else [pair(key, value),]  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairOmit)  #193 (line in Coconut source)


def explicitToField(encoder: _coconut.typing.Callable[[T.Any], Value], key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #202 (line in Coconut source)
    """
    explicitToField :: (v -> Value) -> Key -> v -> Pair
    """  #205 (line in Coconut source)
    return (key, encoder(value))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitToField)  #202 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)
emptyArray: Value = Array(())  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)


def isEmptyArray(v: Value) -> bool:  #213 (line in Coconut source)
    """
    isEmptyArray :: Value -> Bool
    """  #216 (line in Coconut source)
    return v == emptyArray  #217 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyArray)  #213 (line in Coconut source)


class _coconut_union_SumEncoding(_coconut.union_base):  #223 (line in Coconut source)
    """
    data SumEncoding
        = TaggedObject {tagFieldName :: String, contentsFieldName :: String}
        | UntaggedValue | ObjectWithSingleField | TwoElemArray
    -- how to write which variant of a union a value is: in a field beside
    --  the variant's own, not at all, as {name: fields}, or as [name, fields]
    --  (the fields of a data type always have names, so contentsFieldName
    --  goes unused)
    """  #232 (line in Coconut source)
    __slots__ = ()  #223 (line in Coconut source)
    if TYPE_CHECKING:  #223 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TaggedObject], _coconut.typing.Type[UntaggedValue], _coconut.typing.Type[ObjectWithSingleField], _coconut.typing.Type[TwoElemArray]], ...]]'  #223 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SumEncoding]]'  #223 (line in Coconut source)
    else:  #223 (line in Coconut source)
        _coconut_union_variants = ('TaggedObject', 'UntaggedValue', 'ObjectWithSingleField', 'TwoElemArray')  #223 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SumEncoding'))(_coconut_union_SumEncoding)  #223 (line in Coconut source)
class TaggedObject(_coconut_union_SumEncoding, _coconut.typing.NamedTuple("TaggedObject", [("tagFieldName", 'str'), ("contentsFieldName", 'str')]), _coconut.union_variant):  #233 (line in Coconut source)
    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('tagFieldName', 'contentsFieldName')  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        tagFieldName: str  #233 (line in Coconut source)
        contentsFieldName: str  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tagFieldName, contentsFieldName,) = _coconut.data_field_getters(2)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)
    def __new__(cls, tagFieldName: str="tag", contentsFieldName: str="contents"):  #233 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tagFieldName, contentsFieldName))  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #233 (line in Coconut source)
        _field_defaults = {"tagFieldName": __new__.__defaults__[0], "contentsFieldName": __new__.__defaults__[1]}  #233 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tagFieldName', 'contentsFieldName'))  #233 (line in Coconut source)
class UntaggedValue(_coconut_union_SumEncoding, _coconut.collections.namedtuple("UntaggedValue", ()), _coconut.union_variant):  #234 (line in Coconut source)
    __slots__ = ()  #234 (line in Coconut source)
    _coconut_is_data = True  #234 (line in Coconut source)
    __match_args__ = ()  #234 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #234 (line in Coconut source)
    def __eq__(self, other):  #234 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #234 (line in Coconut source)
    def __hash__(self):  #234 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #234 (line in Coconut source)
    if not TYPE_CHECKING:  #234 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #234 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #234 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #234 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #234 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #234 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #234 (line in Coconut source)

class ObjectWithSingleField(_coconut_union_SumEncoding, _coconut.collections.namedtuple("ObjectWithSingleField", ()), _coconut.union_variant):  #235 (line in Coconut source)
    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ()  #235 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)

class TwoElemArray(_coconut_union_SumEncoding, _coconut.collections.namedtuple("TwoElemArray", ()), _coconut.union_variant):  #236 (line in Coconut source)
    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ()  #236 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)



#: defaultTaggedObject :: SumEncoding
if TYPE_CHECKING:  #223 (line in Coconut source)
    SumEncoding = TaggedObject | UntaggedValue | ObjectWithSingleField | TwoElemArray  #223 (line in Coconut source)
else:  #223 (line in Coconut source)
    _coconut_union_SumEncoding.__union_variants__ = (TaggedObject, UntaggedValue, ObjectWithSingleField, TwoElemArray)  #223 (line in Coconut source)
    _coconut_union_SumEncoding.__union__ = _coconut_union_SumEncoding  #223 (line in Coconut source)
    SumEncoding = _coconut_union_SumEncoding  #223 (line in Coconut source)

defaultTaggedObject: SumEncoding = TaggedObject("tag", "contents")  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)


class Options(_coconut.typing.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]'), ("constructorTagModifier", '_coconut.typing.Callable[[str], str]'), ("allNullaryToStringTag", 'bool'), ("omitNothingFields", 'bool'), ("allowOmittedFields", 'bool'), ("sumEncoding", 'SumEncoding'), ("unwrapUnaryRecords", 'bool'), ("tagSingleConstructors", 'bool'), ("rejectUnknownFields", 'bool')])):  #243 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String, ...}
    -- how a data type converts to and from JSON, with aeson's fields:
    --  change defaultOptions with _replace
    """  #258 (line in Coconut source)


#: defaultOptions :: Options
    __slots__ = ()  #243 (line in Coconut source)
    _coconut_is_data = True  #243 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields')  #243 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #243 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #243 (line in Coconut source)
    def __eq__(self, other):  #243 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #243 (line in Coconut source)
    def __hash__(self):  #243 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #243 (line in Coconut source)
    if not TYPE_CHECKING:  #243 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #243 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]  #243 (line in Coconut source)
        allNullaryToStringTag: bool  #243 (line in Coconut source)
        omitNothingFields: bool  #243 (line in Coconut source)
        allowOmittedFields: bool  #243 (line in Coconut source)
        sumEncoding: SumEncoding  #243 (line in Coconut source)
        unwrapUnaryRecords: bool  #243 (line in Coconut source)
        tagSingleConstructors: bool  #243 (line in Coconut source)
        rejectUnknownFields: bool  #243 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #243 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #243 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #243 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #243 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #243 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields,) = _coconut.data_field_getters(9)  #243 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #243 (line in Coconut source)
    def __new__(cls,  #243 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident,  #244 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]=ident,  #245 (line in Coconut source)
        allNullaryToStringTag: bool=True,  #246 (line in Coconut source)
        omitNothingFields: bool=False,  #247 (line in Coconut source)
        allowOmittedFields: bool=True,  #248 (line in Coconut source)
        sumEncoding: SumEncoding=defaultTaggedObject,  #249 (line in Coconut source)
        unwrapUnaryRecords: bool=False,  #250 (line in Coconut source)
        tagSingleConstructors: bool=False,  #251 (line in Coconut source)
        rejectUnknownFields: bool=False):  #252 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields))  #243 (line in Coconut source)
    if not TYPE_CHECKING:  #243 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #243 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0], "constructorTagModifier": __new__.__defaults__[1], "allNullaryToStringTag": __new__.__defaults__[2], "omitNothingFields": __new__.__defaults__[3], "allowOmittedFields": __new__.__defaults__[4], "sumEncoding": __new__.__defaults__[5], "unwrapUnaryRecords": __new__.__defaults__[6], "tagSingleConstructors": __new__.__defaults__[7], "rejectUnknownFields": __new__.__defaults__[8]}  #243 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields'))  #243 (line in Coconut source)

defaultOptions = Options()  #262 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def camelTo2(sep: str, name: str) -> str:  #265 (line in Coconut source)
    """
    camelTo2 :: Char -> String -> String
    -- camelTo2("_", "CamelAPICase") == "camel_api_case"
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(((_re.sub)(r"([a-z0-9])([A-Z])", fr"\1{sep}\2",  #270 (line in Coconut source)
        (_re.sub)(r"([^\W_])([A-Z][a-z])", fr"\1{sep}\2", name)))  #272 (line in Coconut source)
        .lower)()  #274 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(camelTo2)  #265 (line in Coconut source)


def _all_nullary(base: T.Any) -> bool:  #281 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #281 (line in Coconut source)


if TYPE_CHECKING:  #285 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    def toJSON(x: T.Any) -> Value:  #285 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #285 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #300 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #290 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #290 (line in Coconut source)
            _coconut_case_x_0 = x  #290 (line in Coconut source)
            return _coconut_case_x_0  #290 (line in Coconut source)
        _coconut_case_x_1 = x  #291 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toJSON__"):  #291 (line in Coconut source)
            return toJSON(method(_coconut_case_x_1, "__toJSON__")())  #291 (line in Coconut source)
        if x is None:  #292 (line in Coconut source)
            return Null()  #292 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #293 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #293 (line in Coconut source)
            return Bool(_coconut_case_x_2)  #293 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #294 (line in Coconut source)
        if (isinstance)(_coconut_case_x_3, float) and _math.isnan(_coconut_case_x_3):  #294 (line in Coconut source)
            return Null()  #294 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #295 (line in Coconut source)
        if (isinstance)(_coconut_case_x_4, float) and _math.isinf(_coconut_case_x_4):  #296 (line in Coconut source)
            return String("+inf" if _coconut_case_x_4 > 0 else "-inf")  #297 (line in Coconut source)
        _coconut_case_item_0 = x  #298 (line in Coconut source)
        if _coconut.bool():  #298 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #298 (line in Coconut source)
            return Number(_coconut_case_x_5)  #298 (line in Coconut source)
        if _coconut.isinstance(x, str):  #299 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #299 (line in Coconut source)
            return String(_coconut_case_x_6)  #299 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #300 (line in Coconut source)
            y = _coconut_sentinel  #300 (line in Coconut source)
            return toJSON(y)  #300 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #301 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #301 (line in Coconut source)
            return Null()  #301 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #302 (line in Coconut source)
            l = _coconut_sentinel  #302 (line in Coconut source)
            return Object(_coconut_frozendict({"Left": toJSON(l)}))  #302 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #303 (line in Coconut source)
            r = _coconut_sentinel  #303 (line in Coconut source)
            return Object(_coconut_frozendict({"Right": toJSON(r)}))  #303 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #304 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #304 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #304 (line in Coconut source)
            return toJSON(_coconut_case_x_7.unwrap())  #304 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #305 (line in Coconut source)
        if (hasattr)(_coconut_case_x_8, "_fields"):  #305 (line in Coconut source)
            return genericToJSON(defaultOptions, _coconut_case_x_8)  #305 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #306 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #306 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #306 (line in Coconut source)
            return _mapping_to_json(_coconut_case_x_9)  #306 (line in Coconut source)
        _coconut_case_item_1 = x  #307 (line in Coconut source)
        if _coconut.bool():  #307 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #307 (line in Coconut source)
            return Array(  #307 (line in Coconut source)
                tuple(map(toJSON, _sorted_if_possible(_coconut_case_x_10))))  #308 (line in Coconut source)
        _coconut_case_item_2 = x  #310 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #310 (line in Coconut source)
        if _coconut.bool():  #311 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #310 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_4)  #311 (line in Coconut source)
            if not (isinstance)(_coconut_case_x_11, (bytes, bytearray)):  #311 (line in Coconut source)
                return Array(tuple(map(toJSON, _coconut_case_x_11)))  #312 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  #313 (line in Coconut source)
        raise TypeError(f"no ToJSON instance for {type(_coconut_case_x_12).__name__}")  #314 (line in Coconut source)


else:  #285 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #285 (line in Coconut source)
    def toJSON(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #285 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #285 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #285 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #285 (line in Coconut source)
        while True:  #285 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #285 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #285 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #285 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #285 (line in Coconut source)
            if not _coconut_match_check_0:  #290 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #290 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #290 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Value):  #290 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #290 (line in Coconut source)
                        if not _coconut_match_kwargs:  #290 (line in Coconut source)
                            _coconut_match_check_0 = True  #290 (line in Coconut source)
                if _coconut_match_check_0:  #290 (line in Coconut source)
                    x = _coconut_match_set_name_x  #290 (line in Coconut source)

                    return x  #290 (line in Coconut source)

            if not _coconut_match_check_0:  #291 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #291 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #291 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #291 (line in Coconut source)
                    if not _coconut_match_kwargs:  #291 (line in Coconut source)
                        _coconut_match_check_0 = True  #291 (line in Coconut source)
                if _coconut_match_check_0:  #291 (line in Coconut source)
                    x = _coconut_match_set_name_x  #291 (line in Coconut source)
                    if (defines)(x, "__toJSON__"):  #291 (line in Coconut source)

                        try:  #291 (line in Coconut source)
                            _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #291 (line in Coconut source)
                        except _coconut.NameError:  #291 (line in Coconut source)
                            _coconut_tre_check_0 = False  #291 (line in Coconut source)
                        if _coconut_tre_check_0:  #291 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(method(x, "__toJSON__")())  #291 (line in Coconut source)
                            continue  #291 (line in Coconut source)
                        else:  #291 (line in Coconut source)
                            return _coconut_tail_call_of(toJSON)(method(x, "__toJSON__")())  #291 (line in Coconut source)

                    else:  #291 (line in Coconut source)
                        _coconut_match_check_0 = False  #291 (line in Coconut source)

            if not _coconut_match_check_0:  #292 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #292 (line in Coconut source)
                if _coconut_match_args_len == 1:  #292 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_0 = True  #292 (line in Coconut source)
                if _coconut_match_check_0:  #292 (line in Coconut source)

                    return Null()  #292 (line in Coconut source)

            if not _coconut_match_check_0:  #293 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #293 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #293 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, bool):  #293 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_0 = True  #293 (line in Coconut source)
                if _coconut_match_check_0:  #293 (line in Coconut source)
                    x = _coconut_match_set_name_x  #293 (line in Coconut source)

                    return Bool(x)  #293 (line in Coconut source)

            if not _coconut_match_check_0:  #294 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #294 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #294 (line in Coconut source)
                    if not _coconut_match_kwargs:  #294 (line in Coconut source)
                        _coconut_match_check_0 = True  #294 (line in Coconut source)
                if _coconut_match_check_0:  #294 (line in Coconut source)
                    x = _coconut_match_set_name_x  #294 (line in Coconut source)
                    if (isinstance)(x, float) and _math.isnan(x):  #294 (line in Coconut source)

                        return Null()  #294 (line in Coconut source)
                    else:  #294 (line in Coconut source)
                        _coconut_match_check_0 = False  #294 (line in Coconut source)

            if not _coconut_match_check_0:  #295 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #295 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #295 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #295 (line in Coconut source)
                    if not _coconut_match_kwargs:  #295 (line in Coconut source)
                        _coconut_match_check_0 = True  #295 (line in Coconut source)
                if _coconut_match_check_0:  #295 (line in Coconut source)
                    x = _coconut_match_set_name_x  #295 (line in Coconut source)
                    if (isinstance)(x, float) and _math.isinf(x):  #296 (line in Coconut source)

                        return String("+inf" if x > 0 else "-inf")  #297 (line in Coconut source)
                    else:  #296 (line in Coconut source)
                        _coconut_match_check_0 = False  #295 (line in Coconut source)

            if not _coconut_match_check_0:  #298 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #298 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, (int, float)):  #298 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_0 = True  #298 (line in Coconut source)
                if _coconut_match_check_0:  #298 (line in Coconut source)
                    x = _coconut_match_set_name_x  #298 (line in Coconut source)

                    return Number(x)  #298 (line in Coconut source)

            if not _coconut_match_check_0:  #299 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #299 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, str):  #299 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_0 = True  #299 (line in Coconut source)
                if _coconut_match_check_0:  #299 (line in Coconut source)
                    x = _coconut_match_set_name_x  #299 (line in Coconut source)

                    return String(x)  #299 (line in Coconut source)

            if not _coconut_match_check_0:  #300 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #300 (line in Coconut source)
                if _coconut_match_args_len == 1:  #300 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #300 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Just):  #300 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #300 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_14[0]  #300 (line in Coconut source)
                            if not _coconut_match_kwargs:  #300 (line in Coconut source)
                                _coconut_match_check_0 = True  #300 (line in Coconut source)
                if _coconut_match_check_0:  #300 (line in Coconut source)
                    y = _coconut_match_set_name_y  #300 (line in Coconut source)

                    try:  #300 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #300 (line in Coconut source)
                    except _coconut.NameError:  #300 (line in Coconut source)
                        _coconut_tre_check_0 = False  #300 (line in Coconut source)
                    if _coconut_tre_check_0:  #300 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #300 (line in Coconut source)
                        continue  #300 (line in Coconut source)
                    else:  #300 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(y)  #300 (line in Coconut source)


            if not _coconut_match_check_0:  #301 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #301 (line in Coconut source)
                if _coconut_match_args_len == 1:  #301 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #301 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #301 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #301 (line in Coconut source)
                            if not _coconut_match_kwargs:  #301 (line in Coconut source)
                                _coconut_match_check_0 = True  #301 (line in Coconut source)
                if _coconut_match_check_0:  #301 (line in Coconut source)

                    return Null()  #301 (line in Coconut source)

            if not _coconut_match_check_0:  #302 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
                if _coconut_match_args_len == 1:  #302 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #302 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Left):  #302 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #302 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_18[0]  #302 (line in Coconut source)
                            if not _coconut_match_kwargs:  #302 (line in Coconut source)
                                _coconut_match_check_0 = True  #302 (line in Coconut source)
                if _coconut_match_check_0:  #302 (line in Coconut source)
                    l = _coconut_match_set_name_l  #302 (line in Coconut source)

                    return Object(_coconut_frozendict({"Left": toJSON(l)}))  #302 (line in Coconut source)

            if not _coconut_match_check_0:  #303 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #303 (line in Coconut source)
                if _coconut_match_args_len == 1:  #303 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #303 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Right):  #303 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Right, 'Right', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #303 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_20[0]  #303 (line in Coconut source)
                            if not _coconut_match_kwargs:  #303 (line in Coconut source)
                                _coconut_match_check_0 = True  #303 (line in Coconut source)
                if _coconut_match_check_0:  #303 (line in Coconut source)
                    r = _coconut_match_set_name_r  #303 (line in Coconut source)

                    return Object(_coconut_frozendict({"Right": toJSON(r)}))  #303 (line in Coconut source)

            if not _coconut_match_check_0:  #304 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #304 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, Wrapper):  #304 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #304 (line in Coconut source)
                            _coconut_match_check_0 = True  #304 (line in Coconut source)
                if _coconut_match_check_0:  #304 (line in Coconut source)
                    x = _coconut_match_set_name_x  #304 (line in Coconut source)

                    try:  #304 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #304 (line in Coconut source)
                    except _coconut.NameError:  #304 (line in Coconut source)
                        _coconut_tre_check_0 = False  #304 (line in Coconut source)
                    if _coconut_tre_check_0:  #304 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #304 (line in Coconut source)
                        continue  #304 (line in Coconut source)
                    else:  #304 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(x.unwrap())  #304 (line in Coconut source)


            if not _coconut_match_check_0:  #305 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #305 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #305 (line in Coconut source)
                    if not _coconut_match_kwargs:  #305 (line in Coconut source)
                        _coconut_match_check_0 = True  #305 (line in Coconut source)
                if _coconut_match_check_0:  #305 (line in Coconut source)
                    x = _coconut_match_set_name_x  #305 (line in Coconut source)
                    if (hasattr)(x, "_fields"):  #305 (line in Coconut source)

                        return _coconut_tail_call_of(genericToJSON)(defaultOptions, x)  #305 (line in Coconut source)
                    else:  #305 (line in Coconut source)
                        _coconut_match_check_0 = False  #305 (line in Coconut source)

            if not _coconut_match_check_0:  #306 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #306 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #306 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, _abc.Mapping):  #306 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_0 = True  #306 (line in Coconut source)
                if _coconut_match_check_0:  #306 (line in Coconut source)
                    x = _coconut_match_set_name_x  #306 (line in Coconut source)

                    return _coconut_tail_call_of(_mapping_to_json)(x)  #306 (line in Coconut source)

            if not _coconut_match_check_0:  #307 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #307 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #307 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_24, (frozenset, set)):  #307 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_0 = True  #307 (line in Coconut source)
                if _coconut_match_check_0:  #307 (line in Coconut source)
                    x = _coconut_match_set_name_x  #307 (line in Coconut source)

                    return Array(  #307 (line in Coconut source)
                        tuple(map(toJSON, _sorted_if_possible(x))))  #308 (line in Coconut source)

            if not _coconut_match_check_0:  #310 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #310 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, _abc.Iterable):  #310 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_0 = True  #310 (line in Coconut source)
                if _coconut_match_check_0:  #310 (line in Coconut source)
                    x = _coconut_match_set_name_x  #310 (line in Coconut source)
                    if not (isinstance)(x, (bytes, bytearray)):  #311 (line in Coconut source)

                        return Array(tuple(map(toJSON, x)))  #312 (line in Coconut source)
                    else:  #311 (line in Coconut source)
                        _coconut_match_check_0 = False  #310 (line in Coconut source)

            if not _coconut_match_check_0:  #313 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #313 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #313 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #313 (line in Coconut source)
                    if not _coconut_match_kwargs:  #313 (line in Coconut source)
                        _coconut_match_check_0 = True  #313 (line in Coconut source)
                if _coconut_match_check_0:  #313 (line in Coconut source)
                    x = _coconut_match_set_name_x  #313 (line in Coconut source)

                    raise TypeError(f"no ToJSON instance for {type(x).__name__}")  #314 (line in Coconut source)



            if _coconut_match_check_0 is False:  #285 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON', _coconut_match_args, _coconut_match_kwargs)  #285 (line in Coconut source)
            return None  #285 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #285 (line in Coconut source)



def omitField(x: T.Any) -> bool:  #317 (line in Coconut source)
    """
    omitField :: ToJSON a => a -> Bool
    -- whether omitNothingFields and pairOmit leave x out
    """  #321 (line in Coconut source)
    return x is None or (isinstance)(x, Nothing)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omitField)  #317 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #325 (line in Coconut source)
    return (  #326 (line in Coconut source)
        sorted(xs)  #327 (line in Coconut source)
        if all(((isinstance)(x, (int, float, str, Scientific)) for x in xs))  #328 (line in Coconut source)
        else list(xs))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #325 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def genericToJSON(opts: Options, x: T.Any) -> Value:  #333 (line in Coconut source)
    """
    genericToJSON :: (Generic a, GToJSON (Rep a)) => Options -> a -> Value
    -- the Value for a data type (or a variant of a union), as opts say
    """  #337 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #343 (line in Coconut source)
    _coconut_where_name_0 = opts.constructorTagModifier(type(x).__name__)  #344 (line in Coconut source)


    if _coconut_where_base_0 is not None or opts.tagSingleConstructors:  #340 (line in Coconut source)
        return _coconut_tail_call_of(_encode_variant)(opts, _coconut_where_name_0, x)  #339 (line in Coconut source)
    return _coconut_tail_call_of(_encode_fields)(opts, x)  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToJSON)  #333 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def _encode_fields(opts: Options, x: T.Any) -> Value:  #347 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(x._fields) == 1 and _variant_base(type(x)) is None:  #349 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(getattr(x, x._fields[0]))  #348 (line in Coconut source)
    return Object(  #350 (line in Coconut source)
                _coconut_frozendict({opts.fieldLabelModifier(name): toJSON(getattr(x, name)) for name in x._fields  #352 (line in Coconut source)
                if not (opts.omitNothingFields and omitField(getattr(x, name)))}))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_fields)  #347 (line in Coconut source)


def _encode_variant(opts: Options, name: str, x: T.Any) -> Value:  #359 (line in Coconut source)
    if (  #360 (line in Coconut source)
        opts.allNullaryToStringTag  #361 (line in Coconut source)
        and _all_nullary((type(x) if (__coconut_none_coalesce_0__ := _variant_base(type(x))) is None else __coconut_none_coalesce_0__))  #362 (line in Coconut source)
        and not x._fields):  #363 (line in Coconut source)
        return String(name)  #365 (line in Coconut source)
    fields = _encode_fields(opts, x)  #366 (line in Coconut source)
    _coconut_case_match_to_1 = opts.sumEncoding  #367 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #368 (line in Coconut source)
    if TYPE_CHECKING:  #368 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #368 (line in Coconut source)
        _coconut_match_set_name_tag = _coconut_sentinel  #368 (line in Coconut source)
        tag = _coconut_sentinel  #368 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject):  #368 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TaggedObject and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, TaggedObject, 'TaggedObject', 2)  #368 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #368 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_match_temp_27[0]  #368 (line in Coconut source)
            _coconut_case_match_check_1 = True  #368 (line in Coconut source)
    if _coconut_case_match_check_1:  #368 (line in Coconut source)
        tag = _coconut_match_set_name_tag  #368 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #368 (line in Coconut source)
        return Object(_coconut_frozendict({tag: String(name)}) | T.cast(T.Any, fields).items)  #368 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #369 (line in Coconut source)
        if TYPE_CHECKING:  #369 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #369 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue):  #369 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is UntaggedValue and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, UntaggedValue, 'UntaggedValue', 0)  #369 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #369 (line in Coconut source)
                _coconut_case_match_check_1 = True  #369 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #369 (line in Coconut source)
            return fields if x._fields else String(name)  #369 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #370 (line in Coconut source)
        if TYPE_CHECKING:  #370 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #370 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField):  #370 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ObjectWithSingleField and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #370 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #370 (line in Coconut source)
                _coconut_case_match_check_1 = True  #370 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #370 (line in Coconut source)
            return Object(_coconut_frozendict({name: fields if x._fields else emptyArray}))  #370 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #371 (line in Coconut source)
        if TYPE_CHECKING:  #371 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #371 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #371 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TwoElemArray and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, TwoElemArray, 'TwoElemArray', 0)  #371 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #371 (line in Coconut source)
                _coconut_case_match_check_1 = True  #371 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #371 (line in Coconut source)
            return Array((String(name), fields if x._fields else emptyArray))  #371 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #367 (line in Coconut source)
        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #367 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject) or _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue) or _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField) or _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #367 (line in Coconut source)
                _coconut.match_already_handled()  #367 (line in Coconut source)
            else:  #367 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #367 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #367 (line in Coconut source)

    raise _coconut_MatchError('return match opts.sumEncoding:', _coconut_case_match_to_1)  #367 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_variant)  #359 (line in Coconut source)


if TYPE_CHECKING:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    def toJSONKey(x: T.Any) -> Maybe[str]:  #374 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #374 (line in Coconut source)

        _coconut_case_x_13 = x  #383 (line in Coconut source)
        if (defines)(_coconut_case_x_13, "__toJSONKey__"):  #383 (line in Coconut source)
            return Just(method(_coconut_case_x_13, "__toJSONKey__")())  #383 (line in Coconut source)
        if _coconut.isinstance(x, str):  #384 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #384 (line in Coconut source)
            return Just(_coconut_case_x_14)  #384 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #385 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #385 (line in Coconut source)
            return Just("true" if _coconut_case_x_15 else "false")  #385 (line in Coconut source)
        _coconut_case_item_3 = x  #386 (line in Coconut source)
        if _coconut.bool():  #386 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #386 (line in Coconut source)
            return Just(repr(_coconut_case_x_16))  #386 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #387 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #387 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #387 (line in Coconut source)
            return toJSONKey(_coconut_case_x_17.unwrap())  #387 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #388 (line in Coconut source)
        if _variant_base(type(_coconut_case_x_18)) is not None and _all_nullary(_variant_base(type(_coconut_case_x_18))):  #389 (line in Coconut source)
            return Just(type(_coconut_case_x_18).__name__)  #390 (line in Coconut source)
        return nothing  #391 (line in Coconut source)


else:  #374 (line in Coconut source)
    @_coconut_tco  #374 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Maybe[str]'})  #374 (line in Coconut source)
    def toJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #374 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #374 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #374 (line in Coconut source)
        while True:  #374 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #374 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #374 (line in Coconut source)
            if not _coconut_match_check_1:  #383 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #383 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #383 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #383 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #383 (line in Coconut source)
                    if not _coconut_match_kwargs:  #383 (line in Coconut source)
                        _coconut_match_check_1 = True  #383 (line in Coconut source)
                if _coconut_match_check_1:  #383 (line in Coconut source)
                    x = _coconut_match_set_name_x  #383 (line in Coconut source)
                    if (defines)(x, "__toJSONKey__"):  #383 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(method(x, "__toJSONKey__")())  #383 (line in Coconut source)
                    else:  #383 (line in Coconut source)
                        _coconut_match_check_1 = False  #383 (line in Coconut source)

            if not _coconut_match_check_1:  #384 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #384 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #384 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #384 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, str):  #384 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #384 (line in Coconut source)
                        if not _coconut_match_kwargs:  #384 (line in Coconut source)
                            _coconut_match_check_1 = True  #384 (line in Coconut source)
                if _coconut_match_check_1:  #384 (line in Coconut source)
                    x = _coconut_match_set_name_x  #384 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #384 (line in Coconut source)

            if not _coconut_match_check_1:  #385 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #385 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, bool):  #385 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_1 = True  #385 (line in Coconut source)
                if _coconut_match_check_1:  #385 (line in Coconut source)
                    x = _coconut_match_set_name_x  #385 (line in Coconut source)

                    return _coconut_tail_call_of(Just)("true" if x else "false")  #385 (line in Coconut source)

            if not _coconut_match_check_1:  #386 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #386 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #386 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_34, (int, float)):  #386 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #386 (line in Coconut source)
                        if not _coconut_match_kwargs:  #386 (line in Coconut source)
                            _coconut_match_check_1 = True  #386 (line in Coconut source)
                if _coconut_match_check_1:  #386 (line in Coconut source)
                    x = _coconut_match_set_name_x  #386 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(repr(x))  #386 (line in Coconut source)

            if not _coconut_match_check_1:  #387 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #387 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #387 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_35, Wrapper):  #387 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35  #387 (line in Coconut source)
                        if not _coconut_match_kwargs:  #387 (line in Coconut source)
                            _coconut_match_check_1 = True  #387 (line in Coconut source)
                if _coconut_match_check_1:  #387 (line in Coconut source)
                    x = _coconut_match_set_name_x  #387 (line in Coconut source)

                    try:  #387 (line in Coconut source)
                        _coconut_tre_check_0 = toJSONKey is _coconut_recursive_func_1  #387 (line in Coconut source)
                    except _coconut.NameError:  #387 (line in Coconut source)
                        _coconut_tre_check_0 = False  #387 (line in Coconut source)
                    if _coconut_tre_check_0:  #387 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x.unwrap())  #387 (line in Coconut source)
                        continue  #387 (line in Coconut source)
                    else:  #387 (line in Coconut source)
                        return _coconut_tail_call_of(toJSONKey)(x.unwrap())  #387 (line in Coconut source)


            if not _coconut_match_check_1:  #388 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #388 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #388 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #388 (line in Coconut source)
                    if not _coconut_match_kwargs:  #388 (line in Coconut source)
                        _coconut_match_check_1 = True  #388 (line in Coconut source)
                if _coconut_match_check_1:  #388 (line in Coconut source)
                    x = _coconut_match_set_name_x  #388 (line in Coconut source)
                    if _variant_base(type(x)) is not None and _all_nullary(_variant_base(type(x))):  #389 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(type(x).__name__)  #390 (line in Coconut source)
                    else:  #389 (line in Coconut source)
                        _coconut_match_check_1 = False  #388 (line in Coconut source)

            if not _coconut_match_check_1:  #391 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
                if _coconut_match_args_len == 1:  #391 (line in Coconut source)
                    if not _coconut_match_kwargs:  #391 (line in Coconut source)
                        _coconut_match_check_1 = True  #391 (line in Coconut source)
                if _coconut_match_check_1:  #391 (line in Coconut source)

                    return nothing  #391 (line in Coconut source)



            if _coconut_match_check_1 is False:  #374 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSONKey', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
            return None  #374 (line in Coconut source)

    _coconut_recursive_func_1 = toJSONKey  #374 (line in Coconut source)



def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #394 (line in Coconut source)
    _coconut_where_keys_0 = (  #399 (line in Coconut source)
        (tuple)(  #402 (line in Coconut source)
        (map)(toJSONKey,  #401 (line in Coconut source)
        m.keys())))  #400 (line in Coconut source)


    return (Object(_coconut_frozendict({T.cast(T.Any, k).x: toJSON(v) for k, v in zip(_coconut_where_keys_0, m.values())}))  #395 (line in Coconut source)
        if all(((isinstance)(k, Just) for k in _coconut_where_keys_0))  #396 (line in Coconut source)
        else Array(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items()))))  #397 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #394 (line in Coconut source)


def _python_number(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float]:  #406 (line in Coconut source)
    return (float(n) if (isinstance)(n, Scientific) else n)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_number)  #406 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def _plain(v: Value, number: _coconut.typing.Callable[[T.Any], T.Any]=_python_number) -> T.Any:  #411 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #412 (line in Coconut source)
    _coconut_case_match_to_2 = v  #413 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #414 (line in Coconut source)
    if TYPE_CHECKING:  #414 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #414 (line in Coconut source)
        _coconut_match_set_name_items = _coconut_sentinel  #414 (line in Coconut source)
        items = _coconut_sentinel  #414 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Object):  #414 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Object and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Object, 'Object', 1)  #414 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #414 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_37[0]  #414 (line in Coconut source)
            _coconut_case_match_check_2 = True  #414 (line in Coconut source)
    if _coconut_case_match_check_2:  #414 (line in Coconut source)
        items = _coconut_match_set_name_items  #414 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #414 (line in Coconut source)
        return {k: _plain(item, number) for k, item in items.items()}  #415 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #416 (line in Coconut source)
        if TYPE_CHECKING:  #416 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #416 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #416 (line in Coconut source)
            elems = _coconut_sentinel  #416 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Array):  #416 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Array and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Array, 'Array', 1)  #416 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #416 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_38[0]  #416 (line in Coconut source)
                _coconut_case_match_check_2 = True  #416 (line in Coconut source)
        if _coconut_case_match_check_2:  #416 (line in Coconut source)
            elems = _coconut_match_set_name_elems  #416 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #416 (line in Coconut source)
            return [_plain(e, number) for e in elems]  #417 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #418 (line in Coconut source)
        if TYPE_CHECKING:  #418 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #418 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #418 (line in Coconut source)
            text = _coconut_sentinel  #418 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, String):  #418 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is String and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, String, 'String', 1)  #418 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #418 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_39[0]  #418 (line in Coconut source)
                _coconut_case_match_check_2 = True  #418 (line in Coconut source)
        if _coconut_case_match_check_2:  #418 (line in Coconut source)
            text = _coconut_match_set_name_text  #418 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #418 (line in Coconut source)
            return text  #419 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #420 (line in Coconut source)
        if TYPE_CHECKING:  #420 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #420 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #420 (line in Coconut source)
            n = _coconut_sentinel  #420 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Number):  #420 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Number and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Number, 'Number', 1)  #420 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #420 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_40[0]  #420 (line in Coconut source)
                _coconut_case_match_check_2 = True  #420 (line in Coconut source)
        if _coconut_case_match_check_2:  #420 (line in Coconut source)
            n = _coconut_match_set_name_n  #420 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #420 (line in Coconut source)
            return _coconut_tail_call_of(number)(n)  #421 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #422 (line in Coconut source)
        if TYPE_CHECKING:  #422 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #422 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #422 (line in Coconut source)
            b = _coconut_sentinel  #422 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Bool):  #422 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Bool and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Bool, 'Bool', 1)  #422 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #422 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_41[0]  #422 (line in Coconut source)
                _coconut_case_match_check_2 = True  #422 (line in Coconut source)
        if _coconut_case_match_check_2:  #422 (line in Coconut source)
            b = _coconut_match_set_name_b  #422 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #422 (line in Coconut source)
            return b  #423 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #424 (line in Coconut source)
        return None  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #411 (line in Coconut source)


def _from_plain(x: T.Any) -> Value:  #428 (line in Coconut source)
    """The Value for json.loads's result."""  #429 (line in Coconut source)
    _coconut_case_match_to_3 = x  #430 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #431 (line in Coconut source)
    if TYPE_CHECKING:  #431 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #431 (line in Coconut source)
    if _coconut_case_match_to_3 is None:  #431 (line in Coconut source)
        _coconut_case_match_check_3 = True  #431 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #431 (line in Coconut source)
        return Null()  #432 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #433 (line in Coconut source)
        if TYPE_CHECKING:  #433 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #433 (line in Coconut source)
            try: assert x is not None  #433 (line in Coconut source)
            finally: pass  #433 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_3, bool, 'bool', 0) is not None)):  #433 (line in Coconut source)
            _coconut_case_match_check_3 = True  #433 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #433 (line in Coconut source)
            if TYPE_CHECKING:  #433 (line in Coconut source)
                try: assert _coconut.isinstance(x, bool)  #433 (line in Coconut source)
                finally: pass  #433 (line in Coconut source)
            return Bool(x)  #434 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #435 (line in Coconut source)
        if TYPE_CHECKING:  #435 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #435 (line in Coconut source)
            try: assert not _coconut.isinstance(x, bool)  #435 (line in Coconut source)
            finally: pass  #435 (line in Coconut source)
        _coconut_case_match_check_3 = True  #435 (line in Coconut source)
        if _coconut_case_match_check_3:  #435 (line in Coconut source)
            _coconut_case_match_check_3 = False  #435 (line in Coconut source)
            if not _coconut_case_match_check_3:  #435 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_3, int, 'int', 0) is not None)):  #435 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #435 (line in Coconut source)

            if not _coconut_case_match_check_3:  #435 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_3, float, 'float', 0) is not None)):  #435 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #435 (line in Coconut source)

            if not _coconut_case_match_check_3:  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Scientific):  #435 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_3, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #435 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #435 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #435 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #435 (line in Coconut source)
            if TYPE_CHECKING:  #435 (line in Coconut source)
                try: assert _coconut.isinstance(x, (int, float, Scientific))  #435 (line in Coconut source)
                finally: pass  #435 (line in Coconut source)
            return Number(x)  #436 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #437 (line in Coconut source)
        if TYPE_CHECKING:  #437 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #437 (line in Coconut source)
            try: assert not _coconut.isinstance(x, (int, float, _coconut.unhandled_data_type(Scientific, 2)[0] or Scientific))  #437 (line in Coconut source)
            finally: pass  #437 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_3, str, 'str', 0) is not None)):  #437 (line in Coconut source)
            _coconut_case_match_check_3 = True  #437 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #437 (line in Coconut source)
            if TYPE_CHECKING:  #437 (line in Coconut source)
                try: assert _coconut.isinstance(x, str)  #437 (line in Coconut source)
                finally: pass  #437 (line in Coconut source)
            return String(x)  #438 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #439 (line in Coconut source)
        if TYPE_CHECKING:  #439 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #439 (line in Coconut source)
            try: assert not _coconut.isinstance(x, str)  #439 (line in Coconut source)
            finally: pass  #439 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, list)) and ((list is _coconut.list or _coconut_match_fields(_coconut_case_match_to_3, list, 'list', 0) is not None)):  #439 (line in Coconut source)
            _coconut_case_match_check_3 = True  #439 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                try: assert _coconut.isinstance(x, list)  #439 (line in Coconut source)
                finally: pass  #439 (line in Coconut source)
            return Array(tuple(map(_from_plain, x)))  #440 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            try: assert not _coconut.isinstance(x, list)  #441 (line in Coconut source)
            finally: pass  #441 (line in Coconut source)
        return Object(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #428 (line in Coconut source)


class _NeedsAllDigits(Exception):  #445 (line in Coconut source)
    """Raised for a Value with a number that json.dumps would write as a different one."""  #446 (line in Coconut source)


if TYPE_CHECKING:  #449 (line in Coconut source)
    @_coconut_tco  #449 (line in Coconut source)
    def _plainest(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float, Scientific]:  #449 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #449 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #454 (line in Coconut source)
        if not (isinstance)(n, Scientific):  #452 (line in Coconut source)
            return n  #452 (line in Coconut source)
# (up to the exponent that aeson writes an integer out in full for)
        if _coconut.isinstance(n, Scientific):  #454 (line in Coconut source)
            e = _coconut.fields_of(Scientific)(n)[1]  #454 (line in Coconut source)
            _coconut_case_n_0 = n  #454 (line in Coconut source)
            if e <= 1024 and isInteger(_coconut_case_n_0):  #454 (line in Coconut source)
                return int(_coconut_case_n_0)  #454 (line in Coconut source)
        _coconut_case_n_1 = _coconut_sentinel  #455 (line in Coconut source)
        return _simplest(_coconut_case_n_1)  #455 (line in Coconut source)


else:  #449 (line in Coconut source)
    @_coconut_tco  #449 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": '_coconut.typing.Union[int, float, Scientific]'})  #449 (line in Coconut source)
    def _plainest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #449 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #449 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #449 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #449 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #449 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #449 (line in Coconut source)
        if not _coconut_match_check_2:  #452 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #452 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #452 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #452 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_43  #452 (line in Coconut source)
                if not _coconut_match_kwargs:  #452 (line in Coconut source)
                    _coconut_match_check_2 = True  #452 (line in Coconut source)
            if _coconut_match_check_2:  #452 (line in Coconut source)
                n = _coconut_match_set_name_n  #452 (line in Coconut source)
                if not (isinstance)(n, Scientific):  #452 (line in Coconut source)

                    return n  #452 (line in Coconut source)

                else:  #452 (line in Coconut source)
                    _coconut_match_check_2 = False  #452 (line in Coconut source)

        if not _coconut_match_check_2:  #454 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #454 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #454 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #454 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Scientific):  #454 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_44  #454 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #454 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #454 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_45[1]  #454 (line in Coconut source)
                        if not _coconut_match_kwargs:  #454 (line in Coconut source)
                            _coconut_match_check_2 = True  #454 (line in Coconut source)
            if _coconut_match_check_2:  #454 (line in Coconut source)
                n = _coconut_match_set_name_n  #454 (line in Coconut source)
                e = _coconut_match_set_name_e  #454 (line in Coconut source)
                if e <= 1024 and isInteger(n):  #454 (line in Coconut source)

                    return int(n)  #454 (line in Coconut source)
                else:  #454 (line in Coconut source)
                    _coconut_match_check_2 = False  #454 (line in Coconut source)

        if not _coconut_match_check_2:  #455 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #455 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #455 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #455 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_46  #455 (line in Coconut source)
                if not _coconut_match_kwargs:  #455 (line in Coconut source)
                    _coconut_match_check_2 = True  #455 (line in Coconut source)
            if _coconut_match_check_2:  #455 (line in Coconut source)
                n = _coconut_match_set_name_n  #455 (line in Coconut source)

                return _coconut_tail_call_of(_simplest)(n)  #455 (line in Coconut source)



        if _coconut_match_check_2 is False:  #449 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plainest', _coconut_match_args, _coconut_match_kwargs)  #449 (line in Coconut source)




def _dumpable(n: _coconut.typing.Union[int, float, Scientific]) -> T.Any:  #458 (line in Coconut source)
    """A number for json.dumps to write."""  #459 (line in Coconut source)
    plain = _plainest(n)  #460 (line in Coconut source)
    if (isinstance)(plain, Scientific):  #461 (line in Coconut source)
        raise _NeedsAllDigits()  #462 (line in Coconut source)
    return plain  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumpable)  #458 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def _dumps(v: Value, indent: _coconut.typing.Optional[int]) -> bytes:  #466 (line in Coconut source)
    try:  #467 (line in Coconut source)
        text = _json.dumps(_plain(v, _dumpable), **_style(indent))  #468 (line in Coconut source)
    except _NeedsAllDigits:  #469 (line in Coconut source)
        return _coconut_tail_call_of(_written(indent, "\n", v).encode)("utf-8")  #470 (line in Coconut source)
    return _coconut_tail_call_of(text.encode)("utf-8")  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumps)  #466 (line in Coconut source)


def _style(indent: _coconut.typing.Optional[int]) -> dict[str, T.Any]:  #474 (line in Coconut source)
    return {  #475 (line in Coconut source)
        "indent": indent,  #476 (line in Coconut source)
        "separators": (",", ":" if indent is None else ": "),  #477 (line in Coconut source)
        "ensure_ascii": False,  #478 (line in Coconut source)
        "allow_nan": False}  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style)  #474 (line in Coconut source)


if TYPE_CHECKING:  #483 (line in Coconut source)
    @_coconut_tco  #483 (line in Coconut source)
    def _written(indent: _coconut.typing.Optional[int], margin: str, v: Value) -> str:  #483 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #483 (line in Coconut source)

        if _coconut.isinstance(v, Object):  #486 (line in Coconut source)
            items = v.items  #486 (line in Coconut source)
            if items:  #486 (line in Coconut source)
                colon = ":" if indent is None else ": "  #487 (line in Coconut source)
                inner = margin + " " * ((0 if indent is None else indent))  #488 (line in Coconut source)
                return _bracketed("{", "}", indent, margin, [  #489 (line in Coconut source)
                    _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item)  #490 (line in Coconut source)
                    for k, item in items.items()])  #491 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #493 (line in Coconut source)
            elems = v.elems  #493 (line in Coconut source)
            if elems:  #493 (line in Coconut source)
                return _bracketed(  #494 (line in Coconut source)
                    "[",  #495 (line in Coconut source)
                    "]",  #496 (line in Coconut source)
                    indent,  #497 (line in Coconut source)
                    margin,  #498 (line in Coconut source)
                    [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #499 (line in Coconut source)
        if _coconut.isinstance(v, Number):  #504 (line in Coconut source)
            n = v.n  #504 (line in Coconut source)
            if (isinstance)(_plainest(n), Scientific):  #504 (line in Coconut source)
                return formatScientific(Generic(), nothing, T.cast(T.Any, n))  #505 (line in Coconut source)
        return _json.dumps(_plain(v, _dumpable), **_style(indent))  #506 (line in Coconut source)


else:  #483 (line in Coconut source)
    @_coconut_tco  #483 (line in Coconut source)
    @_coconut_match_params('0 indent, margin, v', {"indent": '_coconut.typing.Optional[int]', "margin": 'str', "v": 'Value', "return": 'str'})  #483 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #483 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #483 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #483 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #483 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #483 (line in Coconut source)
        if not _coconut_match_check_3:  #486 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #486 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #486 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #486 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #486 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Object):  #486 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Object and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, Object, 'Object', 1)  #486 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #486 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_48[0]  #486 (line in Coconut source)
                        if not _coconut_match_kwargs:  #486 (line in Coconut source)
                            _coconut_match_check_3 = True  #486 (line in Coconut source)
            if _coconut_match_check_3:  #486 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #486 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #486 (line in Coconut source)
                items = _coconut_match_set_name_items  #486 (line in Coconut source)
                if items:  #486 (line in Coconut source)

                    colon = ":" if indent is None else ": "  #487 (line in Coconut source)
                    inner = margin + " " * ((0 if indent is None else indent))  #488 (line in Coconut source)
                    return _coconut_tail_call_of(_bracketed)("{", "}", indent, margin, [  #489 (line in Coconut source)
                        _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item)  #490 (line in Coconut source)
                        for k, item in items.items()])  #491 (line in Coconut source)
                else:  #486 (line in Coconut source)
                    _coconut_match_check_3 = False  #486 (line in Coconut source)

        if not _coconut_match_check_3:  #493 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #493 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #493 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #493 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #493 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Array):  #493 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Array and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Array, 'Array', 1)  #493 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #493 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_50[0]  #493 (line in Coconut source)
                        if not _coconut_match_kwargs:  #493 (line in Coconut source)
                            _coconut_match_check_3 = True  #493 (line in Coconut source)
            if _coconut_match_check_3:  #493 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #493 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #493 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #493 (line in Coconut source)
                if elems:  #493 (line in Coconut source)

                    return _coconut_tail_call_of(_bracketed)(  #494 (line in Coconut source)
                        "[",  #495 (line in Coconut source)
                        "]",  #496 (line in Coconut source)
                        indent,  #497 (line in Coconut source)
                        margin,  #498 (line in Coconut source)
                        [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #499 (line in Coconut source)
                else:  #493 (line in Coconut source)
                    _coconut_match_check_3 = False  #493 (line in Coconut source)

        if not _coconut_match_check_3:  #501 (line in Coconut source)
            if _coconut_match_args_len == 3:  #501 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #501 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Number):  #501 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Number and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, Number, 'Number', 1)  #501 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #501 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_52[0]  #501 (line in Coconut source)
                        if not _coconut_match_kwargs:  #501 (line in Coconut source)
                            _coconut_match_check_3 = True  #501 (line in Coconut source)
            if _coconut_match_check_3:  #501 (line in Coconut source)
                n = _coconut_match_set_name_n  #501 (line in Coconut source)
                if (isinstance)(_plainest(n), Scientific):  #504 (line in Coconut source)

                    return _coconut_tail_call_of(formatScientific)(Generic(), nothing, T.cast(T.Any, n))  #505 (line in Coconut source)
                else:  #504 (line in Coconut source)
                    _coconut_match_check_3 = False  #501 (line in Coconut source)

        if not _coconut_match_check_3:  #506 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("indent" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #506 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #506 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #506 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_53  #506 (line in Coconut source)
                if not _coconut_match_kwargs:  #506 (line in Coconut source)
                    _coconut_match_check_3 = True  #506 (line in Coconut source)
            if _coconut_match_check_3:  #506 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #506 (line in Coconut source)
                v = _coconut_match_set_name_v  #506 (line in Coconut source)

                return _coconut_tail_call_of(_json.dumps)(_plain(v, _dumpable), **_style(indent))  #506 (line in Coconut source)



        if _coconut_match_check_3 is False:  #483 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written', _coconut_match_args, _coconut_match_kwargs)  #483 (line in Coconut source)




def _bracketed(  #509 (line in Coconut source)
    start: str,  #510 (line in Coconut source)
    end: str,  #511 (line in Coconut source)
    indent: _coconut.typing.Optional[int],  #512 (line in Coconut source)
    margin: str,  #513 (line in Coconut source)
    items: T.List[str]  #514 (line in Coconut source)
    ) -> str:  #515 (line in Coconut source)
    _coconut_where_gap_0 = "" if indent is None else margin + " " * indent  #522 (line in Coconut source)


    return (  #516 (line in Coconut source)
        start  #517 (line in Coconut source)
        + f",{_coconut_where_gap_0}".join(["", *items])[1:]  #518 (line in Coconut source)
        + ("" if indent is None else margin)  #519 (line in Coconut source)
        + end)  #520 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #509 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #525 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #530 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), None)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #525 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #534 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), indent)  #539 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #534 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #545 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #545 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #548 (line in Coconut source)
    __slots__ = ()  #545 (line in Coconut source)
    if TYPE_CHECKING:  #545 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #545 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #545 (line in Coconut source)
    else:  #545 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #545 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #545 (line in Coconut source)
if TYPE_CHECKING:  #549 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #549 (line in Coconut source)
        __match_args__ = ('msg',)  #549 (line in Coconut source)
        def __new__(cls, msg: 'str') -> 'Error[_coconut.typing.Any]':  #549 (line in Coconut source)
            raise _coconut.NotImplementedError()  #549 (line in Coconut source)
        @_coconut.property  #549 (line in Coconut source)
        def msg(self) -> 'str':  #549 (line in Coconut source)
            raise _coconut.NotImplementedError()  #549 (line in Coconut source)
else:  #549 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #549 (line in Coconut source)
        __slots__ = ()  #549 (line in Coconut source)
class Error(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Error[_coconut_typevar_A_0], _coconut.union_variant):  #549 (line in Coconut source)
    __slots__ = ()  #549 (line in Coconut source)
    _coconut_is_data = True  #549 (line in Coconut source)
    __match_args__ = ('msg',)  #549 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #549 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #549 (line in Coconut source)
    def __eq__(self, other):  #549 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #549 (line in Coconut source)
    def __hash__(self):  #549 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #549 (line in Coconut source)
    if not TYPE_CHECKING:  #549 (line in Coconut source)
        msg: str  #549 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #549 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #549 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #549 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #549 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #549 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #549 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #549 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #549 (line in Coconut source)
if TYPE_CHECKING:  #550 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #550 (line in Coconut source)
        __match_args__ = ('x',)  #550 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #550 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #550 (line in Coconut source)
        @_coconut.property  #550 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #550 (line in Coconut source)
            raise _coconut.NotImplementedError()  #550 (line in Coconut source)
else:  #550 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.NamedTuple("Success", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #550 (line in Coconut source)
        __slots__ = ()  #550 (line in Coconut source)
class Success(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_A_0], _coconut.union_variant):  #550 (line in Coconut source)
    __slots__ = ()  #550 (line in Coconut source)
    _coconut_is_data = True  #550 (line in Coconut source)
    __match_args__ = ('x',)  #550 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #550 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #550 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #550 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #550 (line in Coconut source)
    def __eq__(self, other):  #550 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #550 (line in Coconut source)
    def __hash__(self):  #550 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #550 (line in Coconut source)
    if not TYPE_CHECKING:  #550 (line in Coconut source)
        x: _coconut_typevar_A_0  #550 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #550 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #550 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #550 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #550 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #550 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #550 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #550 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #550 (line in Coconut source)


if TYPE_CHECKING:  #545 (line in Coconut source)
    Result = _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]]  #545 (line in Coconut source)
else:  #545 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #545 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #545 (line in Coconut source)
    Result = _coconut_union_Result  #545 (line in Coconut source)

@_coconut_tco  #553 (line in Coconut source)
def _type_name(tp: T.Any) -> str:  #553 (line in Coconut source)
    if TYPE_CHECKING:  #554 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #554 (line in Coconut source)
    else:  #554 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #554 (line in Coconut source)
        if _coconut_tail_operand_0:  #554 (line in Coconut source)
            return _coconut_tail_operand_0  #554 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)("typing.", "")  #554 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #553 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #557 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #558 (line in Coconut source)
        f"parsing {tp_name} failed, expected {expected}, but encountered {_value_type_name(v)}")  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #557 (line in Coconut source)


@_coconut_tco  #563 (line in Coconut source)
def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #563 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #564 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #568 (line in Coconut source)


    if (__coconut_none_coalesce_1__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None:  #565 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #565 (line in Coconut source)
            [r.x for r in _coconut_where_items_1])  #566 (line in Coconut source)
    return __coconut_none_coalesce_1__  #565 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #563 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #571 (line in Coconut source)
# prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #573 (line in Coconut source)
        return _coconut_tail_call_of(Left)(path + _path_sep(result.x))  #573 (line in Coconut source)
    return result  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #571 (line in Coconut source)


def _path_sep(msg: str) -> str:  #576 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #577 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #576 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #580 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #586 (line in Coconut source)


    return (  #581 (line in Coconut source)
        _coconut_where_origin_0 is Maybe  #582 (line in Coconut source)
        or _coconut_where_origin_0 is Just  #583 (line in Coconut source)
        or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp)))  #584 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #580 (line in Coconut source)


def _is_value_type(origin: T.Any) -> bool:  #589 (line in Coconut source)
    return origin is Value or (isinstance)(origin, type) and (issubclass)(origin, Value)  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_value_type)  #589 (line in Coconut source)


def _is_array_type(origin: T.Any) -> bool:  #593 (line in Coconut source)
    return origin is tuple or origin in _SEQUENCES or origin in _SETS  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array_type)  #593 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def _parse(tp: T.Any, v: Value) -> Either:  #597 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #598 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_0 = type_parts(tp)  #600 (line in Coconut source)


    return _coconut_tail_call_of(_parse_as)(_coconut_where_origin_1, _coconut_where_args_0, tp, v)  #599 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #597 (line in Coconut source)


if TYPE_CHECKING:  #603 (line in Coconut source)
    @_coconut_tco  #603 (line in Coconut source)
    def _parse_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, v: Value) -> Either:  #603 (line in Coconut source)
        """_parse, given tp's origin and args."""  #603 (line in Coconut source)

        _coconut_case_item_4 = origin  #606 (line in Coconut source)
        if _coconut.bool():  #607 (line in Coconut source)
            _coconut_case_origin_0 = _coconut_sentinel  #606 (line in Coconut source)
            return (Right(v)  #607 (line in Coconut source)
                if (isinstance)(v, _coconut_case_origin_0)  #608 (line in Coconut source)
                else _mismatch(_type_name(_coconut_case_origin_0), _coconut_case_origin_0.__name__, v))  #609 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #611 (line in Coconut source)
        if (defines)(_coconut_case_origin_1, "__parseJSON__"):  #615 (line in Coconut source)
            return method(_coconut_case_origin_1, "__parseJSON__")(v, *args)  #616 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #617 (line in Coconut source)
        if _coconut_case_origin_2 is T.Any or _coconut_case_origin_2 is object:  #617 (line in Coconut source)
            return Right(_plain(v))  #617 (line in Coconut source)
        if _coconut.isinstance(v, Null):  #618 (line in Coconut source)
            _coconut_case_origin_3 = _coconut_sentinel  #618 (line in Coconut source)
            _coconut_case_tp_0 = tp  #618 (line in Coconut source)
            if _coconut_case_origin_3 is type(None) or _coconut_case_tp_0 is None:  #618 (line in Coconut source)
                return Right(None)  #618 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_tp_1 = _coconut_case_v_0 = _coconut_sentinel  #619 (line in Coconut source)
        if _coconut_case_origin_4 is type(None) or _coconut_case_tp_1 is None:  #623 (line in Coconut source)
            return _mismatch("()", "Null", _coconut_case_v_0)  #624 (line in Coconut source)
        _coconut_case_item_5 = origin  #625 (line in Coconut source)
        if _coconut.isinstance(v, Bool) and _coconut.bool():  #625 (line in Coconut source)
            b = v.b  #625 (line in Coconut source)
            return Right(b)  #625 (line in Coconut source)
        _coconut_case_item_6 = origin  #626 (line in Coconut source)
        if _coconut.bool():  #626 (line in Coconut source)
            _coconut_case_v_1 = _coconut_sentinel  #626 (line in Coconut source)
            return _mismatch("Bool", "Bool", _coconut_case_v_1)  #626 (line in Coconut source)
        _coconut_case_item_7 = origin  #627 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #631 (line in Coconut source)
            _coconut_case_n_2 = v.n  #631 (line in Coconut source)
            if (isinstance)(_coconut_case_n_2, Scientific):  #631 (line in Coconut source)
                return _bounded(_coconut_case_n_2).__bind__(_parse_integral)  #632 (line in Coconut source)
        _coconut_case_item_8 = origin  #633 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #633 (line in Coconut source)
            _coconut_case_n_3 = _coconut_sentinel  #633 (line in Coconut source)
            if (isinstance)(_coconut_case_n_3, int) or _coconut_case_n_3.is_integer():  #633 (line in Coconut source)
                return Right(int(_coconut_case_n_3))  #633 (line in Coconut source)
        _coconut_case_item_9 = origin  #634 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #634 (line in Coconut source)
            m = _coconut_sentinel  #634 (line in Coconut source)
            return Left(  #634 (line in Coconut source)
                f"parsing Int failed, unexpected floating number {m}")  #635 (line in Coconut source)
        _coconut_case_item_10 = origin  #637 (line in Coconut source)
        if _coconut.bool():  #637 (line in Coconut source)
            _coconut_case_v_2 = _coconut_sentinel  #637 (line in Coconut source)
            return _mismatch("Int", "Number", _coconut_case_v_2)  #637 (line in Coconut source)
        _coconut_case_item_11 = origin  #638 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #638 (line in Coconut source)
            _coconut_case_f_0 = _coconut_sentinel  #638 (line in Coconut source)
            return Right(float(_coconut_case_f_0))  #638 (line in Coconut source)
# (as toJSON writes the ones that JSON doesn't have)
        _coconut_case_item_12 = origin  #640 (line in Coconut source)
        if _coconut.isinstance(v, Null) and _coconut.bool():  #640 (line in Coconut source)
            return Right(float("nan"))  #640 (line in Coconut source)
        _coconut_case_item_13 = origin  #641 (line in Coconut source)
        if _coconut.isinstance(v, String) and (v.text == "+inf" or v.text == "-inf") and _coconut.bool():  #641 (line in Coconut source)
            s = _coconut_sentinel  #641 (line in Coconut source)
            return Right(float(s))  #641 (line in Coconut source)
        _coconut_case_item_14 = origin  #642 (line in Coconut source)
        if _coconut.bool():  #642 (line in Coconut source)
            _coconut_case_v_3 = _coconut_sentinel  #642 (line in Coconut source)
            return _mismatch("Double", "Number", _coconut_case_v_3)  #642 (line in Coconut source)
        _coconut_case_item_15 = origin  #643 (line in Coconut source)
        if _coconut.isinstance(v, String) and _coconut.bool():  #643 (line in Coconut source)
            text = v.text  #643 (line in Coconut source)
            return Right(text)  #643 (line in Coconut source)
        _coconut_case_item_16 = origin  #644 (line in Coconut source)
        if _coconut.bool():  #644 (line in Coconut source)
            _coconut_case_v_4 = _coconut_sentinel  #644 (line in Coconut source)
            return _mismatch("Text", "String", _coconut_case_v_4)  #644 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_v_5 = _coconut_sentinel  #645 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_5, int):  #645 (line in Coconut source)
            return _parse_int_type(_coconut_case_origin_5, _coconut_case_v_5)  #645 (line in Coconut source)
        if _coconut.bool():  #646 (line in Coconut source)
            _coconut_case_v_6 = _coconut_sentinel  #646 (line in Coconut source)
            return _parse_union(tp, args, _coconut_case_v_6)  #646 (line in Coconut source)
        if _coconut.isinstance(v, Null):  #647 (line in Coconut source)
            _coconut_case_origin_6 = _coconut_sentinel  #647 (line in Coconut source)
            if _coconut_case_origin_6 is Maybe or _coconut_case_origin_6 is Just:  #647 (line in Coconut source)
                return Right(nothing)  #647 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_v_7 = _coconut_sentinel  #648 (line in Coconut source)
        if _coconut_case_origin_7 is Maybe or _coconut_case_origin_7 is Just:  #652 (line in Coconut source)
            return (fmap)(Just, _parse(args[0] if args else T.Any, _coconut_case_v_7))  #653 (line in Coconut source)
        _coconut_case_item_17 = origin  #656 (line in Coconut source)
        if _coconut.isinstance(v, Object) and _coconut.bool():  #660 (line in Coconut source)
            _coconut_case_items_0 = v.items  #660 (line in Coconut source)
            if len(_coconut_case_items_0) == 1 and ("Left" in _coconut_case_items_0 or "Right" in _coconut_case_items_0):  #660 (line in Coconut source)
                return (_parse_either(args, _coconut_case_items_0))  #662 (line in Coconut source)
        _coconut_case_item_18 = origin  #664 (line in Coconut source)
        if _coconut.bool():  #664 (line in Coconut source)
            return Left(  #664 (line in Coconut source)
                'parsing Either failed, expected an object with a single property "Left" or "Right"')  #665 (line in Coconut source)
        _coconut_case_item_19 = origin  #667 (line in Coconut source)
        if _coconut.isinstance(v, Array) and _coconut.bool():  #671 (line in Coconut source)
            _coconut_case_origin_8 = _coconut_sentinel  #667 (line in Coconut source)
            _coconut_case_elems_0 = v.elems  #672 (line in Coconut source)
            return _parse_array(tp, _coconut_case_origin_8, args, _coconut_case_elems_0)  #672 (line in Coconut source)
        _coconut_case_item_20 = origin  #673 (line in Coconut source)
        if _coconut.bool():  #673 (line in Coconut source)
            _coconut_case_origin_9 = _coconut_case_v_8 = _coconut_sentinel  #673 (line in Coconut source)
            return _mismatch(_type_name(tp), "Array", _coconut_case_v_8)  #673 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #678 (line in Coconut source)
            _coconut_case_origin_10 = _coconut_case_items_1 = _coconut_sentinel  #674 (line in Coconut source)
            if _coconut_case_origin_10 in _MAPPINGS:  #678 (line in Coconut source)
                return _parse_mapping(args, _coconut_case_items_1)  #679 (line in Coconut source)
# (keys that aren't text are written as an Array of pairs)
        _coconut_case_item_21 = args  #681 (line in Coconut source)
        if _coconut.isinstance(v, Array) and _coconut.bool():  #685 (line in Coconut source)
            _coconut_case_origin_11 = _coconut_sentinel  #681 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #681 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 2  #681 (line in Coconut source)
            key_tp = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #681 (line in Coconut source)
            value_tp = _coconut_case_item_21[1]  # pyright: ignore[reportGeneralTypeIssues]  #681 (line in Coconut source)
            _coconut_case_elems_1 = v.elems  #685 (line in Coconut source)
            if _coconut_case_origin_11 in _MAPPINGS and key_tp not in (str, int):  #685 (line in Coconut source)
                return (fmap)(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(_coconut_case_elems_1)))  #687 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_case_v_9 = _coconut_sentinel  #688 (line in Coconut source)
        _coconut_case_tp_2 = tp  #688 (line in Coconut source)
        if _coconut_case_origin_12 in _MAPPINGS:  #692 (line in Coconut source)
            return _mismatch(_type_name(_coconut_case_tp_2), "Object", _coconut_case_v_9)  #693 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_case_args_0 = _coconut_case_v_10 = _coconut_sentinel  #694 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_13, Wrapper):  #698 (line in Coconut source)
            return (fmap)(_coconut_case_origin_13, _parse(_wrapped(_coconut_case_origin_13, _coconut_case_args_0), _coconut_case_v_10))  #699 (line in Coconut source)
        _coconut_case_v_11 = _coconut_sentinel  #700 (line in Coconut source)
        _coconut_case_tp_3 = tp  #700 (line in Coconut source)
        if _is_data(_coconut_case_tp_3):  #700 (line in Coconut source)
            return genericParseJSON(defaultOptions, _coconut_case_tp_3, _coconut_case_v_11)  #700 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_sentinel  #701 (line in Coconut source)
        raise TypeError("no FromJSON instance for " + _type_name(_coconut_case_tp_4))  #702 (line in Coconut source)


else:  #603 (line in Coconut source)
    @_coconut_tco  #603 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, v', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "v": 'Value', "return": 'Either'})  #603 (line in Coconut source)
    def _parse_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #603 (line in Coconut source)
        """_parse, given tp's origin and args."""  #603 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #603 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #603 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #603 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #603 (line in Coconut source)
        if not _coconut_match_check_4:  #606 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #606 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #606 (line in Coconut source)
                if (_is_value_type)(_coconut_match_args[0]):  #606 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #606 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #606 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_54  #606 (line in Coconut source)
                    if not _coconut_match_kwargs:  #606 (line in Coconut source)
                        _coconut_match_check_4 = True  #606 (line in Coconut source)
            if _coconut_match_check_4:  #606 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #606 (line in Coconut source)
                v = _coconut_match_set_name_v  #606 (line in Coconut source)

                if (isinstance)(v, origin):  #608 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(v)  #607 (line in Coconut source)
                return _coconut_tail_call_of(_mismatch)(_type_name(origin), origin.__name__, v)  #609 (line in Coconut source)

        if not _coconut_match_check_4:  #611 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #611 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #611 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #611 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #611 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #611 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_55  #611 (line in Coconut source)
                if not _coconut_match_kwargs:  #611 (line in Coconut source)
                    _coconut_match_check_4 = True  #611 (line in Coconut source)
            if _coconut_match_check_4:  #611 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #611 (line in Coconut source)
                args = _coconut_match_set_name_args  #611 (line in Coconut source)
                v = _coconut_match_set_name_v  #611 (line in Coconut source)
                if (defines)(origin, "__parseJSON__"):  #615 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseJSON__"))(v, *args)  #616 (line in Coconut source)
                else:  #615 (line in Coconut source)
                    _coconut_match_check_4 = False  #611 (line in Coconut source)

        if not _coconut_match_check_4:  #617 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #617 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #617 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #617 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #617 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_56  #617 (line in Coconut source)
                if not _coconut_match_kwargs:  #617 (line in Coconut source)
                    _coconut_match_check_4 = True  #617 (line in Coconut source)
            if _coconut_match_check_4:  #617 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #617 (line in Coconut source)
                v = _coconut_match_set_name_v  #617 (line in Coconut source)
                if origin is T.Any or origin is object:  #617 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_plain(v))  #617 (line in Coconut source)
                else:  #617 (line in Coconut source)
                    _coconut_match_check_4 = False  #617 (line in Coconut source)

        if not _coconut_match_check_4:  #618 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #618 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #618 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #618 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #618 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[3]  #618 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Null):  #618 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Null and _coconut.len(_coconut_match_temp_57) == 0 else _coconut_match_data_fields(_coconut_match_temp_57, Null, 'Null', 0)  #618 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #618 (line in Coconut source)
                        if not _coconut_match_kwargs:  #618 (line in Coconut source)
                            _coconut_match_check_4 = True  #618 (line in Coconut source)
            if _coconut_match_check_4:  #618 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #618 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #618 (line in Coconut source)
                if origin is type(None) or tp is None:  #618 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #618 (line in Coconut source)
                else:  #618 (line in Coconut source)
                    _coconut_match_check_4 = False  #618 (line in Coconut source)

        if not _coconut_match_check_4:  #619 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #619 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #619 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #619 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #619 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #619 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_59  #619 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_60  #619 (line in Coconut source)
                if not _coconut_match_kwargs:  #619 (line in Coconut source)
                    _coconut_match_check_4 = True  #619 (line in Coconut source)
            if _coconut_match_check_4:  #619 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #619 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #619 (line in Coconut source)
                v = _coconut_match_set_name_v  #619 (line in Coconut source)
                if origin is type(None) or tp is None:  #623 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("()", "Null", v)  #624 (line in Coconut source)
                else:  #623 (line in Coconut source)
                    _coconut_match_check_4 = False  #619 (line in Coconut source)

        if not _coconut_match_check_4:  #625 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #625 (line in Coconut source)
            if _coconut_match_args_len == 4:  #625 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #625 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[3]  #625 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, Bool):  #625 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is Bool and _coconut.len(_coconut_match_temp_61) == 1 else _coconut_match_data_fields(_coconut_match_temp_61, Bool, 'Bool', 1)  #625 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #625 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_62[0]  #625 (line in Coconut source)
                            if not _coconut_match_kwargs:  #625 (line in Coconut source)
                                _coconut_match_check_4 = True  #625 (line in Coconut source)
            if _coconut_match_check_4:  #625 (line in Coconut source)
                b = _coconut_match_set_name_b  #625 (line in Coconut source)

                return _coconut_tail_call_of(Right)(b)  #625 (line in Coconut source)

        if not _coconut_match_check_4:  #626 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #626 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #626 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #626 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #626 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_63  #626 (line in Coconut source)
                    if not _coconut_match_kwargs:  #626 (line in Coconut source)
                        _coconut_match_check_4 = True  #626 (line in Coconut source)
            if _coconut_match_check_4:  #626 (line in Coconut source)
                v = _coconut_match_set_name_v  #626 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Bool", "Bool", v)  #626 (line in Coconut source)

        if not _coconut_match_check_4:  #627 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #627 (line in Coconut source)
            if _coconut_match_args_len == 4:  #627 (line in Coconut source)
                if _coconut_match_args[0] == int:  #627 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3]  #627 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Number):  #627 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Number and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, Number, 'Number', 1)  #627 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #627 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_65[0]  #627 (line in Coconut source)
                            if not _coconut_match_kwargs:  #627 (line in Coconut source)
                                _coconut_match_check_4 = True  #627 (line in Coconut source)
            if _coconut_match_check_4:  #627 (line in Coconut source)
                n = _coconut_match_set_name_n  #627 (line in Coconut source)
                if (isinstance)(n, Scientific):  #631 (line in Coconut source)

                    return _coconut_tail_call_of(_bounded(n).__bind__)(_parse_integral)  #632 (line in Coconut source)
                else:  #631 (line in Coconut source)
                    _coconut_match_check_4 = False  #627 (line in Coconut source)

        if not _coconut_match_check_4:  #633 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #633 (line in Coconut source)
            if _coconut_match_args_len == 4:  #633 (line in Coconut source)
                if _coconut_match_args[0] == int:  #633 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[3]  #633 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, Number):  #633 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Number and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, Number, 'Number', 1)  #633 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #633 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_67[0]  #633 (line in Coconut source)
                            if not _coconut_match_kwargs:  #633 (line in Coconut source)
                                _coconut_match_check_4 = True  #633 (line in Coconut source)
            if _coconut_match_check_4:  #633 (line in Coconut source)
                n = _coconut_match_set_name_n  #633 (line in Coconut source)
                if (isinstance)(n, int) or n.is_integer():  #633 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(int(n))  #633 (line in Coconut source)
                else:  #633 (line in Coconut source)
                    _coconut_match_check_4 = False  #633 (line in Coconut source)

        if not _coconut_match_check_4:  #634 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #634 (line in Coconut source)
            if _coconut_match_args_len == 4:  #634 (line in Coconut source)
                if _coconut_match_args[0] == int:  #634 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[3]  #634 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, Number):  #634 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is Number and _coconut.len(_coconut_match_temp_68) == 1 else _coconut_match_data_fields(_coconut_match_temp_68, Number, 'Number', 1)  #634 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #634 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_69[0]  #634 (line in Coconut source)
                            if not _coconut_match_kwargs:  #634 (line in Coconut source)
                                _coconut_match_check_4 = True  #634 (line in Coconut source)
            if _coconut_match_check_4:  #634 (line in Coconut source)
                m = _coconut_match_set_name_m  #634 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #634 (line in Coconut source)
                    f"parsing Int failed, unexpected floating number {m}")  #635 (line in Coconut source)

        if not _coconut_match_check_4:  #637 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #637 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #637 (line in Coconut source)
                if _coconut_match_args[0] == int:  #637 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #637 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_70  #637 (line in Coconut source)
                    if not _coconut_match_kwargs:  #637 (line in Coconut source)
                        _coconut_match_check_4 = True  #637 (line in Coconut source)
            if _coconut_match_check_4:  #637 (line in Coconut source)
                v = _coconut_match_set_name_v  #637 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Int", "Number", v)  #637 (line in Coconut source)

        if not _coconut_match_check_4:  #638 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #638 (line in Coconut source)
            if _coconut_match_args_len == 4:  #638 (line in Coconut source)
                if _coconut_match_args[0] == float:  #638 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3]  #638 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Number):  #638 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Number and _coconut.len(_coconut_match_temp_71) == 1 else _coconut_match_data_fields(_coconut_match_temp_71, Number, 'Number', 1)  #638 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #638 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_72[0]  #638 (line in Coconut source)
                            if not _coconut_match_kwargs:  #638 (line in Coconut source)
                                _coconut_match_check_4 = True  #638 (line in Coconut source)
            if _coconut_match_check_4:  #638 (line in Coconut source)
                f = _coconut_match_set_name_f  #638 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(f))  #638 (line in Coconut source)


        if not _coconut_match_check_4:  #640 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #640 (line in Coconut source)
            if _coconut_match_args_len == 4:  #640 (line in Coconut source)
                if _coconut_match_args[0] == float:  #640 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[3]  #640 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Null):  #640 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Null and _coconut.len(_coconut_match_temp_73) == 0 else _coconut_match_data_fields(_coconut_match_temp_73, Null, 'Null', 0)  #640 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #640 (line in Coconut source)
                            if not _coconut_match_kwargs:  #640 (line in Coconut source)
                                _coconut_match_check_4 = True  #640 (line in Coconut source)
            if _coconut_match_check_4:  #640 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float("nan"))  #640 (line in Coconut source)

        if not _coconut_match_check_4:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #641 (line in Coconut source)
            if _coconut_match_args_len == 4:  #641 (line in Coconut source)
                if _coconut_match_args[0] == float:  #641 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[3]  #641 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_75, String):  #641 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is String and _coconut.len(_coconut_match_temp_75) == 1 else _coconut_match_data_fields(_coconut_match_temp_75, String, 'String', 1)  #641 (line in Coconut source)
                        if _coconut_match_temp_76 is not None:  #641 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_76[0]  #641 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut_match_temp_76[0]  #641 (line in Coconut source)
                            if not _coconut_match_kwargs:  #641 (line in Coconut source)
                                _coconut_match_check_4 = True  #641 (line in Coconut source)
            if _coconut_match_check_4:  #641 (line in Coconut source)
                _coconut_match_check_4 = False  #641 (line in Coconut source)
                if not _coconut_match_check_4:  #641 (line in Coconut source)
                    if _coconut_match_temp_77 == "+inf":  #641 (line in Coconut source)
                        _coconut_match_check_4 = True  #641 (line in Coconut source)

                if not _coconut_match_check_4:  #641 (line in Coconut source)
                    if _coconut_match_temp_77 == "-inf":  #641 (line in Coconut source)
                        _coconut_match_check_4 = True  #641 (line in Coconut source)

            if _coconut_match_check_4:  #641 (line in Coconut source)
                s = _coconut_match_set_name_s  #641 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(s))  #641 (line in Coconut source)

        if not _coconut_match_check_4:  #642 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #642 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #642 (line in Coconut source)
                if _coconut_match_args[0] == float:  #642 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #642 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_78  #642 (line in Coconut source)
                    if not _coconut_match_kwargs:  #642 (line in Coconut source)
                        _coconut_match_check_4 = True  #642 (line in Coconut source)
            if _coconut_match_check_4:  #642 (line in Coconut source)
                v = _coconut_match_set_name_v  #642 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #642 (line in Coconut source)

        if not _coconut_match_check_4:  #643 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #643 (line in Coconut source)
            if _coconut_match_args_len == 4:  #643 (line in Coconut source)
                if _coconut_match_args[0] == str:  #643 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[3]  #643 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_79, String):  #643 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is String and _coconut.len(_coconut_match_temp_79) == 1 else _coconut_match_data_fields(_coconut_match_temp_79, String, 'String', 1)  #643 (line in Coconut source)
                        if _coconut_match_temp_80 is not None:  #643 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_80[0]  #643 (line in Coconut source)
                            if not _coconut_match_kwargs:  #643 (line in Coconut source)
                                _coconut_match_check_4 = True  #643 (line in Coconut source)
            if _coconut_match_check_4:  #643 (line in Coconut source)
                text = _coconut_match_set_name_text  #643 (line in Coconut source)

                return _coconut_tail_call_of(Right)(text)  #643 (line in Coconut source)

        if not _coconut_match_check_4:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #644 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #644 (line in Coconut source)
                if _coconut_match_args[0] == str:  #644 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #644 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_81  #644 (line in Coconut source)
                    if not _coconut_match_kwargs:  #644 (line in Coconut source)
                        _coconut_match_check_4 = True  #644 (line in Coconut source)
            if _coconut_match_check_4:  #644 (line in Coconut source)
                v = _coconut_match_set_name_v  #644 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #644 (line in Coconut source)

        if not _coconut_match_check_4:  #645 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #645 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #645 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #645 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #645 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_82  #645 (line in Coconut source)
                if not _coconut_match_kwargs:  #645 (line in Coconut source)
                    _coconut_match_check_4 = True  #645 (line in Coconut source)
            if _coconut_match_check_4:  #645 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #645 (line in Coconut source)
                v = _coconut_match_set_name_v  #645 (line in Coconut source)
                if (_is_subclass)(origin, int):  #645 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_int_type)(origin, v)  #645 (line in Coconut source)
                else:  #645 (line in Coconut source)
                    _coconut_match_check_4 = False  #645 (line in Coconut source)

        if not _coconut_match_check_4:  #646 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #646 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #646 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #646 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #646 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #646 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #646 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_83  #646 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_84  #646 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_85  #646 (line in Coconut source)
                    if not _coconut_match_kwargs:  #646 (line in Coconut source)
                        _coconut_match_check_4 = True  #646 (line in Coconut source)
            if _coconut_match_check_4:  #646 (line in Coconut source)
                args = _coconut_match_set_name_args  #646 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #646 (line in Coconut source)
                v = _coconut_match_set_name_v  #646 (line in Coconut source)

                return _coconut_tail_call_of(_parse_union)(tp, args, v)  #646 (line in Coconut source)

        if not _coconut_match_check_4:  #647 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #647 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #647 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #647 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[3]  #647 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, Null):  #647 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_temp_86 if _coconut_type(_coconut_match_temp_86) is Null and _coconut.len(_coconut_match_temp_86) == 0 else _coconut_match_data_fields(_coconut_match_temp_86, Null, 'Null', 0)  #647 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #647 (line in Coconut source)
                        if not _coconut_match_kwargs:  #647 (line in Coconut source)
                            _coconut_match_check_4 = True  #647 (line in Coconut source)
            if _coconut_match_check_4:  #647 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #647 (line in Coconut source)
                if origin is Maybe or origin is Just:  #647 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #647 (line in Coconut source)
                else:  #647 (line in Coconut source)
                    _coconut_match_check_4 = False  #647 (line in Coconut source)

        if not _coconut_match_check_4:  #648 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #648 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #648 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #648 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #648 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #648 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_88  #648 (line in Coconut source)
                if not _coconut_match_kwargs:  #648 (line in Coconut source)
                    _coconut_match_check_4 = True  #648 (line in Coconut source)
            if _coconut_match_check_4:  #648 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #648 (line in Coconut source)
                args = _coconut_match_set_name_args  #648 (line in Coconut source)
                v = _coconut_match_set_name_v  #648 (line in Coconut source)
                if origin is Maybe or origin is Just:  #652 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Just, _parse(args[0] if args else T.Any, v))  #653 (line in Coconut source)
                else:  #652 (line in Coconut source)
                    _coconut_match_check_4 = False  #648 (line in Coconut source)

        if not _coconut_match_check_4:  #656 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #656 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #656 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #656 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #656 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[3]  #656 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_89, Object):  #656 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_89 if _coconut_type(_coconut_match_temp_89) is Object and _coconut.len(_coconut_match_temp_89) == 1 else _coconut_match_data_fields(_coconut_match_temp_89, Object, 'Object', 1)  #656 (line in Coconut source)
                        if _coconut_match_temp_90 is not None:  #656 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_90[0]  #656 (line in Coconut source)
                            if not _coconut_match_kwargs:  #656 (line in Coconut source)
                                _coconut_match_check_4 = True  #656 (line in Coconut source)
            if _coconut_match_check_4:  #656 (line in Coconut source)
                args = _coconut_match_set_name_args  #656 (line in Coconut source)
                items = _coconut_match_set_name_items  #656 (line in Coconut source)
                if len(items) == 1 and ("Left" in items or "Right" in items):  #660 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_either)(args, items)  #662 (line in Coconut source)
                else:  #660 (line in Coconut source)
                    _coconut_match_check_4 = False  #656 (line in Coconut source)

        if not _coconut_match_check_4:  #664 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #664 (line in Coconut source)
            if _coconut_match_args_len == 4:  #664 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #664 (line in Coconut source)
                    if not _coconut_match_kwargs:  #664 (line in Coconut source)
                        _coconut_match_check_4 = True  #664 (line in Coconut source)
            if _coconut_match_check_4:  #664 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #664 (line in Coconut source)
                    'parsing Either failed, expected an object with a single property "Left" or "Right"')  #665 (line in Coconut source)

        if not _coconut_match_check_4:  #667 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #667 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #667 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #667 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #667 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #667 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[2]  #667 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[3]  #667 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_91, Array):  #667 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut_match_temp_91 if _coconut_type(_coconut_match_temp_91) is Array and _coconut.len(_coconut_match_temp_91) == 1 else _coconut_match_data_fields(_coconut_match_temp_91, Array, 'Array', 1)  #667 (line in Coconut source)
                        if _coconut_match_temp_92 is not None:  #667 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_92[0]  #667 (line in Coconut source)
                            if not _coconut_match_kwargs:  #667 (line in Coconut source)
                                _coconut_match_check_4 = True  #667 (line in Coconut source)
            if _coconut_match_check_4:  #667 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #667 (line in Coconut source)
                args = _coconut_match_set_name_args  #667 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #667 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #667 (line in Coconut source)

                return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #672 (line in Coconut source)

        if not _coconut_match_check_4:  #673 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #673 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #673 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #673 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #673 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #673 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #673 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_93  #673 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_94  #673 (line in Coconut source)
                    if not _coconut_match_kwargs:  #673 (line in Coconut source)
                        _coconut_match_check_4 = True  #673 (line in Coconut source)
            if _coconut_match_check_4:  #673 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #673 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #673 (line in Coconut source)
                v = _coconut_match_set_name_v  #673 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #673 (line in Coconut source)

        if not _coconut_match_check_4:  #674 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #674 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #674 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #674 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #674 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[3]  #674 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Object):  #674 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_temp_95 if _coconut_type(_coconut_match_temp_95) is Object and _coconut.len(_coconut_match_temp_95) == 1 else _coconut_match_data_fields(_coconut_match_temp_95, Object, 'Object', 1)  #674 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #674 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_96[0]  #674 (line in Coconut source)
                        if not _coconut_match_kwargs:  #674 (line in Coconut source)
                            _coconut_match_check_4 = True  #674 (line in Coconut source)
            if _coconut_match_check_4:  #674 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #674 (line in Coconut source)
                args = _coconut_match_set_name_args  #674 (line in Coconut source)
                items = _coconut_match_set_name_items  #674 (line in Coconut source)
                if origin in _MAPPINGS:  #678 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #679 (line in Coconut source)

                else:  #678 (line in Coconut source)
                    _coconut_match_check_4 = False  #674 (line in Coconut source)

        if not _coconut_match_check_4:  #681 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #681 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #681 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #681 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1]  #681 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[3]  #681 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list) or _coconut.isinstance(_coconut_match_temp_97, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_97) == 2) and (  #681 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_98, Array)):  #684 (line in Coconut source)
                    _coconut_match_set_name_key_tp = _coconut_match_temp_97[0]  #681 (line in Coconut source)
                    _coconut_match_set_name_value_tp = _coconut_match_temp_97[1]  #681 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is Array and _coconut.len(_coconut_match_temp_98) == 1 else _coconut_match_data_fields(_coconut_match_temp_98, Array, 'Array', 1)  #681 (line in Coconut source)
                    if _coconut_match_temp_99 is not None:  #681 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_99[0]  #681 (line in Coconut source)
                        if not _coconut_match_kwargs:  #681 (line in Coconut source)
                            _coconut_match_check_4 = True  #681 (line in Coconut source)
            if _coconut_match_check_4:  #681 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #681 (line in Coconut source)
                key_tp = _coconut_match_set_name_key_tp  #681 (line in Coconut source)
                value_tp = _coconut_match_set_name_value_tp  #681 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #681 (line in Coconut source)
                if origin in _MAPPINGS and key_tp not in (str, int):  #685 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_97, _coconut.str_like_types)):  #681 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_as\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #681 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(elems)))  #687 (line in Coconut source)
                else:  #685 (line in Coconut source)
                    _coconut_match_check_4 = False  #681 (line in Coconut source)

        if not _coconut_match_check_4:  #688 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #688 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #688 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #688 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #688 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #688 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_100  #688 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_101  #688 (line in Coconut source)
                if not _coconut_match_kwargs:  #688 (line in Coconut source)
                    _coconut_match_check_4 = True  #688 (line in Coconut source)
            if _coconut_match_check_4:  #688 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #688 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #688 (line in Coconut source)
                v = _coconut_match_set_name_v  #688 (line in Coconut source)
                if origin in _MAPPINGS:  #692 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #693 (line in Coconut source)
                else:  #692 (line in Coconut source)
                    _coconut_match_check_4 = False  #688 (line in Coconut source)

        if not _coconut_match_check_4:  #694 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #694 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #694 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #694 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #694 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #694 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_102  #694 (line in Coconut source)
                if not _coconut_match_kwargs:  #694 (line in Coconut source)
                    _coconut_match_check_4 = True  #694 (line in Coconut source)
            if _coconut_match_check_4:  #694 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #694 (line in Coconut source)
                args = _coconut_match_set_name_args  #694 (line in Coconut source)
                v = _coconut_match_set_name_v  #694 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #698 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin, _parse(_wrapped(origin, args), v))  #699 (line in Coconut source)
                else:  #698 (line in Coconut source)
                    _coconut_match_check_4 = False  #694 (line in Coconut source)

        if not _coconut_match_check_4:  #700 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #700 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #700 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #700 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #700 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_103  #700 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_104  #700 (line in Coconut source)
                if not _coconut_match_kwargs:  #700 (line in Coconut source)
                    _coconut_match_check_4 = True  #700 (line in Coconut source)
            if _coconut_match_check_4:  #700 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #700 (line in Coconut source)
                v = _coconut_match_set_name_v  #700 (line in Coconut source)
                if _is_data(tp):  #700 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseJSON)(defaultOptions, tp, v)  #700 (line in Coconut source)
                else:  #700 (line in Coconut source)
                    _coconut_match_check_4 = False  #700 (line in Coconut source)

        if not _coconut_match_check_4:  #701 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #701 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #701 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #701 (line in Coconut source)
                if not _coconut_match_kwargs:  #701 (line in Coconut source)
                    _coconut_match_check_4 = True  #701 (line in Coconut source)
            if _coconut_match_check_4:  #701 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #701 (line in Coconut source)

                raise TypeError("no FromJSON instance for " + _type_name(tp))  #702 (line in Coconut source)



        if _coconut_match_check_4 is False:  #603 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as', _coconut_match_args, _coconut_match_kwargs)  #603 (line in Coconut source)




def _is_subclass(origin: T.Any, cls: type) -> bool:  #705 (line in Coconut source)
    return ((isinstance)(origin, type) and (issubclass)(origin, cls))  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #705 (line in Coconut source)


def _wrapped(newtype: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #710 (line in Coconut source)
    """The type that a newtype wraps."""  #711 (line in Coconut source)
    return (  #712 (line in Coconut source)
        (next)(  #715 (line in Coconut source)
        (iter)(  #714 (line in Coconut source)
        field_types(newtype, args).values())))  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #710 (line in Coconut source)


def _is_data(tp: T.Any) -> bool:  #719 (line in Coconut source)
    """Whether tp is a data type or a union."""  #720 (line in Coconut source)
    _coconut_where_origin_2 = type_parts(tp)[0]  #724 (line in Coconut source)


    return (  #721 (line in Coconut source)
        (hasattr)(_coconut_where_origin_2, "_fields") or (isinstance)(_coconut_where_origin_2, type) and bool(_cases(_coconut_where_origin_2)))  #722 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #719 (line in Coconut source)


if TYPE_CHECKING:  #727 (line in Coconut source)
    @_coconut_tco  #727 (line in Coconut source)
    def _bounded(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _coconut.typing.Union[int, float, Scientific]]:  #727 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #727 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #730 (line in Coconut source)
        if _coconut.isinstance(n, Scientific):  #730 (line in Coconut source)
            e = _coconut.fields_of(Scientific)(n)[1]  #730 (line in Coconut source)
            if abs(e) > 1024:  #730 (line in Coconut source)
                return Left(  #730 (line in Coconut source)
                    f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #731 (line in Coconut source)
        return Right(n)  #733 (line in Coconut source)


else:  #727 (line in Coconut source)
    @_coconut_tco  #727 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _coconut.typing.Union[int, float, Scientific]]'})  #727 (line in Coconut source)
    def _bounded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #727 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #727 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #727 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #727 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #727 (line in Coconut source)
        if not _coconut_match_check_5:  #730 (line in Coconut source)
            if _coconut_match_args_len == 1:  #730 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0]  #730 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_105, Scientific):  #730 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_fields(_coconut_match_temp_105, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #730 (line in Coconut source)
                    if _coconut_match_temp_106 is not None:  #730 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_106[1]  #730 (line in Coconut source)
                        if not _coconut_match_kwargs:  #730 (line in Coconut source)
                            _coconut_match_check_5 = True  #730 (line in Coconut source)
            if _coconut_match_check_5:  #730 (line in Coconut source)
                e = _coconut_match_set_name_e  #730 (line in Coconut source)
                if abs(e) > 1024:  #730 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #730 (line in Coconut source)
                        f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #731 (line in Coconut source)
                else:  #730 (line in Coconut source)
                    _coconut_match_check_5 = False  #730 (line in Coconut source)

        if not _coconut_match_check_5:  #733 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #733 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #733 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_107  #733 (line in Coconut source)
                if not _coconut_match_kwargs:  #733 (line in Coconut source)
                    _coconut_match_check_5 = True  #733 (line in Coconut source)
            if _coconut_match_check_5:  #733 (line in Coconut source)
                n = _coconut_match_set_name_n  #733 (line in Coconut source)

                return _coconut_tail_call_of(Right)(n)  #733 (line in Coconut source)



        if _coconut_match_check_5 is False:  #727 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounded', _coconut_match_args, _coconut_match_kwargs)  #727 (line in Coconut source)




@_coconut_tco  #736 (line in Coconut source)
def _parse_integral(n: T.Any) -> Either:  #736 (line in Coconut source)
    if isInteger(n):  #739 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(n))  #738 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"parsing Int failed, unexpected floating number {n}")  #740 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_integral)  #736 (line in Coconut source)


if TYPE_CHECKING:  #744 (line in Coconut source)
    @_coconut_tco  #744 (line in Coconut source)
    def _exact(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _Fraction]:  #744 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #744 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(Scientific, _coconut.typing.cast(Scientific, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #747 (line in Coconut source)
        if _coconut.is_instance(n, _coconut_case_instance_6):  #747 (line in Coconut source)
            _coconut_case_n_4 = n  #747 (line in Coconut source)
            return (fmap)(_Fraction, _bounded(_coconut_case_n_4))  #747 (line in Coconut source)
        return Right(_Fraction(str(n)))  #748 (line in Coconut source)


else:  #744 (line in Coconut source)
    @_coconut_tco  #744 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _Fraction]'})  #744 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #744 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #744 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #744 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #744 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #744 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #744 (line in Coconut source)
        if not _coconut_match_check_6:  #747 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #747 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #747 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #747 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_108, Scientific):  #747 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_108  #747 (line in Coconut source)
                    if not _coconut_match_kwargs:  #747 (line in Coconut source)
                        _coconut_match_check_6 = True  #747 (line in Coconut source)
            if _coconut_match_check_6:  #747 (line in Coconut source)
                n = _coconut_match_set_name_n  #747 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_Fraction, _bounded(n))  #747 (line in Coconut source)

        if not _coconut_match_check_6:  #748 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #748 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #748 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #748 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_109  #748 (line in Coconut source)
                if not _coconut_match_kwargs:  #748 (line in Coconut source)
                    _coconut_match_check_6 = True  #748 (line in Coconut source)
            if _coconut_match_check_6:  #748 (line in Coconut source)
                n = _coconut_match_set_name_n  #748 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(str(n)))  #748 (line in Coconut source)



        if _coconut_match_check_6 is False:  #744 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact', _coconut_match_args, _coconut_match_kwargs)  #744 (line in Coconut source)




@_coconut_tco  #751 (line in Coconut source)
def _parse_int_type(tp: T.Any, v: Value) -> Either:  #751 (line in Coconut source)
    """Natural, or one of the sized integers of Data.Int and Data.Word."""  #752 (line in Coconut source)
    return _coconut_tail_call_of(_parse(int, v).__bind__)(lambda n:  #753 (line in Coconut source)
        (lambda x: (  #754 (line in Coconut source)
            Right(x) if x is not None and int(x) == n  #755 (line in Coconut source)
            else Left(f"parsing {tp.__name__} failed, value is out of range: {n}")))(  #756 (line in Coconut source)
        (safe_call(tp, n)).result_or(None)))  #754 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_int_type)  #751 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #761 (line in Coconut source)
    """The first type that v can be, or else the error of the one that got the furthest into it."""  #762 (line in Coconut source)
    _coconut_where_results_0 = reiterable((_parse(a, v) for a in args))  #768 (line in Coconut source)


    if (__coconut_none_coalesce_2__ := next((r for r in _coconut_where_results_0 if (isinstance)(r, Right)), None)) is None:  #763 (line in Coconut source)
        return _coconut_tail_call_of(Left)(max(  #763 (line in Coconut source)
            (r.x for r in _coconut_where_results_0 if r.x.startswith((".", "["))),  #764 (line in Coconut source)
            key=lambda msg: len(_split_path(msg)[0]),  #765 (line in Coconut source)
            default=f"parsing {_type_name(tp)} failed, no alternative matched {_value_type_name(v)}"))  #766 (line in Coconut source)
    return __coconut_none_coalesce_2__  #763 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #761 (line in Coconut source)


@_coconut_tco  #771 (line in Coconut source)
def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #771 (line in Coconut source)
    if "Left" in items:  #773 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"])))  #772 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Right,  #776 (line in Coconut source)
        _at(  #774 (line in Coconut source)
            '.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"])))  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #771 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #780 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #781 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping, frozendict)  #782 (line in Coconut source)


if TYPE_CHECKING:  #785 (line in Coconut source)
    @_coconut_tco  #785 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #785 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #785 (line in Coconut source)

        _coconut_case_item_22 = origin  #794 (line in Coconut source)
        _coconut_case_item_23 = args  #794 (line in Coconut source)
        if _coconut.bool():  #794 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, _coconut.abc.Sequence)  #794 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_23) == 2  #794 (line in Coconut source)
            _coconut_case_item_24 = _coconut_case_item_23[1]  # pyright: ignore[reportGeneralTypeIssues]  #794 (line in Coconut source)
            elem_tp = _coconut_case_item_23[0]  # pyright: ignore[reportGeneralTypeIssues]  #794 (line in Coconut source)
            return ((fmap)(tuple, _parse_elems([elem_tp,] * len(elems), elems)))  #795 (line in Coconut source)
        _coconut_case_item_25 = origin  #797 (line in Coconut source)
        if _coconut.bool():  #797 (line in Coconut source)
            if args and len(args) != len(elems):  #797 (line in Coconut source)
                return Left(  #797 (line in Coconut source)
                    f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #798 (line in Coconut source)
        _coconut_case_item_26 = origin  #800 (line in Coconut source)
        if _coconut.bool():  #801 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #800 (line in Coconut source)
            return ((fmap)(tuple, _parse_elems(list(_coconut_case_args_1) or [T.Any,] * len(elems), elems)))  #801 (line in Coconut source)
        return (fmap)(  #803 (line in Coconut source)
            origin  #809 (line in Coconut source)
            if origin in (list, frozenset, set)  #810 (line in Coconut source)
            else list  #811 (line in Coconut source)
            if origin in _SEQUENCES  #812 (line in Coconut source)
            else frozenset,  #813 (line in Coconut source)
            _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #808 (line in Coconut source)


else:  #785 (line in Coconut source)
    @_coconut_tco  #785 (line in Coconut source)
    @_coconut_match_params('1 tp, origin, args, elems', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "elems": 'T.Tuple[Value, ...]', "return": 'Either'})  #785 (line in Coconut source)
    def _parse_array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #785 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #785 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #785 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #785 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #785 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #785 (line in Coconut source)
        if not _coconut_match_check_7:  #794 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #794 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #794 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #794 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_args[2]  #794 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #794 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list) or _coconut.isinstance(_coconut_match_temp_110, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_110) == 2) and (_coconut_match_temp_110[1] == Ellipsis):  #794 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_110[0]  #794 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_111  #794 (line in Coconut source)
                        if not _coconut_match_kwargs:  #794 (line in Coconut source)
                            _coconut_match_check_7 = True  #794 (line in Coconut source)
            if _coconut_match_check_7:  #794 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #794 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #794 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_110, _coconut.str_like_types)):  #794 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_array\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #794 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #795 (line in Coconut source)

        if not _coconut_match_check_7:  #797 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #797 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #797 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #797 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #797 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #797 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_112  #797 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_113  #797 (line in Coconut source)
                    if not _coconut_match_kwargs:  #797 (line in Coconut source)
                        _coconut_match_check_7 = True  #797 (line in Coconut source)
            if _coconut_match_check_7:  #797 (line in Coconut source)
                args = _coconut_match_set_name_args  #797 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #797 (line in Coconut source)
                if args and len(args) != len(elems):  #797 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #797 (line in Coconut source)
                        f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #798 (line in Coconut source)
                else:  #797 (line in Coconut source)
                    _coconut_match_check_7 = False  #797 (line in Coconut source)

        if not _coconut_match_check_7:  #800 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #800 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #800 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #800 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #800 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #800 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_114  #800 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_115  #800 (line in Coconut source)
                    if not _coconut_match_kwargs:  #800 (line in Coconut source)
                        _coconut_match_check_7 = True  #800 (line in Coconut source)
            if _coconut_match_check_7:  #800 (line in Coconut source)
                args = _coconut_match_set_name_args  #800 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #800 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #801 (line in Coconut source)

        if not _coconut_match_check_7:  #803 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #803 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #803 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #803 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #803 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #803 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_116  #803 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_117  #803 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_118  #803 (line in Coconut source)
                if not _coconut_match_kwargs:  #803 (line in Coconut source)
                    _coconut_match_check_7 = True  #803 (line in Coconut source)
            if _coconut_match_check_7:  #803 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #803 (line in Coconut source)
                args = _coconut_match_set_name_args  #803 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #803 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #808 (line in Coconut source)
                    origin  #809 (line in Coconut source)
                    if origin in (list, frozenset, set)  #810 (line in Coconut source)
                    else list  #811 (line in Coconut source)
                    if origin in _SEQUENCES  #812 (line in Coconut source)
                    else frozenset,  #813 (line in Coconut source)
                    _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #808 (line in Coconut source)



        if _coconut_match_check_7 is False:  #785 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array', _coconut_match_args, _coconut_match_kwargs)  #785 (line in Coconut source)




@_coconut_tco  #817 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #817 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at(f"[{i}]", _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #817 (line in Coconut source)


if TYPE_CHECKING:  #821 (line in Coconut source)
    @_coconut_tco  #821 (line in Coconut source)
    def fromJSONKey(tp: T.Any, key: str) -> Either:  #821 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #821 (line in Coconut source)

        _coconut_case_tp_5 = tp  #829 (line in Coconut source)
        if (defines)(type_parts(_coconut_case_tp_5)[0], "__parseJSONKey__"):  #831 (line in Coconut source)
            return method(type_parts(_coconut_case_tp_5)[0], "__parseJSONKey__")(key)  #832 (line in Coconut source)
        _coconut_case_item_27 = tp  #833 (line in Coconut source)
        if _coconut.bool():  #833 (line in Coconut source)
            return {"true": Right(True), "false": Right(False)}.get(  #833 (line in Coconut source)
                key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #834 (line in Coconut source)
        _coconut_case_tp_6 = _coconut_sentinel  #836 (line in Coconut source)
        if (_is_subclass)(_coconut_case_tp_6, int) or _coconut_case_tp_6 is float:  #836 (line in Coconut source)
            return (((fmap)(Right,  #838 (line in Coconut source)
                safe_call(_coconut_case_tp_6, key)))  #837 (line in Coconut source)
                .result_or(  #839 (line in Coconut source)
                    Left(  #840 (line in Coconut source)
                        f"parsing {_haskell_names.get(_coconut_case_tp_6, _coconut_case_tp_6.__name__)} failed, could not parse key {key!r}")))  #841 (line in Coconut source)
        _coconut_case_tp_7 = _coconut_sentinel  #845 (line in Coconut source)
        if (_is_subclass)(type_parts(_coconut_case_tp_7)[0], Wrapper):  #845 (line in Coconut source)
            return ((fmap)(type_parts(_coconut_case_tp_7)[0], fromJSONKey(_wrapped(*type_parts(_coconut_case_tp_7)), key)))  #846 (line in Coconut source)
        _coconut_case_tp_8 = _coconut_sentinel  #848 (line in Coconut source)
        if _is_data(_coconut_case_tp_8):  #848 (line in Coconut source)
            return _parse(_coconut_case_tp_8, String(key))  #848 (line in Coconut source)
        return Right(key)  #849 (line in Coconut source)


else:  #821 (line in Coconut source)
    @_coconut_tco  #821 (line in Coconut source)
    @_coconut_match_params('0 tp, key', {"tp": 'T.Any', "key": 'str', "return": 'Either'})  #821 (line in Coconut source)
    def fromJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #821 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #821 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #821 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #821 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #821 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #821 (line in Coconut source)
        if not _coconut_match_check_8:  #829 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #829 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #829 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #829 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #829 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_119  #829 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_120  #829 (line in Coconut source)
                if not _coconut_match_kwargs:  #829 (line in Coconut source)
                    _coconut_match_check_8 = True  #829 (line in Coconut source)
            if _coconut_match_check_8:  #829 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #829 (line in Coconut source)
                key = _coconut_match_set_name_key  #829 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__parseJSONKey__"):  #831 (line in Coconut source)

                    return _coconut_tail_call_of(method(type_parts(tp)[0], "__parseJSONKey__"))(key)  #832 (line in Coconut source)
                else:  #831 (line in Coconut source)
                    _coconut_match_check_8 = False  #829 (line in Coconut source)

        if not _coconut_match_check_8:  #833 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #833 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #833 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #833 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #833 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_121  #833 (line in Coconut source)
                    if not _coconut_match_kwargs:  #833 (line in Coconut source)
                        _coconut_match_check_8 = True  #833 (line in Coconut source)
            if _coconut_match_check_8:  #833 (line in Coconut source)
                key = _coconut_match_set_name_key  #833 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(  #833 (line in Coconut source)
                    key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #834 (line in Coconut source)

        if not _coconut_match_check_8:  #836 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #836 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #836 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #836 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #836 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_122  #836 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_123  #836 (line in Coconut source)
                if not _coconut_match_kwargs:  #836 (line in Coconut source)
                    _coconut_match_check_8 = True  #836 (line in Coconut source)
            if _coconut_match_check_8:  #836 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #836 (line in Coconut source)
                key = _coconut_match_set_name_key  #836 (line in Coconut source)
                if (_is_subclass)(tp, int) or tp is float:  #836 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right,  #838 (line in Coconut source)
                        safe_call(tp, key)))  #837 (line in Coconut source)
                        .result_or)(  #839 (line in Coconut source)
                            Left(  #840 (line in Coconut source)
                                f"parsing {_haskell_names.get(tp, tp.__name__)} failed, could not parse key {key!r}"))  #841 (line in Coconut source)
                else:  #836 (line in Coconut source)
                    _coconut_match_check_8 = False  #836 (line in Coconut source)

        if not _coconut_match_check_8:  #845 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #845 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #845 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #845 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #845 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_124  #845 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_125  #845 (line in Coconut source)
                if not _coconut_match_kwargs:  #845 (line in Coconut source)
                    _coconut_match_check_8 = True  #845 (line in Coconut source)
            if _coconut_match_check_8:  #845 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #845 (line in Coconut source)
                key = _coconut_match_set_name_key  #845 (line in Coconut source)
                if (_is_subclass)(type_parts(tp)[0], Wrapper):  #845 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type_parts(tp)[0], fromJSONKey(_wrapped(*type_parts(tp)), key))  #846 (line in Coconut source)
                else:  #845 (line in Coconut source)
                    _coconut_match_check_8 = False  #845 (line in Coconut source)

        if not _coconut_match_check_8:  #848 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #848 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #848 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #848 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #848 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_126  #848 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_127  #848 (line in Coconut source)
                if not _coconut_match_kwargs:  #848 (line in Coconut source)
                    _coconut_match_check_8 = True  #848 (line in Coconut source)
            if _coconut_match_check_8:  #848 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #848 (line in Coconut source)
                key = _coconut_match_set_name_key  #848 (line in Coconut source)
                if _is_data(tp):  #848 (line in Coconut source)

                    return _coconut_tail_call_of(_parse)(tp, String(key))  #848 (line in Coconut source)
                else:  #848 (line in Coconut source)
                    _coconut_match_check_8 = False  #848 (line in Coconut source)

        if not _coconut_match_check_8:  #849 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #849 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #849 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #849 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_128  #849 (line in Coconut source)
                if not _coconut_match_kwargs:  #849 (line in Coconut source)
                    _coconut_match_check_8 = True  #849 (line in Coconut source)
            if _coconut_match_check_8:  #849 (line in Coconut source)
                key = _coconut_match_set_name_key  #849 (line in Coconut source)

                return _coconut_tail_call_of(Right)(key)  #849 (line in Coconut source)



        if _coconut_match_check_8 is False:  #821 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromJSONKey', _coconut_match_args, _coconut_match_kwargs)  #821 (line in Coconut source)




_haskell_names = {int: "Int", float: "Double"}  #852 (line in Coconut source)


@_coconut_tco  #855 (line in Coconut source)
def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #855 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #860 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #861 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(dict, _sequence(  #856 (line in Coconut source)
        (_at(_key_path(k), (_both)(fromJSONKey(_coconut_where_key_tp_0, k), _parse(_coconut_where_value_tp_0, item)))  #857 (line in Coconut source)
        for k, item in items.items())))  #858 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #855 (line in Coconut source)


@_coconut_tco  #864 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #864 (line in Coconut source)
    if (isinstance)(a, Left):  #865 (line in Coconut source)
        return a  #865 (line in Coconut source)
    if (isinstance)(b, Left):  #865 (line in Coconut source)
        return b  #865 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #864 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #868 (line in Coconut source)

@_coconut_tco  #872 (line in Coconut source)
def genericParseJSON(opts: Options, tp: TypeForm[_coconut_typevar_A_1], v: Value) -> Either[str, _coconut_typevar_A_1]:  #868 (line in Coconut source)
    """
    genericParseJSON :: (Generic a, GFromJSON (Rep a)) => Options -> Value -> Parser a
    -- parses a data type, or a union, as opts say
    """  #872 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_1 = type_parts(tp)  #878 (line in Coconut source)


    if (hasattr)(_coconut_where_origin_3, "_fields") and not opts.tagSingleConstructors:  #875 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(opts, _coconut_where_origin_3, _coconut_where_args_1, _coconut_where_origin_3, v)  #874 (line in Coconut source)
    return _coconut_tail_call_of(_parse_variant)(opts, _coconut_where_origin_3, _coconut_where_args_1, _cases(_coconut_where_origin_3) or (_coconut_where_origin_3,), v)  #876 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseJSON)  #868 (line in Coconut source)


@_coconut_tco  #881 (line in Coconut source)
def _parse_data(  #881 (line in Coconut source)
    opts: Options,  #882 (line in Coconut source)
    cls: T.Any,  #883 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #884 (line in Coconut source)
    owner: T.Any,  #885 (line in Coconut source)
    v: Value  #886 (line in Coconut source)
    ) -> Either:  #887 (line in Coconut source)
    """A data type (or a variant of the union owner) from an Object of its fields."""  #888 (line in Coconut source)
    types = field_types(cls, args, owner)  #889 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(types) == 1 and _variant_base(cls) is None:  #890 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, _parse(types[cls._fields[0]], v))  #891 (line in Coconut source)
    if not (isinstance)(v, Object):  #892 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #893 (line in Coconut source)
    unknown = v.items.keys() - {  #894 (line in Coconut source)
        *map(opts.fieldLabelModifier, types), _tag_field(opts.sumEncoding)}  #895 (line in Coconut source)
    if opts.rejectUnknownFields and unknown:  #897 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #898 (line in Coconut source)
            f"parsing {cls.__name__} failed, unknown fields: {sorted(unknown)!r}")  #899 (line in Coconut source)
    fields = (_parse_field(opts, cls, tp, v.items, name) for name, tp in types.items())  #901 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda values: cls(*values), _sequence(fields))  #902 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #881 (line in Coconut source)


def _tag_field(encoding: SumEncoding) -> _coconut.typing.Optional[str]:  #905 (line in Coconut source)
    return (encoding.tagFieldName if (isinstance)(encoding, TaggedObject) else None)  #906 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_field)  #905 (line in Coconut source)


@_coconut_tco  #910 (line in Coconut source)
def _parse_field(  #910 (line in Coconut source)
    opts: Options,  #911 (line in Coconut source)
    cls: T.Any,  #912 (line in Coconut source)
    tp: T.Any,  #913 (line in Coconut source)
    items: T.Mapping[str, Value],  #914 (line in Coconut source)
    name: str  #915 (line in Coconut source)
    ) -> Either:  #916 (line in Coconut source)
    """The field called name (of type tp) of a cls, from the items of an Object."""  #917 (line in Coconut source)
    label = opts.fieldLabelModifier(name)  #918 (line in Coconut source)
    if label in items:  #919 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(label), _parse(tp, items[label]))  #920 (line in Coconut source)
    if name in cls._field_defaults:  #921 (line in Coconut source)
        return _coconut_tail_call_of(Right)(cls._field_defaults[name])  #922 (line in Coconut source)
    if opts.allowOmittedFields and _is_optional(tp):  #923 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(T.Any, omittedField(tp)).x)  #924 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'parsing {cls.__name__} failed, key "{label}" not found')  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #910 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #928 (line in Coconut source)

@_coconut_tco  #932 (line in Coconut source)
def omittedField(tp: TypeForm[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #928 (line in Coconut source)
    """
    omittedField :: FromJSON a => Maybe a
    -- what a missing field of type tp is, if it can be missing
    """  #932 (line in Coconut source)
    if not _is_optional(tp):  #935 (line in Coconut source)
        return nothing  #935 (line in Coconut source)
    return _coconut_tail_call_of(Just)(T.cast(T.Any, nothing if type_parts(tp)[0] in (Maybe, Just) else None))  #936 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omittedField)  #928 (line in Coconut source)


@_coconut_tco  #940 (line in Coconut source)
def _parse_variant(  #940 (line in Coconut source)
    opts: Options,  #941 (line in Coconut source)
    base: T.Any,  #942 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #943 (line in Coconut source)
    classes: T.Tuple[T.Any, ...],  #944 (line in Coconut source)
    v: Value  #945 (line in Coconut source)
    ) -> Either:  #946 (line in Coconut source)
    """A union, by the name of its variant, however opts say that's written."""  #947 (line in Coconut source)
    variants = {opts.constructorTagModifier(cls.__name__): cls for cls in classes}  #948 (line in Coconut source)
    if (  #949 (line in Coconut source)
        opts.allNullaryToStringTag  #950 (line in Coconut source)
        and _all_nullary(base)  #951 (line in Coconut source)
        and (isinstance)(v, String)  #952 (line in Coconut source)
        and v.text in variants):  #953 (line in Coconut source)
        return _coconut_tail_call_of(Right)(variants[v.text]())  #955 (line in Coconut source)
    if (isinstance)(opts.sumEncoding, UntaggedValue):  #956 (line in Coconut source)
        return _coconut_tail_call_of(_parse_untagged)(opts, base, args, variants, v)  #957 (line in Coconut source)
    _coconut_case_match_to_4 = _untag(opts.sumEncoding, v)  #958 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #959 (line in Coconut source)
    if TYPE_CHECKING:  #959 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #959 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #959 (line in Coconut source)
        name = _coconut_sentinel  #959 (line in Coconut source)
        contents = _coconut_sentinel  #959 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #959 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_4[0]  #959 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_case_match_to_4[1]  #959 (line in Coconut source)
        _coconut_case_match_check_4 = True  #959 (line in Coconut source)
    if _coconut_case_match_check_4:  #959 (line in Coconut source)
        name = _coconut_match_set_name_name  #959 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #959 (line in Coconut source)
    if _coconut_case_match_check_4 and not (name in variants):  #959 (line in Coconut source)
        _coconut_case_match_check_4 = False  #959 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #959 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (name, contents) if name in variants:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #959 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #959 (line in Coconut source)
        if TYPE_CHECKING:  #959 (line in Coconut source)
            assert name in variants  #959 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(  #960 (line in Coconut source)
            opts,  #961 (line in Coconut source)
            variants[name],  #962 (line in Coconut source)
            args,  #963 (line in Coconut source)
            base,  #964 (line in Coconut source)
            contents if variants[name]._fields else emptyObject)  #965 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #967 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #968 (line in Coconut source)
            f"parsing {base.__name__} failed, expected one of the tags {sorted(variants)!r}")  #969 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #940 (line in Coconut source)


if TYPE_CHECKING:  #973 (line in Coconut source)
    def _untag(encoding: SumEncoding, v: Value) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]:  #973 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #973 (line in Coconut source)

        if _coconut.isinstance(encoding, TaggedObject) and _coconut.isinstance(v,  #977 (line in Coconut source)
            Object):  #978 (line in Coconut source)
            tag = encoding.tagFieldName  #978 (line in Coconut source)
            _coconut_case_items_2 = v.items  #978 (line in Coconut source)
            if tag in _coconut_case_items_2 and (isinstance)(_coconut_case_items_2[tag], String):  #978 (line in Coconut source)
                return (_coconut_case_items_2[tag].text, Object(_coconut_case_items_2))  #980 (line in Coconut source)
        if _coconut.isinstance(encoding, ObjectWithSingleField) and _coconut.isinstance(v,  #982 (line in Coconut source)
            Object):  #983 (line in Coconut source)
            _coconut_case_items_3 = v.items  #983 (line in Coconut source)
            if len(_coconut_case_items_3) == 1:  #983 (line in Coconut source)
                return tuple(_coconut_case_items_3.items())[0]  #984 (line in Coconut source)
        if _coconut.isinstance(encoding, TwoElemArray) and _coconut.isinstance(v, Array) and _coconut.isinstance(v.elems, _coconut.abc.Sequence) and not _coconut.isinstance(v.elems, (_coconut.str, _coconut.bytes)) and _coconut.len(v.elems) == 2 and _coconut.bool():  #985 (line in Coconut source)
            _coconut_case_item_28 = v.elems[0]  # pyright: ignore[reportGeneralTypeIssues]  #985 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, String)  #985 (line in Coconut source)
            name = _coconut_case_item_28.text  #985 (line in Coconut source)
            contents = v.elems[1]  # pyright: ignore[reportGeneralTypeIssues]  #985 (line in Coconut source)
            return (name, contents)  #985 (line in Coconut source)
        return None  #986 (line in Coconut source)


else:  #973 (line in Coconut source)
    @_coconut_match_params('2 encoding, v', {"encoding": 'SumEncoding', "v": 'Value', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]'})  #973 (line in Coconut source)
    def _untag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #973 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #973 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #973 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #973 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #973 (line in Coconut source)
        if not _coconut_match_check_9:  #976 (line in Coconut source)
            if _coconut_match_args_len == 2:  #976 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0]  #976 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1]  #976 (line in Coconut source)
                if (  #976 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_129, TaggedObject)) and (_coconut.isinstance(_coconut_match_temp_130, Object)):  #977 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_temp_129 if _coconut_type(_coconut_match_temp_129) is TaggedObject and _coconut.len(_coconut_match_temp_129) == 2 else _coconut_match_data_fields(_coconut_match_temp_129, TaggedObject, 'TaggedObject', 2)  #976 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_temp_130 if _coconut_type(_coconut_match_temp_130) is Object and _coconut.len(_coconut_match_temp_130) == 1 else _coconut_match_data_fields(_coconut_match_temp_130, Object, 'Object', 1)  #976 (line in Coconut source)
                    if (_coconut_match_temp_131 is not None) and (_coconut_match_temp_132 is not None):  #976 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_131[0]  #976 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_132[0]  #976 (line in Coconut source)
                        if not _coconut_match_kwargs:  #976 (line in Coconut source)
                            _coconut_match_check_9 = True  #976 (line in Coconut source)
            if _coconut_match_check_9:  #976 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #976 (line in Coconut source)
                items = _coconut_match_set_name_items  #976 (line in Coconut source)
                if tag in items and (isinstance)(items[tag], String):  #978 (line in Coconut source)

                    return (items[tag].text, Object(items))  #980 (line in Coconut source)
                else:  #978 (line in Coconut source)
                    _coconut_match_check_9 = False  #976 (line in Coconut source)

        if not _coconut_match_check_9:  #981 (line in Coconut source)
            if _coconut_match_args_len == 2:  #981 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[0]  #981 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[1]  #981 (line in Coconut source)
                if (  #981 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_133, ObjectWithSingleField)) and (_coconut.isinstance(_coconut_match_temp_134, Object)):  #982 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_temp_133 if _coconut_type(_coconut_match_temp_133) is ObjectWithSingleField and _coconut.len(_coconut_match_temp_133) == 0 else _coconut_match_data_fields(_coconut_match_temp_133, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #981 (line in Coconut source)
                    _coconut_match_temp_136 = _coconut_match_temp_134 if _coconut_type(_coconut_match_temp_134) is Object and _coconut.len(_coconut_match_temp_134) == 1 else _coconut_match_data_fields(_coconut_match_temp_134, Object, 'Object', 1)  #981 (line in Coconut source)
                    if (_coconut_match_temp_135 is not None) and (_coconut_match_temp_136 is not None):  #981 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_136[0]  #981 (line in Coconut source)
                        if not _coconut_match_kwargs:  #981 (line in Coconut source)
                            _coconut_match_check_9 = True  #981 (line in Coconut source)
            if _coconut_match_check_9:  #981 (line in Coconut source)
                items = _coconut_match_set_name_items  #981 (line in Coconut source)
                if len(items) == 1:  #983 (line in Coconut source)

                    return tuple(items.items())[0]  #984 (line in Coconut source)
                else:  #983 (line in Coconut source)
                    _coconut_match_check_9 = False  #981 (line in Coconut source)

        if not _coconut_match_check_9:  #985 (line in Coconut source)
            if _coconut_match_args_len == 2:  #985 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[0]  #985 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[1]  #985 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_137, TwoElemArray)) and (_coconut.isinstance(_coconut_match_temp_138, Array)):  #985 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_temp_137 if _coconut_type(_coconut_match_temp_137) is TwoElemArray and _coconut.len(_coconut_match_temp_137) == 0 else _coconut_match_data_fields(_coconut_match_temp_137, TwoElemArray, 'TwoElemArray', 0)  #985 (line in Coconut source)
                    _coconut_match_temp_140 = _coconut_match_temp_138 if _coconut_type(_coconut_match_temp_138) is Array and _coconut.len(_coconut_match_temp_138) == 1 else _coconut_match_data_fields(_coconut_match_temp_138, Array, 'Array', 1)  #985 (line in Coconut source)
                    if (_coconut_match_temp_139 is not None) and (_coconut_match_temp_140 is not None):  #985 (line in Coconut source)
                        _coconut_match_temp_141 = _coconut_match_temp_140[0]  #985 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_141, _coconut.list) or _coconut.isinstance(_coconut_match_temp_141, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_141) == 2):  #985 (line in Coconut source)
                            _coconut_match_temp_142 = _coconut_match_temp_141[0]  #985 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_141[1]  #985 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_142, String):  #985 (line in Coconut source)
                                _coconut_match_temp_143 = _coconut_match_temp_142 if _coconut_type(_coconut_match_temp_142) is String and _coconut.len(_coconut_match_temp_142) == 1 else _coconut_match_data_fields(_coconut_match_temp_142, String, 'String', 1)  #985 (line in Coconut source)
                                if _coconut_match_temp_143 is not None:  #985 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_143[0]  #985 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #985 (line in Coconut source)
                                        _coconut_match_check_9 = True  #985 (line in Coconut source)
            if _coconut_match_check_9:  #985 (line in Coconut source)
                name = _coconut_match_set_name_name  #985 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #985 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_141, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_141, _coconut.str_like_types)):  #985 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _untag\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #985 (line in Coconut source)

                return (name, contents)  #985 (line in Coconut source)

        if not _coconut_match_check_9:  #986 (line in Coconut source)
            if _coconut_match_args_len == 2:  #986 (line in Coconut source)
                if not _coconut_match_kwargs:  #986 (line in Coconut source)
                    _coconut_match_check_9 = True  #986 (line in Coconut source)
            if _coconut_match_check_9:  #986 (line in Coconut source)

                return None  #986 (line in Coconut source)



        if _coconut_match_check_9 is False:  #973 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _untag', _coconut_match_args, _coconut_match_kwargs)  #973 (line in Coconut source)




@_coconut_tco  #989 (line in Coconut source)
def _parse_untagged(  #989 (line in Coconut source)
    opts: Options,  #990 (line in Coconut source)
    base: T.Any,  #991 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #992 (line in Coconut source)
    variants: T.Mapping[str, T.Any],  #993 (line in Coconut source)
    v: Value  #994 (line in Coconut source)
    ) -> Either:  #995 (line in Coconut source)
    """The first variant that v can be."""  #996 (line in Coconut source)
    _coconut_where_results_1 = (  #1000 (line in Coconut source)
        _parse_data(opts, cls, args, base, v) if cls._fields  #1001 (line in Coconut source)
        else Right(cls()) if v == String(name) else Left(name)  #1002 (line in Coconut source)
        for name, cls in variants.items())  #1003 (line in Coconut source)
    _coconut_where_successes_0 = (result for result in _coconut_where_results_1 if (isinstance)(result, Right))  #1005 (line in Coconut source)


    if (__coconut_none_coalesce_3__ := next(_coconut_where_successes_0, None)) is None:  #997 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #997 (line in Coconut source)
            f"parsing {base.__name__} failed, no variant matched {_value_type_name(v)}")  #998 (line in Coconut source)
    return __coconut_none_coalesce_3__  #997 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_untagged)  #989 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #1011 (line in Coconut source)
class _Deriver(T.Protocol):  #1008 (line in Coconut source)
    """A decorator that returns the type it's given."""  #1009 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_3, /) -> _coconut_typevar_A_3:  #1011 (line in Coconut source)
        ...  #1011 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #1011 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1011 (line in Coconut source)

def deriveJSON(opts: Options) -> _Deriver:  #1014 (line in Coconut source)
    """
    deriveJSON :: Options -> Name -> Q [Dec]
    -- (from Data.Aeson.TH) a decorator for a data type, or a function to
    --  call on a union, that makes it convert to and from JSON as opts say:
    --      instance ToJSON a where toJSON = genericToJSON opts
    --      instance FromJSON a where parseJSON = genericParseJSON opts
    """  #1021 (line in Coconut source)
    return _coconut_partial(_derive_json, opts)  #1022 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveJSON)  #1014 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #1025 (line in Coconut source)

def _derive_json(opts: Options, tp: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #1025 (line in Coconut source)
    @instance(tp)  #1026 (line in Coconut source)
    class _Derived():  #1027 (line in Coconut source)
        @_coconut_tco  #1028 (line in Coconut source)
        def __toJSON__(self) -> Value:  #1028 (line in Coconut source)
            return _coconut_tail_call_of(genericToJSON)(opts, self)  #1028 (line in Coconut source)

# (for whatever else follows from them, such as a schema)

        @staticmethod  #1031 (line in Coconut source)
        def __jsonOptions__() -> Options:  #1032 (line in Coconut source)
            return opts  #1032 (line in Coconut source)


        @classmethod  #1034 (line in Coconut source)
        @_coconut_tco  #1035 (line in Coconut source)
        def __parseJSON__(cls, v: Value, *args: T.Any) -> Either:  #1035 (line in Coconut source)
            return _coconut_tail_call_of(genericParseJSON)(opts, T.cast(T.Any, cls)[args] if args else cls, v)  #1036 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Value": lambda: Value, "Options": lambda: Options, "T": lambda: T, "Either": lambda: Either})  #1036 (line in Coconut source)

    return tp  #1038 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_json)  #1025 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #1041 (line in Coconut source)

@_coconut_tco  #1044 (line in Coconut source)
def fromJSON(tp: TypeForm[_coconut_typevar_A_5], v: Value) -> Result[_coconut_typevar_A_5]:  #1041 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #1044 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #1045 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #1041 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #1048 (line in Coconut source)

@_coconut_tco  #1052 (line in Coconut source)
def parseJSON(tp: TypeForm[_coconut_typevar_A_6], v: Value) -> Either[str, _coconut_typevar_A_6]:  #1048 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #1052 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #1053 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #1048 (line in Coconut source)


@_coconut_tco  #1056 (line in Coconut source)
def _float_or_exact(s: str) -> _coconut.typing.Union[float, Scientific]:  #1056 (line in Coconut source)
    """The number that s is, as a float if that has the same digits."""  #1057 (line in Coconut source)
    near = float(s)  #1058 (line in Coconut source)
# (every number of up to 15 digits does)
    if len(s) <= 16 and 1e-300 < abs(near) < 1e300:  #1060 (line in Coconut source)
        return near  #1061 (line in Coconut source)
    exact = T.cast(Just[Scientific], _from_text(s)).x  #1062 (line in Coconut source)
    if near == 0 and not exact:  #1063 (line in Coconut source)
        return near  #1063 (line in Coconut source)
    return _coconut_tail_call_of(_simplest)(exact)  #1063 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_or_exact)  #1056 (line in Coconut source)


@_coconut_tco  #1066 (line in Coconut source)
def _loads(s: _coconut.typing.Union[bytes, str]) -> Either[str, Value]:  #1066 (line in Coconut source)
    """The Value for some JSON, or what's wrong with it."""  #1067 (line in Coconut source)
    try:  #1068 (line in Coconut source)
        plain = _json.loads(s, parse_constant=_no_constant, parse_float=_float_or_exact)  #1069 (line in Coconut source)
    except ValueError as err:  #1070 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #1071 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_from_plain(plain))  #1072 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loads)  #1066 (line in Coconut source)


def _no_constant(name: str) -> T.NoReturn:  #1075 (line in Coconut source)
    raise ValueError(f"{name} isn't JSON")  #1076 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_constant)  #1075 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #1079 (line in Coconut source)

@_coconut_tco  #1082 (line in Coconut source)
def eitherDecode(tp: TypeForm[_coconut_typevar_A_7], s: _coconut.typing.Union[bytes, str]) -> Either[str, _coconut_typevar_A_7]:  #1079 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #1082 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_loads(s).__bind__(_coconut_partial(_parse, tp)))  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #1079 (line in Coconut source)


@_coconut_tco  #1086 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #1086 (line in Coconut source)
# aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #1088 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #1088 (line in Coconut source)
    return result  #1088 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #1086 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #1091 (line in Coconut source)

@_coconut_tco  #1094 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_8], s: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_A_8]:  #1091 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #1094 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #1095 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #1091 (line in Coconut source)


decodeStrict = decode  #1098 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #1099 (line in Coconut source)
decodeStrictText = decode  #1100 (line in Coconut source)
eitherDecodeStrictText = eitherDecode  #1101 (line in Coconut source)
# (the versions with a prime parse eagerly, as these always do)
decode_ = decode  #1103 (line in Coconut source)
eitherDecode_ = eitherDecode  #1104 (line in Coconut source)
decodeStrict_ = decode  #1105 (line in Coconut source)
eitherDecodeStrict_ = eitherDecode  #1106 (line in Coconut source)


class AesonException(Exception):  #1109 (line in Coconut source)
    """
    newtype AesonException = AesonException String
    -- what throwDecode throws
    """  #1113 (line in Coconut source)


@_coconut_tco  #1116 (line in Coconut source)
def throwDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> T.Any:  #1116 (line in Coconut source)
    """
    throwDecode :: (FromJSON a, MonadThrow m) => ByteString -> m a
    """  #1119 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: pure(r.x) if (isinstance)(r, Right) else throwM(AesonException(r.x)))))(eitherDecode(tp, s))  #1120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwDecode)  #1116 (line in Coconut source)


throwDecodeStrict = throwDecode  #1125 (line in Coconut source)
throwDecodeStrictText = throwDecode  #1126 (line in Coconut source)


@_coconut_tco  #1129 (line in Coconut source)
def encodeFile(path: str, x: T.Any) -> IO[Unit]:  #1129 (line in Coconut source)
    """
    encodeFile :: ToJSON a => FilePath -> a -> IO ()
    """  #1132 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, encode(x)))  #1133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #1129 (line in Coconut source)


def _write_file(path: str, contents: bytes) -> Unit:  #1136 (line in Coconut source)
    with open(path, "wb") as handle:  #1137 (line in Coconut source)
        handle.write(contents)  #1138 (line in Coconut source)
    return ()  #1139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #1136 (line in Coconut source)


def _read_file(path: str) -> bytes:  #1142 (line in Coconut source)
    with open(path, "rb") as handle:  #1143 (line in Coconut source)
        return handle.read()  #1144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #1142 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #1147 (line in Coconut source)

@_coconut_tco  #1150 (line in Coconut source)
def decodeFileStrict(tp: TypeForm[_coconut_typevar_A_9], path: str) -> IO[Maybe[_coconut_typevar_A_9]]:  #1147 (line in Coconut source)
    """
    decodeFileStrict :: FromJSON a => FilePath -> IO (Maybe a)
    """  #1150 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: decode(tp, _read_file(path)))  #1151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileStrict)  #1147 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #1154 (line in Coconut source)

@_coconut_tco  #1157 (line in Coconut source)
def eitherDecodeFileStrict(tp: TypeForm[_coconut_typevar_A_10], path: str) -> IO[Either[str, _coconut_typevar_A_10]]:  #1154 (line in Coconut source)
    """
    eitherDecodeFileStrict :: FromJSON a => FilePath -> IO (Either String a)
    """  #1157 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: eitherDecode(tp, _read_file(path)))  #1158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecodeFileStrict)  #1154 (line in Coconut source)


decodeFileStrict_ = decodeFileStrict  #1161 (line in Coconut source)
eitherDecodeFileStrict_ = eitherDecodeFileStrict  #1162 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #1168 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #1168 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #1171 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #1168 (line in Coconut source)


@_coconut_tco  #1175 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #1175 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #1178 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #1179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #1175 (line in Coconut source)


@_coconut_tco  #1182 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #1182 (line in Coconut source)
    if (isinstance)(v, kind):  #1183 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #1183 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #1183 (line in Coconut source)
        f"parsing {name} failed, expected {kind.__name__}, but encountered {_value_type_name(v)}")  #1184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #1182 (line in Coconut source)


@_coconut_tco  #1188 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #1188 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #1191 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #1192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #1188 (line in Coconut source)


@_coconut_tco  #1195 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #1195 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #1198 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #1199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #1195 (line in Coconut source)


@_coconut_tco  #1202 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #1202 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #1205 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #1206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #1202 (line in Coconut source)


@_coconut_tco  #1209 (line in Coconut source)
def withScientific(  #1209 (line in Coconut source)
    name: str,  #1210 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Union[int, float, Scientific]], Either],  #1211 (line in Coconut source)
    v: Value  #1212 (line in Coconut source)
    ) -> Either:  #1213 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #1216 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #1217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #1209 (line in Coconut source)


@_coconut_tco  #1220 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #1220 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #1223 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #1224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #1220 (line in Coconut source)


@_coconut_tco  #1227 (line in Coconut source)
def withEmbeddedJSON(name: str, func: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1227 (line in Coconut source)
    """
    withEmbeddedJSON :: String -> (Value -> Parser a) -> Value -> Parser a
    -- for a String that itself holds JSON
    """  #1231 (line in Coconut source)
    return _coconut_tail_call_of(withText)(name, lambda s: _loads(s).__bind__(func), v)  #1232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEmbeddedJSON)  #1227 (line in Coconut source)


@_coconut_tco  #1235 (line in Coconut source)
def typeMismatch(expected: str, v: Value) -> Either:  #1235 (line in Coconut source)
    """
    typeMismatch :: String -> Value -> Parser a
    -- fails, saying what kind of JSON value was expected instead of v
    """  #1239 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"expected {expected}, but encountered {_value_type_name(v)}")  #1240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeMismatch)  #1235 (line in Coconut source)


@_coconut_tco  #1243 (line in Coconut source)
def unexpected(v: Value) -> Either:  #1243 (line in Coconut source)
    """
    unexpected :: Value -> Parser a
    """  #1246 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"unexpected {_value_type_name(v)}")  #1247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #1243 (line in Coconut source)


@_coconut_tco  #1250 (line in Coconut source)
def parseFail(msg: str) -> Either:  #1250 (line in Coconut source)
    """
    parseFail :: String -> Parser a
    """  #1253 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #1254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFail)  #1250 (line in Coconut source)


@_coconut_tco  #1257 (line in Coconut source)
def modifyFailure(func: _coconut.typing.Callable[[str], str], parser: Either) -> Either:  #1257 (line in Coconut source)
    """
    modifyFailure :: (String -> String) -> Parser a -> Parser a
    -- changes the message of a failure (but not where it happened)
    """  #1261 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_msg_0 = _split_path(parser.x) if (isinstance)(parser, Left) else ("", "")  #1267 (line in Coconut source)


    if (isinstance)(parser, Left):  #1264 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_path_0 + (": " if _coconut_where_path_0 else "") + func(_coconut_where_msg_0))  #1263 (line in Coconut source)
    return parser  #1264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyFailure)  #1257 (line in Coconut source)


def _split_path(msg: str) -> (_coconut.typing.Tuple[str, str]):  #1270 (line in Coconut source)
    """Where a failure happened, and its message."""  #1271 (line in Coconut source)
    _coconut_where_found_0 = _re.match(r"((?:\.\w+|\[\d+\]|\['.*?'\])+): (.*)", msg, _re.DOTALL)  #1273 (line in Coconut source)


    return (_coconut_where_found_0.group(1), _coconut_where_found_0.group(2)) if _coconut_where_found_0 else ("", msg)  #1272 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path)  #1270 (line in Coconut source)


@_coconut_tco  #1276 (line in Coconut source)
def prependFailure(prefix: str, parser: Either) -> Either:  #1276 (line in Coconut source)
    """
    prependFailure :: String -> Parser a -> Parser a
    """  #1279 (line in Coconut source)
    return _coconut_tail_call_of(modifyFailure)((_coconut_left_section(_coconut.operator.add, prefix)), parser)  #1280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependFailure)  #1276 (line in Coconut source)


@_coconut_tco  #1283 (line in Coconut source)
def withPath(parser: Either, elem: JSONPathElement) -> Either:  #1283 (line in Coconut source)
    """
    (<?>) :: Parser a -> JSONPathElement -> Parser a
    -- adds where in a value parser was parsing to its error message
    """  #1287 (line in Coconut source)
    return _coconut_tail_call_of(_at)(_element_path(elem), parser)  #1288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPath)  #1283 (line in Coconut source)


_coconut_op_U3c_U3f_U3e = withPath  #1292 (line in Coconut source)


@_coconut_tco  #1295 (line in Coconut source)
def explicitParseField(  #1295 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1296 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1297 (line in Coconut source)
    key: str  #1298 (line in Coconut source)
    ) -> Either:  #1299 (line in Coconut source)
    """
    explicitParseField :: (Value -> Parser a) -> Object -> Key -> Parser a
    -- the key's value, parsed with parser
    """  #1303 (line in Coconut source)
    if key in obj:  #1306 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(key), parser(obj[key]))  #1305 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'key "{key}" not found')  #1307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseField)  #1295 (line in Coconut source)


@_coconut_tco  #1311 (line in Coconut source)
def explicitParseFieldMaybe(  #1311 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1312 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1313 (line in Coconut source)
    key: str  #1314 (line in Coconut source)
    ) -> Either:  #1315 (line in Coconut source)
    """
    explicitParseFieldMaybe :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1319 (line in Coconut source)
    if (isinstance)(obj.get(key), Null):  #1322 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #1321 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(parser, obj, key)  #1323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe)  #1311 (line in Coconut source)


@_coconut_tco  #1327 (line in Coconut source)
def explicitParseFieldMaybe_(  #1327 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1328 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1329 (line in Coconut source)
    key: str  #1330 (line in Coconut source)
    ) -> Either:  #1331 (line in Coconut source)
    """
    explicitParseFieldMaybe' :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing
    """  #1335 (line in Coconut source)
    if key in obj:  #1336 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Just, explicitParseField(parser, obj, key))  #1336 (line in Coconut source)
    return _coconut_tail_call_of(Right)(nothing)  #1336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe_)  #1327 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #1339 (line in Coconut source)

@_coconut_tco  #1347 (line in Coconut source)
def field(  #1339 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1340 (line in Coconut source)
    key: str,  #1341 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11]=T.Any  #1342 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_11]:  #1343 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #1347 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseField)(_coconut_partial(_parse, tp), obj, key)  #1348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #1339 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #1351 (line in Coconut source)

@_coconut_tco  #1359 (line in Coconut source)
def fieldMaybe(  #1351 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1352 (line in Coconut source)
    key: str,  #1353 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12]=T.Any  #1354 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_12]]:  #1355 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1359 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe)(_coconut_partial(_parse, tp), obj, key)  #1360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #1351 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1363 (line in Coconut source)

@_coconut_tco  #1371 (line in Coconut source)
def fieldMaybe_(  #1363 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1364 (line in Coconut source)
    key: str,  #1365 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_13]=T.Any  #1366 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_13]]:  #1367 (line in Coconut source)
    """
    (.:!) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing (a null has to parse as a tp)
    """  #1371 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(_coconut_partial(_parse, tp), obj, key)  #1372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe_)  #1363 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1375 (line in Coconut source)

@_coconut_tco  #1383 (line in Coconut source)
def fieldOmit(  #1375 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1376 (line in Coconut source)
    key: str,  #1377 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_14]  #1378 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_14]:  #1379 (line in Coconut source)
    """
    (.:?=) :: FromJSON a => Object -> Key -> Parser a
    -- the omittedField of tp if the key is missing or null
    """  #1383 (line in Coconut source)
    _coconut_case_match_to_5 = omittedField(tp)  #1384 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1385 (line in Coconut source)
    if TYPE_CHECKING:  #1385 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1385 (line in Coconut source)
        _coconut_match_set_name_default = _coconut_sentinel  #1385 (line in Coconut source)
        default = _coconut_sentinel  #1385 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #1385 (line in Coconut source)
        _coconut_match_temp_144 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #1385 (line in Coconut source)
        if _coconut_match_temp_144 is not None:  #1385 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_144[0]  #1385 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1385 (line in Coconut source)
    if _coconut_case_match_check_5:  #1385 (line in Coconut source)
        default = _coconut_match_set_name_default  #1385 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1385 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, fieldMaybe(obj, key, tp))  #1385 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1386 (line in Coconut source)
        if TYPE_CHECKING:  #1386 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1386 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1386 (line in Coconut source)
            _coconut_match_temp_145 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1386 (line in Coconut source)
            if _coconut_match_temp_145 is not None:  #1386 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1386 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1386 (line in Coconut source)
            return _coconut_tail_call_of(field)(obj, key, tp)  #1386 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1384 (line in Coconut source)
        if TYPE_CHECKING:  #1384 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1384 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1384 (line in Coconut source)
                _coconut.match_already_handled()  #1384 (line in Coconut source)
            else:  #1384 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1384 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1384 (line in Coconut source)

    raise _coconut_MatchError('match omittedField(tp):', _coconut_case_match_to_5)  #1384 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldOmit)  #1375 (line in Coconut source)


parseField = field  #1389 (line in Coconut source)
parseFieldMaybe = fieldMaybe  #1390 (line in Coconut source)
parseFieldMaybe_ = fieldMaybe_  #1391 (line in Coconut source)
parseFieldOmit = fieldOmit  #1392 (line in Coconut source)


@_coconut_tco  #1395 (line in Coconut source)
def parseIndexedJSON(parser: _coconut.typing.Callable[[Value], Either], i: int, v: Value) -> Either:  #1395 (line in Coconut source)
    """
    parseIndexedJSON :: (Value -> Parser a) -> Int -> Value -> Parser a
    -- parses an element of an Array, adding its index to an error
    """  #1399 (line in Coconut source)
    return _coconut_tail_call_of(_at)(f"[{i}]", parser(v))  #1400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIndexedJSON)  #1395 (line in Coconut source)


@_coconut_tco  #1403 (line in Coconut source)
def listParser(parser: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1403 (line in Coconut source)
    """
    listParser :: (Value -> Parser a) -> Value -> Parser [a]
    """  #1406 (line in Coconut source)
    return _coconut_tail_call_of(withArray)(  #1407 (line in Coconut source)
        "[]",  #1408 (line in Coconut source)
        lambda xs: _sequence((parseIndexedJSON(parser, i, x) for i, x in enumerate(xs))),  #1409 (line in Coconut source)
        v)  #1410 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(listParser)  #1403 (line in Coconut source)


@_coconut_tco  #1417 (line in Coconut source)
def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #1417 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #1421 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #1422 (line in Coconut source)


# Instances for the prelude's own types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #1417 (line in Coconut source)


@_coconut_tco  #1428 (line in Coconut source)
def _parse_text(name: str, parser: _coconut.typing.Callable[[str], Maybe[T.Any]], text: str) -> Either:  #1428 (line in Coconut source)
    _coconut_case_match_to_6 = parser(text)  #1429 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1430 (line in Coconut source)
    if TYPE_CHECKING:  #1430 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1430 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1430 (line in Coconut source)
        x = _coconut_sentinel  #1430 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Just):  #1430 (line in Coconut source)
        _coconut_match_temp_146 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #1430 (line in Coconut source)
        if _coconut_match_temp_146 is not None:  #1430 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_146[0]  #1430 (line in Coconut source)
            _coconut_case_match_check_6 = True  #1430 (line in Coconut source)
    if _coconut_case_match_check_6:  #1430 (line in Coconut source)
        x = _coconut_match_set_name_x  #1430 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1430 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #1430 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1431 (line in Coconut source)
        if TYPE_CHECKING:  #1431 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1431 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Nothing):  #1431 (line in Coconut source)
            _coconut_match_temp_147 = _coconut_match_fields(_coconut_case_match_to_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1431 (line in Coconut source)
            if _coconut_match_temp_147 is not None:  #1431 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1431 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1431 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"could not parse {name}: {text!r}")  #1431 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #1429 (line in Coconut source)
        if TYPE_CHECKING:  #1429 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1429 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1429 (line in Coconut source)
                _coconut.match_already_handled()  #1429 (line in Coconut source)
            else:  #1429 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #1429 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1429 (line in Coconut source)

    raise _coconut_MatchError('match parser(text):', _coconut_case_match_to_6)  #1429 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_text)  #1428 (line in Coconut source)


@_coconut_tco  #1434 (line in Coconut source)
def _parse_iso(tp: T.Any, text: str) -> Maybe[T.Any]:  #1434 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(iso8601ParseM(tp, text), nothing)  #1435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_iso)  #1434 (line in Coconut source)


@instance(Day, TimeOfDay, LocalTime, Month, CalendarDiffDays, CalendarDiffTime)  #1439 (line in Coconut source)
class _ISO8601JSON():  #1440 (line in Coconut source)
    """The types that are written in their ISO 8601 formats."""  #1441 (line in Coconut source)

    @_coconut_tco  #1443 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1443 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1443 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1445 (line in Coconut source)
        return String(iso8601Show(self))  #1445 (line in Coconut source)


    @classmethod  #1447 (line in Coconut source)
    @_coconut_tco  #1448 (line in Coconut source)
    def __parseJSONKey__(cls, text: str) -> Either:  #1448 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1448 (line in Coconut source)
            cls.__name__, _coconut_partial(_parse_iso, cls), text)  #1449 (line in Coconut source)


    @classmethod  #1452 (line in Coconut source)
    @_coconut_tco  #1453 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1453 (line in Coconut source)
        return _coconut_tail_call_of(withText)(  #1453 (line in Coconut source)
            cls.__name__, _coconut_partial(fromJSONKey, cls), v)  #1454 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1453 (line in Coconut source)

@_coconut_tco  #1458 (line in Coconut source)
def _parse_zoned(text: str) -> Maybe[ZonedTime]:  #1458 (line in Coconut source)
    """A time with an offset, which can be Z, and with a space for the T."""  #1459 (line in Coconut source)
    return _coconut_tail_call_of(_parse_iso)(ZonedTime, _re.sub("Z$", "+00:00", text.replace(" ", "T", 1)))  #1460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_zoned)  #1458 (line in Coconut source)


@instance(ZonedTime)  #1463 (line in Coconut source)
class _ZonedTimeJSON():  #1464 (line in Coconut source)
    @_coconut_tco  #1465 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1465 (line in Coconut source)
        return _coconut_tail_call_of((_re.sub))(r"\+00:00$", "Z", iso8601Show(self))  #1465 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1467 (line in Coconut source)
        return String(_ZonedTimeJSON.__toJSONKey__(self))  #1467 (line in Coconut source)


    @staticmethod  #1469 (line in Coconut source)
    @_coconut_tco  #1470 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1470 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1470 (line in Coconut source)
            "ZonedTime", _parse_zoned, text)  #1471 (line in Coconut source)


    @staticmethod  #1474 (line in Coconut source)
    @_coconut_tco  #1475 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1475 (line in Coconut source)
        return _coconut_tail_call_of(withText)(  #1475 (line in Coconut source)
            "ZonedTime", _coconut_partial(fromJSONKey, ZonedTime), v)  #1476 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1475 (line in Coconut source)

@instance(UTCTime)  #1480 (line in Coconut source)
class _UTCTimeJSON():  #1481 (line in Coconut source)
    @_coconut_tco  #1482 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1482 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1482 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1484 (line in Coconut source)
        return String(iso8601Show(self))  #1484 (line in Coconut source)


    @staticmethod  #1486 (line in Coconut source)
    @_coconut_tco  #1487 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1487 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("UTCTime", lambda s: (fmap)(zonedTimeToUTC, _parse_zoned(s)), text)  #1488 (line in Coconut source)


    @staticmethod  #1490 (line in Coconut source)
    @_coconut_tco  #1491 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1491 (line in Coconut source)
        return _coconut_tail_call_of(withText)("UTCTime", _coconut_partial(fromJSONKey, UTCTime), v)  #1491 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1491 (line in Coconut source)

def _number(x: _Fraction) -> Value:  #1494 (line in Coconut source)
    """The Number for x, or the nearest one to it if its digits never end."""  #1495 (line in Coconut source)
    return Number(  #1496 (line in Coconut source)
        x.numerator  #1497 (line in Coconut source)
        if x.denominator == 1  #1498 (line in Coconut source)
        else maybe(float(x), _simplest, _terminating(x)))  #1499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #1494 (line in Coconut source)


@instance(Scientific)  #1503 (line in Coconut source)
class _ScientificJSON():  #1504 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1505 (line in Coconut source)
        return str(self)  #1505 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1507 (line in Coconut source)
        return Number(_plainest(T.cast(Scientific, self)))  #1507 (line in Coconut source)


    @staticmethod  #1509 (line in Coconut source)
    @_coconut_tco  #1510 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1510 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1510 (line in Coconut source)
            "Scientific", _from_text, text)  #1511 (line in Coconut source)


    @staticmethod  #1514 (line in Coconut source)
    @_coconut_tco  #1515 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1515 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(  #1515 (line in Coconut source)
            "Scientific", _coconut_base_compose(_as_scientific, (Right, 0, False)), v)  #1516 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1515 (line in Coconut source)

@instance(DiffTime, NominalDiffTime)  #1520 (line in Coconut source)
class _DiffTimeJSON():  #1521 (line in Coconut source)
    """Lengths of time, as numbers of seconds."""  #1522 (line in Coconut source)

    @_coconut_tco  #1524 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1524 (line in Coconut source)
        return _coconut_tail_call_of(_number)(T.cast(DiffTime, self).seconds())  #1524 (line in Coconut source)


    @classmethod  #1526 (line in Coconut source)
    @_coconut_tco  #1527 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1527 (line in Coconut source)
        _coconut_where_to_diff_time_0: T.Any = (  #1529 (line in Coconut source)
            secondsToDiffTime  #1530 (line in Coconut source)
            if (issubclass)(cls, DiffTime)  #1531 (line in Coconut source)
            else secondsToNominalDiffTime)  #1532 (line in Coconut source)


        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, _coconut_where_to_diff_time_0), 0, False)), v)  #1528 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1529 (line in Coconut source)

deriveJSON(defaultOptions._replace(constructorTagModifier=((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))))(DayOfWeek)  #1536 (line in Coconut source)


@instance(Fixed)  #1539 (line in Coconut source)
class _FixedJSON():  #1540 (line in Coconut source)
    @_coconut_tco  #1541 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1541 (line in Coconut source)
        return _coconut_tail_call_of(_number)(_Fraction(T.cast(Fixed, self)))  #1541 (line in Coconut source)


    @classmethod  #1543 (line in Coconut source)
    @_coconut_tco  #1544 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1544 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(  #1544 (line in Coconut source)
            cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, cls), 0, False)), v)  #1545 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1544 (line in Coconut source)

@instance(_Fraction)  #1549 (line in Coconut source)
class _RatioJSON():  #1550 (line in Coconut source)
    @_coconut_tco  #1551 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1551 (line in Coconut source)
        return _coconut_tail_call_of(object)(  #1552 (line in Coconut source)
            numerator=T.cast(_Fraction, self).numerator,  #1553 (line in Coconut source)
            denominator=T.cast(_Fraction, self).denominator)  #1554 (line in Coconut source)


    @staticmethod  #1557 (line in Coconut source)
    @_coconut_tco  #1558 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1558 (line in Coconut source)
        return _coconut_tail_call_of(withObject("Rational", lambda o: (_both)(field(o, "numerator", int), field(o, "denominator", int)), v).__bind__)(  #1559 (line in Coconut source)
            _ratio)  #1560 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1559 (line in Coconut source)

if TYPE_CHECKING:  #1564 (line in Coconut source)
    @_coconut_tco  #1564 (line in Coconut source)
    def _ratio(parts: (_coconut.typing.Tuple[int, int])) -> Either:  #1564 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #1564 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #1564 (line in Coconut source)
                pass  #1564 (line in Coconut source)
            else:  #1564 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1564 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2 and _coconut.bool():  #1566 (line in Coconut source)
            _coconut_case_item_29 = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #1566 (line in Coconut source)
            assert _coconut_case_item_29 == 0  #1566 (line in Coconut source)
            return Left("Ratio has zero denominator")  #1566 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #1567 (line in Coconut source)
            n = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #1567 (line in Coconut source)
            d = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #1567 (line in Coconut source)
            return Right(_Fraction(n, d))  #1567 (line in Coconut source)


        raise _coconut.NotImplementedError  #1564 (line in Coconut source)
else:  #1564 (line in Coconut source)
    @_coconut_tco  #1564 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[int, int])', "return": 'Either'})  #1564 (line in Coconut source)
    def _ratio(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1564 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #1564 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1564 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1564 (line in Coconut source)
        if not _coconut_match_check_10:  #1566 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1566 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[0]  #1566 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list) or _coconut.isinstance(_coconut_match_temp_148, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_148) == 2) and (_coconut_match_temp_148[1] == 0):  #1566 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1566 (line in Coconut source)
                        _coconut_match_check_10 = True  #1566 (line in Coconut source)
            if _coconut_match_check_10:  #1566 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_148, _coconut.str_like_types)):  #1566 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1566 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Ratio has zero denominator")  #1566 (line in Coconut source)

        if not _coconut_match_check_10:  #1567 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1567 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0]  #1567 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list) or _coconut.isinstance(_coconut_match_temp_149, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_149) == 2):  #1567 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_149[0]  #1567 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_149[1]  #1567 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1567 (line in Coconut source)
                        _coconut_match_check_10 = True  #1567 (line in Coconut source)
            if _coconut_match_check_10:  #1567 (line in Coconut source)
                n = _coconut_match_set_name_n  #1567 (line in Coconut source)
                d = _coconut_match_set_name_d  #1567 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_149, _coconut.str_like_types)):  #1567 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1567 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(n, d))  #1567 (line in Coconut source)



        if _coconut_match_check_10 is False:  #1564 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ratio', _coconut_match_args, _coconut_match_kwargs)  #1564 (line in Coconut source)




@instance(NonEmpty)  #1570 (line in Coconut source)
class _NonEmptyJSON():  #1571 (line in Coconut source)
    @_coconut_tco  # type: ignore  #1572 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1572 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)([self.head, *self.tail])  # type: ignore  #1572 (line in Coconut source)


    @staticmethod  #1574 (line in Coconut source)
    @_coconut_tco  #1575 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1575 (line in Coconut source)
        return _coconut_tail_call_of(_parse(  #1575 (line in Coconut source)
            T.List[tp], v  #1576 (line in Coconut source)
            ).__bind__)(_nonempty)  #1577 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1575 (line in Coconut source)

if TYPE_CHECKING:  #1580 (line in Coconut source)
    @_coconut_tco  #1580 (line in Coconut source)
    def _nonempty(xs: T.List[T.Any]) -> Either:  #1580 (line in Coconut source)

        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) >= 1:  #1582 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #1582 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(xs)[1:]  #1582 (line in Coconut source)
            return Right(NonEmpty(x, _coconut_case_xs_0))  #1582 (line in Coconut source)
        return Left("parsing NonEmpty failed, unexpected empty list")  #1583 (line in Coconut source)


else:  #1580 (line in Coconut source)
    @_coconut_tco  #1580 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Either'})  #1580 (line in Coconut source)
    def _nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1580 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #1580 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1580 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1580 (line in Coconut source)
        if not _coconut_match_check_11:  #1582 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1582 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[0]  #1582 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_150, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_150, _coconut.list) or _coconut.isinstance(_coconut_match_temp_150, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_150) >= 1):  #1582 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_150[0]  #1582 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut.list(_coconut_match_temp_150)[1:]  #1582 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_151  #1582 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1582 (line in Coconut source)
                        _coconut_match_check_11 = True  #1582 (line in Coconut source)
            if _coconut_match_check_11:  #1582 (line in Coconut source)
                x = _coconut_match_set_name_x  #1582 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1582 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_150, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_150, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_150, _coconut.str_like_types)):  #1582 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _nonempty\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1582 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NonEmpty(x, xs))  #1582 (line in Coconut source)

        if not _coconut_match_check_11:  #1583 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1583 (line in Coconut source)
                if not _coconut_match_kwargs:  #1583 (line in Coconut source)
                    _coconut_match_check_11 = True  #1583 (line in Coconut source)
            if _coconut_match_check_11:  #1583 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing NonEmpty failed, unexpected empty list")  #1583 (line in Coconut source)



        if _coconut_match_check_11 is False:  #1580 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonempty', _coconut_match_args, _coconut_match_kwargs)  #1580 (line in Coconut source)




@instance(Seq)  #1586 (line in Coconut source)
class _SeqJSON():  #1587 (line in Coconut source)
    @_coconut_tco  #1588 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1588 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(T.cast(T.Any, self)))  #1588 (line in Coconut source)


    @staticmethod  #1590 (line in Coconut source)
    @_coconut_tco  #1591 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1591 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: Seq(*xs), _parse(T.List[tp], v))  #1592 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1591 (line in Coconut source)

@instance(Node)  #1596 (line in Coconut source)
class _TreeJSON():  #1597 (line in Coconut source)
    """A Tree, as [its label, [its subtrees]]."""  #1598 (line in Coconut source)

    @_coconut_tco  # type: ignore  #1600 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1600 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)((self.rootLabel, self.subForest))  # type: ignore  #1600 (line in Coconut source)


    @staticmethod  #1602 (line in Coconut source)
    @_coconut_tco  #1603 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1603 (line in Coconut source)
        if TYPE_CHECKING:  #1604 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1605 (line in Coconut source)
        else:  #1604 (line in Coconut source)
            @_coconut_tco  #1604 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1604 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1604 (line in Coconut source)
                if TYPE_CHECKING:  #1604 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_sentinel  #1604 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_sentinel  #1604 (line in Coconut source)
                    label = _coconut_sentinel  #1604 (line in Coconut source)
                    forest = _coconut_sentinel  #1604 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1604 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #1604 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1604 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1604 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1604 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1604 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[0]  #1604 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list) or _coconut.isinstance(_coconut_match_temp_152, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_152) == 2)):  #1604 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1604 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_152[0]  #1604 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_match_temp_152[1]  #1604 (line in Coconut source)
                if _coconut_match_kwargs:  #1604 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1604 (line in Coconut source)
                label = _coconut_match_set_name_label  #1604 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #1604 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_152, _coconut.str_like_types)):  #1604 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((label, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1604 (line in Coconut source)
                return _coconut_tail_call_of(Node)(label, forest)  #1605 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #1604 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #1605 (line in Coconut source)
            _parse(T.Tuple[tp, T.List[Node[tp]]], v))  #1604 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1604 (line in Coconut source)

@instance(These_)  #1609 (line in Coconut source)
class _TheseJSON():  #1610 (line in Coconut source)
    """{"This": x}, {"That": y}, or both."""  #1611 (line in Coconut source)

    @_coconut_tco  #1613 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1613 (line in Coconut source)
        _coconut_case_match_to_7 = T.cast(These_[T.Any, T.Any], self)  #1614 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #1615 (line in Coconut source)
        if TYPE_CHECKING:  #1615 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1615 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1615 (line in Coconut source)
            x = _coconut_sentinel  #1615 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, This):  #1615 (line in Coconut source)
            _coconut_match_temp_153 = _coconut_match_fields(_coconut_case_match_to_7, This, 'This', 1)  # type: _coconut_matched_fields  #1615 (line in Coconut source)
            if _coconut_match_temp_153 is not None:  #1615 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_153[0]  #1615 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1615 (line in Coconut source)
        if _coconut_case_match_check_7:  #1615 (line in Coconut source)
            x = _coconut_match_set_name_x  #1615 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1615 (line in Coconut source)
            return _coconut_tail_call_of(object)(This=x)  #1615 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1616 (line in Coconut source)
            if TYPE_CHECKING:  #1616 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1616 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1616 (line in Coconut source)
                y = _coconut_sentinel  #1616 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, That):  #1616 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_fields(_coconut_case_match_to_7, That, 'That', 1)  # type: _coconut_matched_fields  #1616 (line in Coconut source)
                if _coconut_match_temp_154 is not None:  #1616 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_154[0]  #1616 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1616 (line in Coconut source)
            if _coconut_case_match_check_7:  #1616 (line in Coconut source)
                y = _coconut_match_set_name_y  #1616 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1616 (line in Coconut source)
                return _coconut_tail_call_of(object)(That=y)  #1616 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1617 (line in Coconut source)
            if TYPE_CHECKING:  #1617 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1617 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1617 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1617 (line in Coconut source)
                x = _coconut_sentinel  #1617 (line in Coconut source)
                y = _coconut_sentinel  #1617 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, These):  #1617 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_fields(_coconut_case_match_to_7, These, 'These', 2)  # type: _coconut_matched_fields  #1617 (line in Coconut source)
                if _coconut_match_temp_155 is not None:  #1617 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_155[0]  #1617 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_155[1]  #1617 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1617 (line in Coconut source)
            if _coconut_case_match_check_7:  #1617 (line in Coconut source)
                x = _coconut_match_set_name_x  #1617 (line in Coconut source)
                y = _coconut_match_set_name_y  #1617 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1617 (line in Coconut source)
                return _coconut_tail_call_of(object)(This=x, That=y)  #1617 (line in Coconut source)

        if _coconut_case_match_check_7 is False:  #1614 (line in Coconut source)
            if TYPE_CHECKING:  #1614 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1614 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(These, 2)[0] or These):  #1614 (line in Coconut source)
                    _coconut.match_already_handled()  #1614 (line in Coconut source)
                else:  #1614 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_7)  #1614 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_7)  #1614 (line in Coconut source)

        raise _coconut_MatchError('match T.cast(These_[T.Any, T.Any], self):', _coconut_case_match_to_7)  #1614 (line in Coconut source)


    @staticmethod  #1619 (line in Coconut source)
    @_coconut_tco  #1620 (line in Coconut source)
    def __parseJSON__(v: Value, a: T.Any=T.Any, b: T.Any=T.Any) -> Either:  #1620 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("These", _coconut_partial(_parse_these, a, b), v)  #1621 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1621 (line in Coconut source)

@_coconut_tco  #1624 (line in Coconut source)
def _parse_these(a: T.Any, b: T.Any, obj: T.Mapping[str, Value]) -> Either:  #1624 (line in Coconut source)
    _coconut_case_match_to_8 = (set(obj), field(obj, "This", a), field(obj, "That", b))  #1625 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #1626 (line in Coconut source)
    if TYPE_CHECKING:  #1626 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1626 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1626 (line in Coconut source)
        x = _coconut_sentinel  #1626 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("This" in _coconut_case_match_to_8[0]):  #1626 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1626 (line in Coconut source)
        _coconut_case_match_check_8 = True  #1626 (line in Coconut source)
    if _coconut_case_match_check_8:  #1626 (line in Coconut source)
        x = _coconut_match_set_name_x  #1626 (line in Coconut source)
    if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1626 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", *()}, x, _) = x |> fmap$(This)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1626 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #1626 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(This, x)  #1626 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1627 (line in Coconut source)
        if not TYPE_CHECKING:  #1627 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_8) if (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence)) else -1  #1627 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1627 (line in Coconut source)
            if TYPE_CHECKING:  #1627 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1627 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1627 (line in Coconut source)
                y = _coconut_sentinel  #1627 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("That" in _coconut_case_match_to_8[0]):  #1627 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1627 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1627 (line in Coconut source)
            if _coconut_case_match_check_8:  #1627 (line in Coconut source)
                y = _coconut_match_set_name_y  #1627 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1627 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"That", *()}, _, y) = y |> fmap$(That)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1627 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1627 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(That, y)  #1627 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1628 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1628 (line in Coconut source)
            if TYPE_CHECKING:  #1628 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1628 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1628 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1628 (line in Coconut source)
                x = _coconut_sentinel  #1628 (line in Coconut source)
                y = _coconut_sentinel  #1628 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 2) and ("This" in _coconut_case_match_to_8[0]) and ("That" in _coconut_case_match_to_8[0]):  #1628 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1628 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1628 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1628 (line in Coconut source)
            if _coconut_case_match_check_8:  #1628 (line in Coconut source)
                x = _coconut_match_set_name_x  #1628 (line in Coconut source)
                y = _coconut_match_set_name_y  #1628 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1628 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1628 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1628 (line in Coconut source)
            if TYPE_CHECKING:  #1628 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1628 (line in Coconut source)
            else:  #1628 (line in Coconut source)
                @_coconut_tco  #1628 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1628 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1628 (line in Coconut source)
                    if TYPE_CHECKING:  #1628 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #1628 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #1628 (line in Coconut source)
                        x = _coconut_sentinel  #1628 (line in Coconut source)
                        y = _coconut_sentinel  #1628 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1628 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1628 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #1628 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1628 (line in Coconut source)
                    _coconut_match_temp_156 = _coconut_match_args[0]  #1628 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_156, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_156, _coconut.list) or _coconut.isinstance(_coconut_match_temp_156, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_156) == 2)):  #1628 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1628 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_156[0]  #1628 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_156[1]  #1628 (line in Coconut source)
                    if _coconut_match_kwargs:  #1628 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1628 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1628 (line in Coconut source)
                    y = _coconut_match_set_name_y  #1628 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_156, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_156, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_156, _coconut.str_like_types)):  #1628 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1628 (line in Coconut source)
                    return _coconut_tail_call_of(These)(x, y)  #1628 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (_both)(x, y))  #1628 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing These failed, expected 'This' or 'That' or both")  #1629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_these)  #1624 (line in Coconut source)


def _parse_version(text: str) -> Maybe[Version]:  #1632 (line in Coconut source)
    return (  #1633 (line in Coconut source)
        (nothing if  #1642 (line in Coconut source)
        (__coconut_none_coalesce_4__ := next((  #1634 (line in Coconut source)
                Just(version)  #1636 (line in Coconut source)
                for version, rest in readP_to_S(parseVersion, text)  #1637 (line in Coconut source)
                if not rest),  #1638 (line in Coconut source)
            None)) is None else __coconut_none_coalesce_4__))  #1640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_version)  #1632 (line in Coconut source)


@instance(Version)  #1646 (line in Coconut source)
class _VersionJSON():  #1647 (line in Coconut source)
    @_coconut_tco  #1648 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1648 (line in Coconut source)
        return _coconut_tail_call_of(showVersion)(T.cast(Version, self))  #1648 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1650 (line in Coconut source)
        return String(showVersion(T.cast(Version, self)))  #1650 (line in Coconut source)


    @staticmethod  #1652 (line in Coconut source)
    @_coconut_tco  #1653 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1653 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1653 (line in Coconut source)
            "Version", _parse_version, text)  #1654 (line in Coconut source)


    @staticmethod  #1657 (line in Coconut source)
    @_coconut_tco  #1658 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1658 (line in Coconut source)
        return _coconut_tail_call_of(withText)("Version", _coconut_partial(fromJSONKey, Version), v)  #1658 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1658 (line in Coconut source)

__all__ = [  #1661 (line in Coconut source)
    "Value",  #1662 (line in Coconut source)
    "Object",  #1663 (line in Coconut source)
    "Array",  #1664 (line in Coconut source)
    "String",  #1665 (line in Coconut source)
    "Number",  #1666 (line in Coconut source)
    "Bool",  #1667 (line in Coconut source)
    "Null",  #1668 (line in Coconut source)
    "object",  #1669 (line in Coconut source)
    "pair",  #1670 (line in Coconut source)
    "emptyObject",  #1671 (line in Coconut source)
    "emptyArray",  #1672 (line in Coconut source)
    "toJSON",  #1673 (line in Coconut source)
    "encode",  #1674 (line in Coconut source)
    "encodePretty",  #1675 (line in Coconut source)
    "Result",  #1676 (line in Coconut source)
    "Error",  #1677 (line in Coconut source)
    "Success",  #1678 (line in Coconut source)
    "fromJSON",  #1679 (line in Coconut source)
    "parseJSON",  #1680 (line in Coconut source)
    "eitherDecode",  #1681 (line in Coconut source)
    "eitherDecodeStrict",  #1682 (line in Coconut source)
    "decode",  #1683 (line in Coconut source)
    "decodeStrict",  #1684 (line in Coconut source)
    "parseEither",  #1685 (line in Coconut source)
    "parseMaybe",  #1686 (line in Coconut source)
    "withObject",  #1687 (line in Coconut source)
    "withArray",  #1688 (line in Coconut source)
    "withText",  #1689 (line in Coconut source)
    "withScientific",  #1690 (line in Coconut source)
    "withBool",  #1691 (line in Coconut source)
    "field",  #1692 (line in Coconut source)
    "fieldMaybe", "_coconut_op_U2e_U21_U3d",  #1693 (line in Coconut source)
    "pairOmit",  #1695 (line in Coconut source)
    "explicitToField",  #1696 (line in Coconut source)
    "isEmptyArray",  #1697 (line in Coconut source)
    "SumEncoding",  #1698 (line in Coconut source)
    "TaggedObject",  #1699 (line in Coconut source)
    "UntaggedValue",  #1700 (line in Coconut source)
    "ObjectWithSingleField",  #1701 (line in Coconut source)
    "TwoElemArray",  #1702 (line in Coconut source)
    "defaultTaggedObject",  #1703 (line in Coconut source)
    "Options",  #1704 (line in Coconut source)
    "defaultOptions",  #1705 (line in Coconut source)
    "camelTo2",  #1706 (line in Coconut source)
    "omitField",  #1707 (line in Coconut source)
    "genericToJSON",  #1708 (line in Coconut source)
    "toJSONKey",  #1709 (line in Coconut source)
    "fromJSONKey",  #1710 (line in Coconut source)
    "genericParseJSON",  #1711 (line in Coconut source)
    "omittedField",  #1712 (line in Coconut source)
    "deriveJSON",  #1713 (line in Coconut source)
    "decodeStrictText",  #1714 (line in Coconut source)
    "eitherDecodeStrictText",  #1715 (line in Coconut source)
    "decode_",  #1716 (line in Coconut source)
    "eitherDecode_",  #1717 (line in Coconut source)
    "decodeStrict_",  #1718 (line in Coconut source)
    "eitherDecodeStrict_",  #1719 (line in Coconut source)
    "AesonException",  #1720 (line in Coconut source)
    "throwDecode",  #1721 (line in Coconut source)
    "throwDecodeStrict",  #1722 (line in Coconut source)
    "throwDecodeStrictText",  #1723 (line in Coconut source)
    "encodeFile",  #1724 (line in Coconut source)
    "decodeFileStrict",  #1725 (line in Coconut source)
    "eitherDecodeFileStrict",  #1726 (line in Coconut source)
    "decodeFileStrict_",  #1727 (line in Coconut source)
    "eitherDecodeFileStrict_",  #1728 (line in Coconut source)
    "withEmbeddedJSON",  #1729 (line in Coconut source)
    "typeMismatch",  #1730 (line in Coconut source)
    "unexpected",  #1731 (line in Coconut source)
    "parseFail",  #1732 (line in Coconut source)
    "modifyFailure",  #1733 (line in Coconut source)
    "prependFailure",  #1734 (line in Coconut source)
    "withPath", "_coconut_op_U3c_U3f_U3e",  #1735 (line in Coconut source)
    "explicitParseField",  #1737 (line in Coconut source)
    "explicitParseFieldMaybe",  #1738 (line in Coconut source)
    "explicitParseFieldMaybe_",  #1739 (line in Coconut source)
    "fieldMaybe_",  #1740 (line in Coconut source)
    "fieldOmit",  #1741 (line in Coconut source)
    "parseField",  #1742 (line in Coconut source)
    "parseFieldMaybe",  #1743 (line in Coconut source)
    "parseFieldMaybe_",  #1744 (line in Coconut source)
    "parseFieldOmit",  #1745 (line in Coconut source)
    "parseIndexedJSON",  #1746 (line in Coconut source)
    "listParser"]  #1747 (line in Coconut source)
