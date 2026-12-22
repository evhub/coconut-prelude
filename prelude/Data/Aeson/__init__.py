#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6756ea9c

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

from prelude.base.classes import fmap  #53 (line in Coconut source)
from prelude.base.classes import asTypeOf  #53 (line in Coconut source)
from prelude.base.classes import liftA2  #53 (line in Coconut source)
from prelude.base.classes import pure  #53 (line in Coconut source)
from prelude.base.show import showParen  #54 (line in Coconut source)
from prelude.base.show import showString  #54 (line in Coconut source)
from prelude.base.show import showsPrec  #54 (line in Coconut source)
from prelude.base.instances import defines  #55 (line in Coconut source)
from prelude.base.instances import method  #55 (line in Coconut source)
from prelude.base.instances import instance  #55 (line in Coconut source)
from prelude.base.io import IO  #56 (line in Coconut source)
from prelude.base.newtype import Wrapper  #57 (line in Coconut source)
from prelude.base.types import Maybe  #58 (line in Coconut source)
from prelude.base.types import Just  #58 (line in Coconut source)
from prelude.base.types import Nothing  #58 (line in Coconut source)
from prelude.base.types import nothing  #58 (line in Coconut source)
from prelude.base.types import Either  #58 (line in Coconut source)
from prelude.base.types import Left  #58 (line in Coconut source)
from prelude.base.types import Right  #58 (line in Coconut source)
from prelude.base.types import Unit  #58 (line in Coconut source)
from prelude.base.types import maybe  #58 (line in Coconut source)
from prelude.util import _union_of as _variant_base  #59 (line in Coconut source)
from prelude.util import _union_variants as _cases  #59 (line in Coconut source)
from prelude.util import type_parts  #59 (line in Coconut source)
from prelude.util import field_types  #59 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #60 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #61 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #62 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #63 (line in Coconut source)
from prelude.Data.Scientific import Generic  #63 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #63 (line in Coconut source)
from prelude.Data.Scientific import isInteger  #63 (line in Coconut source)
from prelude.Data.Scientific import _as_scientific  #63 (line in Coconut source)
from prelude.Data.Scientific import _from_text  #63 (line in Coconut source)
from prelude.Data.Scientific import _simplest  #63 (line in Coconut source)
from prelude.Data.Scientific import _terminating  #63 (line in Coconut source)
from prelude.Data.Sequence import Seq  #73 (line in Coconut source)
from prelude.Data.These import These_  #74 (line in Coconut source)
from prelude.Data.These import This  #74 (line in Coconut source)
from prelude.Data.These import That  #74 (line in Coconut source)
from prelude.Data.These import These  #74 (line in Coconut source)
from prelude.Data.Time import Day  #75 (line in Coconut source)
from prelude.Data.Time import DayOfWeek  #75 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #75 (line in Coconut source)
from prelude.Data.Time import LocalTime  #75 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #75 (line in Coconut source)
from prelude.Data.Time import UTCTime  #75 (line in Coconut source)
from prelude.Data.Time import DiffTime  #75 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #75 (line in Coconut source)
from prelude.Data.Time import CalendarDiffDays  #75 (line in Coconut source)
from prelude.Data.Time import CalendarDiffTime  #75 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #75 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #75 (line in Coconut source)
from prelude.Data.Time import secondsToNominalDiffTime  #75 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #90 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #91 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #91 (line in Coconut source)
from prelude.Data.Tree import Node  #92 (line in Coconut source)
from prelude.Data.Version import Version  #93 (line in Coconut source)
from prelude.Data.Version import showVersion  #93 (line in Coconut source)
from prelude.Data.Version import parseVersion  #93 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #94 (line in Coconut source)


# Values:


class _coconut_union_Value(_coconut.union_base):  #100 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int, a
    --  float, or (if a float would change or lose any of its digits) a Scientific
    """  #105 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    if TYPE_CHECKING:  #100 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Object], _coconut.typing.Type[Array], _coconut.typing.Type[String], _coconut.typing.Type[Number], _coconut.typing.Type[Bool], _coconut.typing.Type[Null]], ...]]'  #100 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #100 (line in Coconut source)
    else:  #100 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'String', 'Number', 'Bool', 'Null')  #100 (line in Coconut source)

    @staticmethod  #118 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def __arbitrary__() -> T.Any:  #119 (line in Coconut source)
        """Any JSON value, whose parts share out its size."""  #120 (line in Coconut source)
        from prelude.Test.QuickCheck import sized  #121 (line in Coconut source)
        return _coconut_tail_call_of(sized)(_arbitrary_value)  #122 (line in Coconut source)


    def __shrink__(self: Value) -> _coconut.typing.Iterable[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)
        from prelude.Test.QuickCheck import shrink  #125 (line in Coconut source)
        _coconut_case_match_to_0 = self  #126 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #127 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #127 (line in Coconut source)
            items = _coconut_sentinel  #127 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Object):  #127 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Object, 'Object', 1)  #127 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #127 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_0[0]  #127 (line in Coconut source)
                _coconut_case_match_check_0 = True  #127 (line in Coconut source)
        if _coconut_case_match_check_0:  #127 (line in Coconut source)
            items = _coconut_match_set_name_items  #127 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #127 (line in Coconut source)
            return (map)(_coconut_base_compose(frozendict, (Object, 0, False)), shrink(T.Dict[str, Value], items))  #127 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #128 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #128 (line in Coconut source)
                elems = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Array):  #128 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Array, 'Array', 1)  #128 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #128 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_1[0]  #128 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_case_match_check_0:  #128 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #128 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #128 (line in Coconut source)
                return (map)(_coconut_base_compose(tuple, (Array, 0, False)), shrink(T.List[Value], elems))  #128 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #129 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #129 (line in Coconut source)
                text = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, String):  #129 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, String, 'String', 1)  #129 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #129 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_2[0]  #129 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_case_match_check_0:  #129 (line in Coconut source)
                text = _coconut_match_set_name_text  #129 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #129 (line in Coconut source)
                return (map)(String, shrink(str, text))  #129 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #130 (line in Coconut source)
                n = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Number):  #130 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Number, 'Number', 1)  #130 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #130 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3[0]  #130 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_case_match_check_0:  #130 (line in Coconut source)
                n = _coconut_match_set_name_n  #130 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
                return (map)(Number, shrink(type(n), n))  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #131 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #131 (line in Coconut source)
                b = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Bool):  #131 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Bool, 'Bool', 1)  #131 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #131 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_4[0]  #131 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_case_match_check_0:  #131 (line in Coconut source)
                b = _coconut_match_set_name_b  #131 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
                return (map)(Bool, shrink(bool, b))  #131 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Null):  #132 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Null, 'Null', 0)  #132 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #132 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
                return ()  #132 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Object) or _coconut.isinstance(_coconut_case_match_to_0, Array) or _coconut.isinstance(_coconut_case_match_to_0, String) or _coconut.isinstance(_coconut_case_match_to_0, Number) or _coconut.isinstance(_coconut_case_match_to_0, Bool) or _coconut.isinstance(_coconut_case_match_to_0, Null):  #126 (line in Coconut source)
                    _coconut.match_already_handled()  #126 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #126 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #126 (line in Coconut source)

        raise _coconut_MatchError('match self:', _coconut_case_match_to_0)  #126 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #100 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #100 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.typing.NamedTuple("Object", [("items", 'T.Mapping[str, T.Any]')]), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('items',)  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        items: T.Mapping[str, T.Any]  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #106 (line in Coconut source)

class Array(_coconut_union_Value, _coconut.typing.NamedTuple("Array", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('elems',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        elems: T.Tuple[T.Any, ...]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)

    @_coconut_tco  #109 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #109 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_forward_compose(showsPrec(11, list(self.elems)), showString("Array ")))  #110 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elems',))  #110 (line in Coconut source)

class String(_coconut_union_Value, _coconut.typing.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('text',)  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        text: str  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #112 (line in Coconut source)
class Number(_coconut_union_Value, _coconut.typing.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float, Scientific]')]), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('n',)  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        n: _coconut.typing.Union[int, float, Scientific]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #113 (line in Coconut source)
class Bool(_coconut_union_Value, _coconut.typing.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('b',)  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        b: bool  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b,) = _coconut.data_field_getters(1)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b',))  #114 (line in Coconut source)
class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ()  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    Value = Object | Array | String | Number | Bool | Null  #100 (line in Coconut source)
else:  #100 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, String, Number, Bool, Null)  #100 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #100 (line in Coconut source)
    Value = _coconut_union_Value  #100 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def _arbitrary_value(size: int) -> T.Any:  #135 (line in Coconut source)
    from prelude.Test.QuickCheck import arbitrary  #136 (line in Coconut source)
    from prelude.Test.QuickCheck import elements  #136 (line in Coconut source)
    from prelude.Test.QuickCheck import listOf  #136 (line in Coconut source)
    from prelude.Test.QuickCheck import oneof  #136 (line in Coconut source)
    from prelude.Test.QuickCheck import resize  #136 (line in Coconut source)
    texts = arbitrary(str)  #137 (line in Coconut source)
    parts = resize(size // 4, arbitrary(Value))  #138 (line in Coconut source)
    leaves = [  #139 (line in Coconut source)
        elements([Null(), Bool(True), Bool(False)]),  #140 (line in Coconut source)
        (fmap)(String, texts),  #141 (line in Coconut source)
        (fmap)(Number, arbitrary(int)),  #142 (line in Coconut source)
        (fmap)(_coconut_base_compose(_plainest, (Number, 0, False)), arbitrary(Scientific))]  #143 (line in Coconut source)
    return _coconut_tail_call_of(oneof)(leaves if size < 2 else leaves + [  #145 (line in Coconut source)
        (fmap)(_coconut_base_compose(tuple, (Array, 0, False)), listOf(parts)),  #146 (line in Coconut source)
        (fmap)(_coconut_base_compose(frozendict, (Object, 0, False)), listOf(liftA2((_coconut_comma_op), texts, parts)))])  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_value)  #135 (line in Coconut source)


def _value_type_name(v: T.Any) -> str:  #151 (line in Coconut source)
    return type(v).__name__ if (isinstance)(v, Value) else "a non-Value"  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #151 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #154 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #159 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(kwargs.items())  #161 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #154 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #164 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #167 (line in Coconut source)
    return (key, toJSON(value))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #164 (line in Coconut source)


def pairOmit(key: str, value: T.Any) -> T.List[(_coconut.typing.Tuple[str, Value])]:  #171 (line in Coconut source)
    """
    (.?=) :: ToJSON v => Key -> v -> [Pair]
    -- no pairs at all if value is Nothing (or None), otherwise one:
    --  object([pair("a", 1), *pairOmit("b", b)])
    """  #176 (line in Coconut source)
    return [] if omitField(value) else [pair(key, value),]  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairOmit)  #171 (line in Coconut source)


def explicitToField(encoder: _coconut.typing.Callable[[T.Any], Value], key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #180 (line in Coconut source)
    """
    explicitToField :: (v -> Value) -> Key -> v -> Pair
    """  #183 (line in Coconut source)
    return (key, encoder(value))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitToField)  #180 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)
emptyArray: Value = Array(())  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)


def isEmptyArray(v: Value) -> bool:  #191 (line in Coconut source)
    """
    isEmptyArray :: Value -> Bool
    """  #194 (line in Coconut source)
    return v == emptyArray  #195 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyArray)  #191 (line in Coconut source)


class _coconut_union_SumEncoding(_coconut.union_base):  #201 (line in Coconut source)
    """
    data SumEncoding
        = TaggedObject {tagFieldName :: String, contentsFieldName :: String}
        | UntaggedValue | ObjectWithSingleField | TwoElemArray
    -- how to write which variant of a union a value is: in a field beside
    --  the variant's own, not at all, as {name: fields}, or as [name, fields]
    --  (the fields of a data type always have names, so contentsFieldName
    --  goes unused)
    """  #210 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    if TYPE_CHECKING:  #201 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TaggedObject], _coconut.typing.Type[UntaggedValue], _coconut.typing.Type[ObjectWithSingleField], _coconut.typing.Type[TwoElemArray]], ...]]'  #201 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SumEncoding]]'  #201 (line in Coconut source)
    else:  #201 (line in Coconut source)
        _coconut_union_variants = ('TaggedObject', 'UntaggedValue', 'ObjectWithSingleField', 'TwoElemArray')  #201 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SumEncoding'))(_coconut_union_SumEncoding)  #201 (line in Coconut source)
class TaggedObject(_coconut_union_SumEncoding, _coconut.typing.NamedTuple("TaggedObject", [("tagFieldName", 'str'), ("contentsFieldName", 'str')]), _coconut.union_variant):  #211 (line in Coconut source)
    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ('tagFieldName', 'contentsFieldName')  #211 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        tagFieldName: str  #211 (line in Coconut source)
        contentsFieldName: str  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tagFieldName, contentsFieldName,) = _coconut.data_field_getters(2)  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)
    def __new__(cls, tagFieldName: str="tag", contentsFieldName: str="contents"):  #211 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tagFieldName, contentsFieldName))  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #211 (line in Coconut source)
        _field_defaults = {"tagFieldName": __new__.__defaults__[0], "contentsFieldName": __new__.__defaults__[1]}  #211 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tagFieldName', 'contentsFieldName'))  #211 (line in Coconut source)
class UntaggedValue(_coconut_union_SumEncoding, _coconut.collections.namedtuple("UntaggedValue", ()), _coconut.union_variant):  #212 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ()  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)

class ObjectWithSingleField(_coconut_union_SumEncoding, _coconut.collections.namedtuple("ObjectWithSingleField", ()), _coconut.union_variant):  #213 (line in Coconut source)
    __slots__ = ()  #213 (line in Coconut source)
    _coconut_is_data = True  #213 (line in Coconut source)
    __match_args__ = ()  #213 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #213 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #213 (line in Coconut source)
    def __eq__(self, other):  #213 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #213 (line in Coconut source)
    def __hash__(self):  #213 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #213 (line in Coconut source)
    if not TYPE_CHECKING:  #213 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #213 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #213 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #213 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #213 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #213 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #213 (line in Coconut source)

class TwoElemArray(_coconut_union_SumEncoding, _coconut.collections.namedtuple("TwoElemArray", ()), _coconut.union_variant):  #214 (line in Coconut source)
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



#: defaultTaggedObject :: SumEncoding
if TYPE_CHECKING:  #201 (line in Coconut source)
    SumEncoding = TaggedObject | UntaggedValue | ObjectWithSingleField | TwoElemArray  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    _coconut_union_SumEncoding.__union_variants__ = (TaggedObject, UntaggedValue, ObjectWithSingleField, TwoElemArray)  #201 (line in Coconut source)
    _coconut_union_SumEncoding.__union__ = _coconut_union_SumEncoding  #201 (line in Coconut source)
    SumEncoding = _coconut_union_SumEncoding  #201 (line in Coconut source)

defaultTaggedObject: SumEncoding = TaggedObject("tag", "contents")  #218 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)


class Options(_coconut.typing.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]'), ("constructorTagModifier", '_coconut.typing.Callable[[str], str]'), ("allNullaryToStringTag", 'bool'), ("omitNothingFields", 'bool'), ("allowOmittedFields", 'bool'), ("sumEncoding", 'SumEncoding'), ("unwrapUnaryRecords", 'bool'), ("tagSingleConstructors", 'bool'), ("rejectUnknownFields", 'bool')])):  #221 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String, ...}
    -- how a data type converts to and from JSON, with aeson's fields:
    --  change defaultOptions with _replace
    """  #236 (line in Coconut source)


#: defaultOptions :: Options
    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields')  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #221 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]  #221 (line in Coconut source)
        allNullaryToStringTag: bool  #221 (line in Coconut source)
        omitNothingFields: bool  #221 (line in Coconut source)
        allowOmittedFields: bool  #221 (line in Coconut source)
        sumEncoding: SumEncoding  #221 (line in Coconut source)
        unwrapUnaryRecords: bool  #221 (line in Coconut source)
        tagSingleConstructors: bool  #221 (line in Coconut source)
        rejectUnknownFields: bool  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields,) = _coconut.data_field_getters(9)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)
    def __new__(cls,  #221 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident,  #222 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]=ident,  #223 (line in Coconut source)
        allNullaryToStringTag: bool=True,  #224 (line in Coconut source)
        omitNothingFields: bool=False,  #225 (line in Coconut source)
        allowOmittedFields: bool=True,  #226 (line in Coconut source)
        sumEncoding: SumEncoding=defaultTaggedObject,  #227 (line in Coconut source)
        unwrapUnaryRecords: bool=False,  #228 (line in Coconut source)
        tagSingleConstructors: bool=False,  #229 (line in Coconut source)
        rejectUnknownFields: bool=False):  #230 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #221 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0], "constructorTagModifier": __new__.__defaults__[1], "allNullaryToStringTag": __new__.__defaults__[2], "omitNothingFields": __new__.__defaults__[3], "allowOmittedFields": __new__.__defaults__[4], "sumEncoding": __new__.__defaults__[5], "unwrapUnaryRecords": __new__.__defaults__[6], "tagSingleConstructors": __new__.__defaults__[7], "rejectUnknownFields": __new__.__defaults__[8]}  #221 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields'))  #221 (line in Coconut source)

defaultOptions = Options()  #240 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def camelTo2(sep: str, name: str) -> str:  #243 (line in Coconut source)
    """
    camelTo2 :: Char -> String -> String
    -- camelTo2("_", "CamelAPICase") == "camel_api_case"
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(((_re.sub)(r"([a-z0-9])([A-Z])", r"\1{_coconut_format_0}\2".format(_coconut_format_0=(sep)),  #248 (line in Coconut source)
        (_re.sub)(r"([^\W_])([A-Z][a-z])", r"\1{_coconut_format_0}\2".format(_coconut_format_0=(sep)), name)))  #250 (line in Coconut source)
        .lower)()  #252 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(camelTo2)  #243 (line in Coconut source)


def _all_nullary(base: T.Any) -> bool:  #259 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #259 (line in Coconut source)


if TYPE_CHECKING:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    def toJSON(x: T.Any) -> Value:  #263 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #263 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #263 (line in Coconut source)
else:  #263 (line in Coconut source)
    @_coconut_tco  #263 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #266 (line in Coconut source)
    def toJSON(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #263 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #263 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #263 (line in Coconut source)
        while True:  #263 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #263 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)

            if TYPE_CHECKING:  #263 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #263 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #263 (line in Coconut source)
            if not _coconut_match_check_0:  #268 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
                if TYPE_CHECKING:  #268 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #268 (line in Coconut source)
                    x = _coconut_sentinel  #268 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #268 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Value):  #268 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_0 = True  #268 (line in Coconut source)
                if _coconut_match_check_0:  #268 (line in Coconut source)
                    x = _coconut_match_set_name_x  #268 (line in Coconut source)

                    return x  #268 (line in Coconut source)

            if not _coconut_match_check_0:  #269 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
                if TYPE_CHECKING:  #269 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #269 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #269 (line in Coconut source)
                    x = _coconut_sentinel  #269 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #269 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #269 (line in Coconut source)
                    if not _coconut_match_kwargs:  #269 (line in Coconut source)
                        _coconut_match_check_0 = True  #269 (line in Coconut source)
                if _coconut_match_check_0:  #269 (line in Coconut source)
                    x = _coconut_match_set_name_x  #269 (line in Coconut source)
                    if (defines)(x, "__toJSON__"):  #269 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toJSON__"))()  #269 (line in Coconut source)
                    else:  #269 (line in Coconut source)
                        _coconut_match_check_0 = False  #269 (line in Coconut source)

            if not _coconut_match_check_0:  #270 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #270 (line in Coconut source)
                if TYPE_CHECKING:  #270 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #270 (line in Coconut source)
                if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_0 = True  #270 (line in Coconut source)
                if _coconut_match_check_0:  #270 (line in Coconut source)

                    return Null()  #270 (line in Coconut source)

            if not _coconut_match_check_0:  #271 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
                if TYPE_CHECKING:  #271 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #271 (line in Coconut source)
                    x = _coconut_sentinel  #271 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #271 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, bool):  #271 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_0 = True  #271 (line in Coconut source)
                if _coconut_match_check_0:  #271 (line in Coconut source)
                    x = _coconut_match_set_name_x  #271 (line in Coconut source)

                    return Bool(x)  #271 (line in Coconut source)

            if not _coconut_match_check_0:  #272 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
                if TYPE_CHECKING:  #272 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #272 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #272 (line in Coconut source)
                    x = _coconut_sentinel  #272 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #272 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, (int, float)):  #272 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_0 = True  #272 (line in Coconut source)
                if _coconut_match_check_0:  #272 (line in Coconut source)
                    x = _coconut_match_set_name_x  #272 (line in Coconut source)

                    return Number(x)  #272 (line in Coconut source)

            if not _coconut_match_check_0:  #273 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
                if TYPE_CHECKING:  #273 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #273 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #273 (line in Coconut source)
                    x = _coconut_sentinel  #273 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #273 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, str):  #273 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_10  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_0 = True  #273 (line in Coconut source)
                if _coconut_match_check_0:  #273 (line in Coconut source)
                    x = _coconut_match_set_name_x  #273 (line in Coconut source)

                    return String(x)  #273 (line in Coconut source)

            if not _coconut_match_check_0:  #274 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #274 (line in Coconut source)
                if TYPE_CHECKING:  #274 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #274 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #274 (line in Coconut source)
                    y = _coconut_sentinel  #274 (line in Coconut source)
                if _coconut_match_args_len == 1:  #274 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #274 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Just):  #274 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  #274 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #274 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_12[0]  #274 (line in Coconut source)
                            if not _coconut_match_kwargs:  #274 (line in Coconut source)
                                _coconut_match_check_0 = True  #274 (line in Coconut source)
                if _coconut_match_check_0:  #274 (line in Coconut source)
                    y = _coconut_match_set_name_y  #274 (line in Coconut source)

                    try:  #274 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #274 (line in Coconut source)
                    except _coconut.NameError:  #274 (line in Coconut source)
                        _coconut_tre_check_0 = False  #274 (line in Coconut source)
                    if _coconut_tre_check_0:  #274 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #274 (line in Coconut source)
                        continue  #274 (line in Coconut source)
                    else:  #274 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(y)  #274 (line in Coconut source)


            if not _coconut_match_check_0:  #275 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
                if TYPE_CHECKING:  #275 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #275 (line in Coconut source)
                if _coconut_match_args_len == 1:  #275 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #275 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Nothing):  #275 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0)  #275 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #275 (line in Coconut source)
                            if not _coconut_match_kwargs:  #275 (line in Coconut source)
                                _coconut_match_check_0 = True  #275 (line in Coconut source)
                if _coconut_match_check_0:  #275 (line in Coconut source)

                    return Null()  #275 (line in Coconut source)

            if not _coconut_match_check_0:  #276 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #276 (line in Coconut source)
                if TYPE_CHECKING:  #276 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #276 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #276 (line in Coconut source)
                    l = _coconut_sentinel  #276 (line in Coconut source)
                if _coconut_match_args_len == 1:  #276 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #276 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Left):  #276 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Left, 'Left', 1)  #276 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #276 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_16[0]  #276 (line in Coconut source)
                            if not _coconut_match_kwargs:  #276 (line in Coconut source)
                                _coconut_match_check_0 = True  #276 (line in Coconut source)
                if _coconut_match_check_0:  #276 (line in Coconut source)
                    l = _coconut_match_set_name_l  #276 (line in Coconut source)

                    return Object(_coconut_frozendict({"Left": toJSON(l)}))  #276 (line in Coconut source)

            if not _coconut_match_check_0:  #277 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #277 (line in Coconut source)
                if TYPE_CHECKING:  #277 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #277 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #277 (line in Coconut source)
                    r = _coconut_sentinel  #277 (line in Coconut source)
                if _coconut_match_args_len == 1:  #277 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #277 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Right):  #277 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Right, 'Right', 1)  #277 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #277 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_18[0]  #277 (line in Coconut source)
                            if not _coconut_match_kwargs:  #277 (line in Coconut source)
                                _coconut_match_check_0 = True  #277 (line in Coconut source)
                if _coconut_match_check_0:  #277 (line in Coconut source)
                    r = _coconut_match_set_name_r  #277 (line in Coconut source)

                    return Object(_coconut_frozendict({"Right": toJSON(r)}))  #277 (line in Coconut source)

            if not _coconut_match_check_0:  #278 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
                if TYPE_CHECKING:  #278 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #278 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #278 (line in Coconut source)
                    x = _coconut_sentinel  #278 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #278 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_19, Wrapper):  #278 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_0 = True  #278 (line in Coconut source)
                if _coconut_match_check_0:  #278 (line in Coconut source)
                    x = _coconut_match_set_name_x  #278 (line in Coconut source)

                    try:  #278 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #278 (line in Coconut source)
                    except _coconut.NameError:  #278 (line in Coconut source)
                        _coconut_tre_check_0 = False  #278 (line in Coconut source)
                    if _coconut_tre_check_0:  #278 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #278 (line in Coconut source)
                        continue  #278 (line in Coconut source)
                    else:  #278 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(x.unwrap())  #278 (line in Coconut source)


            if not _coconut_match_check_0:  #279 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
                if TYPE_CHECKING:  #279 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #279 (line in Coconut source)
                    x = _coconut_sentinel  #279 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #279 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_0 = True  #279 (line in Coconut source)
                if _coconut_match_check_0:  #279 (line in Coconut source)
                    x = _coconut_match_set_name_x  #279 (line in Coconut source)
                    if (hasattr)(x, "_fields"):  #279 (line in Coconut source)

                        return _coconut_tail_call_of(genericToJSON)(defaultOptions, x)  #279 (line in Coconut source)
                    else:  #279 (line in Coconut source)
                        _coconut_match_check_0 = False  #279 (line in Coconut source)

            if not _coconut_match_check_0:  #280 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
                if TYPE_CHECKING:  #280 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #280 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #280 (line in Coconut source)
                    x = _coconut_sentinel  #280 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #280 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, _abc.Mapping):  #280 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_0 = True  #280 (line in Coconut source)
                if _coconut_match_check_0:  #280 (line in Coconut source)
                    x = _coconut_match_set_name_x  #280 (line in Coconut source)

                    return _coconut_tail_call_of(_mapping_to_json)(x)  #280 (line in Coconut source)

            if not _coconut_match_check_0:  #281 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
                if TYPE_CHECKING:  #281 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #281 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #281 (line in Coconut source)
                    x = _coconut_sentinel  #281 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #281 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_22, (frozenset, set)):  #281 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_0 = True  #281 (line in Coconut source)
                if _coconut_match_check_0:  #281 (line in Coconut source)
                    x = _coconut_match_set_name_x  #281 (line in Coconut source)

                    return Array(tuple(map(toJSON, _sorted_if_possible(x))))  #281 (line in Coconut source)

            if not _coconut_match_check_0:  #282 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #282 (line in Coconut source)
                if TYPE_CHECKING:  #282 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #282 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #282 (line in Coconut source)
                    x = _coconut_sentinel  #282 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #282 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, _abc.Iterable):  #282 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_0 = True  #282 (line in Coconut source)
                if _coconut_match_check_0:  #282 (line in Coconut source)
                    x = _coconut_match_set_name_x  #282 (line in Coconut source)
                    if not (isinstance)(x, (bytes, bytearray)):  #282 (line in Coconut source)

                        return Array(tuple(map(toJSON, x)))  #282 (line in Coconut source)
                    else:  #282 (line in Coconut source)
                        _coconut_match_check_0 = False  #282 (line in Coconut source)

            if not _coconut_match_check_0:  #283 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #283 (line in Coconut source)
                if TYPE_CHECKING:  #283 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #283 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #283 (line in Coconut source)
                    x = _coconut_sentinel  #283 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #283 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_24  #283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #283 (line in Coconut source)
                        _coconut_match_check_0 = True  #283 (line in Coconut source)
                if _coconut_match_check_0:  #283 (line in Coconut source)
                    x = _coconut_match_set_name_x  #283 (line in Coconut source)

                    raise TypeError("no ToJSON instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #284 (line in Coconut source)



            if _coconut_match_check_0 is False:  #263 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON:', _coconut_match_args)  #263 (line in Coconut source)
            return None  #263 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #263 (line in Coconut source)



def omitField(x: T.Any) -> bool:  #287 (line in Coconut source)
    """
    omitField :: ToJSON a => a -> Bool
    -- whether omitNothingFields and pairOmit leave x out
    """  #291 (line in Coconut source)
    return x is None or (isinstance)(x, Nothing)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omitField)  #287 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #295 (line in Coconut source)
    return sorted(xs) if all(((isinstance)(x, (int, float, str, Scientific)) for x in xs)) else list(xs)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #295 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def genericToJSON(opts: Options, x: T.Any) -> Value:  #299 (line in Coconut source)
    """
    genericToJSON :: (Generic a, GToJSON (Rep a)) => Options -> a -> Value
    -- the Value for a data type (or a variant of a union), as opts say
    """  #303 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #305 (line in Coconut source)
    _coconut_where_name_0 = opts.constructorTagModifier(type(x).__name__)  #306 (line in Coconut source)


    if _coconut_where_base_0 is not None or opts.tagSingleConstructors:  #304 (line in Coconut source)
        return _coconut_tail_call_of(_encode_variant)(opts, _coconut_where_name_0, x)  #304 (line in Coconut source)
    return _coconut_tail_call_of(_encode_fields)(opts, x)  #304 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToJSON)  #299 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _encode_fields(opts: Options, x: T.Any) -> Value:  #309 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(x._fields) == 1 and _variant_base(type(x)) is None:  #311 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(getattr(x, x._fields[0]))  #310 (line in Coconut source)
    return Object(  #312 (line in Coconut source)
                _coconut_frozendict({opts.fieldLabelModifier(name): toJSON(getattr(x, name)) for name in x._fields  #314 (line in Coconut source)
                if not (opts.omitNothingFields and omitField(getattr(x, name)))}))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_fields)  #309 (line in Coconut source)


def _encode_variant(opts: Options, name: str, x: T.Any) -> Value:  #321 (line in Coconut source)
    if opts.allNullaryToStringTag and _all_nullary((type(x) if (__coconut_none_coalesce_0__ := _variant_base(type(x))) is None else __coconut_none_coalesce_0__)) and not x._fields:  #322 (line in Coconut source)
        return String(name)  #323 (line in Coconut source)
    fields = _encode_fields(opts, x)  #324 (line in Coconut source)
    _coconut_case_match_to_1 = opts.sumEncoding  #325 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #326 (line in Coconut source)
    if TYPE_CHECKING:  #326 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #326 (line in Coconut source)
        _coconut_match_set_name_tag = _coconut_sentinel  #326 (line in Coconut source)
        tag = _coconut_sentinel  #326 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject):  #326 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TaggedObject and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, TaggedObject, 'TaggedObject', 2)  #326 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #326 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_match_temp_25[0]  #326 (line in Coconut source)
            _coconut_case_match_check_1 = True  #326 (line in Coconut source)
    if _coconut_case_match_check_1:  #326 (line in Coconut source)
        tag = _coconut_match_set_name_tag  #326 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #326 (line in Coconut source)
        return Object(_coconut_frozendict({tag: String(name)}) | T.cast(T.Any, fields).items)  #326 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #327 (line in Coconut source)
        if TYPE_CHECKING:  #327 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #327 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue):  #327 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is UntaggedValue and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, UntaggedValue, 'UntaggedValue', 0)  #327 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #327 (line in Coconut source)
                _coconut_case_match_check_1 = True  #327 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #327 (line in Coconut source)
            return fields if x._fields else String(name)  #327 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #328 (line in Coconut source)
        if TYPE_CHECKING:  #328 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #328 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField):  #328 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ObjectWithSingleField and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #328 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #328 (line in Coconut source)
                _coconut_case_match_check_1 = True  #328 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #328 (line in Coconut source)
            return Object(_coconut_frozendict({name: fields if x._fields else emptyArray}))  #328 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #329 (line in Coconut source)
        if TYPE_CHECKING:  #329 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #329 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #329 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TwoElemArray and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, TwoElemArray, 'TwoElemArray', 0)  #329 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #329 (line in Coconut source)
                _coconut_case_match_check_1 = True  #329 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #329 (line in Coconut source)
            return Array((String(name), fields if x._fields else emptyArray))  #329 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #325 (line in Coconut source)
        if TYPE_CHECKING:  #325 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #325 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject) or _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue) or _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField) or _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #325 (line in Coconut source)
                _coconut.match_already_handled()  #325 (line in Coconut source)
            else:  #325 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #325 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #325 (line in Coconut source)

    raise _coconut_MatchError('return match opts.sumEncoding:', _coconut_case_match_to_1)  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_variant)  #321 (line in Coconut source)


if TYPE_CHECKING:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def toJSONKey(x: T.Any) -> Maybe[str]:  #332 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #332 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #332 (line in Coconut source)
else:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Maybe[str]'})  #339 (line in Coconut source)
    def toJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #332 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #332 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #332 (line in Coconut source)
        while True:  #332 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #332 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

            if TYPE_CHECKING:  #332 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #332 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #332 (line in Coconut source)
            if not _coconut_match_check_1:  #341 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #341 (line in Coconut source)
                if TYPE_CHECKING:  #341 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #341 (line in Coconut source)
                    x = _coconut_sentinel  #341 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #341 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #341 (line in Coconut source)
                    if not _coconut_match_kwargs:  #341 (line in Coconut source)
                        _coconut_match_check_1 = True  #341 (line in Coconut source)
                if _coconut_match_check_1:  #341 (line in Coconut source)
                    x = _coconut_match_set_name_x  #341 (line in Coconut source)
                    if (defines)(x, "__toJSONKey__"):  #341 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(method(x, "__toJSONKey__")())  #341 (line in Coconut source)
                    else:  #341 (line in Coconut source)
                        _coconut_match_check_1 = False  #341 (line in Coconut source)

            if not _coconut_match_check_1:  #342 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #342 (line in Coconut source)
                if TYPE_CHECKING:  #342 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #342 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #342 (line in Coconut source)
                    x = _coconut_sentinel  #342 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #342 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_30, str):  #342 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_30  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_1 = True  #342 (line in Coconut source)
                if _coconut_match_check_1:  #342 (line in Coconut source)
                    x = _coconut_match_set_name_x  #342 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #342 (line in Coconut source)

            if not _coconut_match_check_1:  #343 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #343 (line in Coconut source)
                if TYPE_CHECKING:  #343 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #343 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #343 (line in Coconut source)
                    x = _coconut_sentinel  #343 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #343 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #343 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_31, bool):  #343 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_1 = True  #343 (line in Coconut source)
                if _coconut_match_check_1:  #343 (line in Coconut source)
                    x = _coconut_match_set_name_x  #343 (line in Coconut source)

                    return _coconut_tail_call_of(Just)("true" if x else "false")  #343 (line in Coconut source)

            if not _coconut_match_check_1:  #344 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #344 (line in Coconut source)
                if TYPE_CHECKING:  #344 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #344 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #344 (line in Coconut source)
                    x = _coconut_sentinel  #344 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #344 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #344 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, (int, float)):  #344 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_1 = True  #344 (line in Coconut source)
                if _coconut_match_check_1:  #344 (line in Coconut source)
                    x = _coconut_match_set_name_x  #344 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(repr(x))  #344 (line in Coconut source)

            if not _coconut_match_check_1:  #345 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #345 (line in Coconut source)
                if TYPE_CHECKING:  #345 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #345 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #345 (line in Coconut source)
                    x = _coconut_sentinel  #345 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #345 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, Wrapper):  #345 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_1 = True  #345 (line in Coconut source)
                if _coconut_match_check_1:  #345 (line in Coconut source)
                    x = _coconut_match_set_name_x  #345 (line in Coconut source)

                    try:  #345 (line in Coconut source)
                        _coconut_tre_check_0 = toJSONKey is _coconut_recursive_func_1  #345 (line in Coconut source)
                    except _coconut.NameError:  #345 (line in Coconut source)
                        _coconut_tre_check_0 = False  #345 (line in Coconut source)
                    if _coconut_tre_check_0:  #345 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x.unwrap())  #345 (line in Coconut source)
                        continue  #345 (line in Coconut source)
                    else:  #345 (line in Coconut source)
                        return _coconut_tail_call_of(toJSONKey)(x.unwrap())  #345 (line in Coconut source)


            if not _coconut_match_check_1:  #346 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
                if TYPE_CHECKING:  #346 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #346 (line in Coconut source)
                    x = _coconut_sentinel  #346 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  #346 (line in Coconut source)
                    if not _coconut_match_kwargs:  #346 (line in Coconut source)
                        _coconut_match_check_1 = True  #346 (line in Coconut source)
                if _coconut_match_check_1:  #346 (line in Coconut source)
                    x = _coconut_match_set_name_x  #346 (line in Coconut source)
                    if _variant_base(type(x)) is not None and _all_nullary(_variant_base(type(x))):  #346 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(type(x).__name__)  #346 (line in Coconut source)
                    else:  #346 (line in Coconut source)
                        _coconut_match_check_1 = False  #346 (line in Coconut source)

            if not _coconut_match_check_1:  #347 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #347 (line in Coconut source)
                if TYPE_CHECKING:  #347 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #347 (line in Coconut source)
                if _coconut_match_args_len == 1:  #347 (line in Coconut source)
                    if not _coconut_match_kwargs:  #347 (line in Coconut source)
                        _coconut_match_check_1 = True  #347 (line in Coconut source)
                if _coconut_match_check_1:  #347 (line in Coconut source)

                    return nothing  #347 (line in Coconut source)



            if _coconut_match_check_1 is False:  #332 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSONKey:', _coconut_match_args)  #332 (line in Coconut source)
            return None  #332 (line in Coconut source)

    _coconut_recursive_func_1 = toJSONKey  #332 (line in Coconut source)



def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #350 (line in Coconut source)
    _coconut_where_keys_0 = (  #355 (line in Coconut source)
        (tuple)(  #358 (line in Coconut source)
        (map)(toJSONKey,  #357 (line in Coconut source)
        m.keys())))  #356 (line in Coconut source)


    return (Object(_coconut_frozendict({T.cast(T.Any, k).x: toJSON(v) for k, v in zip(_coconut_where_keys_0, m.values())}))  #351 (line in Coconut source)
        if all(((isinstance)(k, Just) for k in _coconut_where_keys_0))  #352 (line in Coconut source)
        else Array(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items()))))  #353 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #350 (line in Coconut source)


def _python_number(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float]:  #362 (line in Coconut source)
    return float(n) if (isinstance)(n, Scientific) else n  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_number)  #362 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def _plain(v: Value, number: _coconut.typing.Callable[[T.Any], T.Any]=_python_number) -> T.Any:  #365 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #366 (line in Coconut source)
    _coconut_case_match_to_2 = v  #367 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #368 (line in Coconut source)
    if TYPE_CHECKING:  #368 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #368 (line in Coconut source)
        _coconut_match_set_name_items = _coconut_sentinel  #368 (line in Coconut source)
        items = _coconut_sentinel  #368 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Object):  #368 (line in Coconut source)
        _coconut_match_temp_35 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Object and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Object, 'Object', 1)  #368 (line in Coconut source)
        if _coconut_match_temp_35 is not None:  #368 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_35[0]  #368 (line in Coconut source)
            _coconut_case_match_check_2 = True  #368 (line in Coconut source)
    if _coconut_case_match_check_2:  #368 (line in Coconut source)
        items = _coconut_match_set_name_items  #368 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #368 (line in Coconut source)
        return {k: _plain(item, number) for k, item in items.items()}  #369 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #370 (line in Coconut source)
        if TYPE_CHECKING:  #370 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #370 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #370 (line in Coconut source)
            elems = _coconut_sentinel  #370 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Array):  #370 (line in Coconut source)
            _coconut_match_temp_36 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Array and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Array, 'Array', 1)  #370 (line in Coconut source)
            if _coconut_match_temp_36 is not None:  #370 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_36[0]  #370 (line in Coconut source)
                _coconut_case_match_check_2 = True  #370 (line in Coconut source)
        if _coconut_case_match_check_2:  #370 (line in Coconut source)
            elems = _coconut_match_set_name_elems  #370 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #370 (line in Coconut source)
            return [_plain(e, number) for e in elems]  #371 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #372 (line in Coconut source)
        if TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #372 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #372 (line in Coconut source)
            text = _coconut_sentinel  #372 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, String):  #372 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is String and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, String, 'String', 1)  #372 (line in Coconut source)
            if _coconut_match_temp_37 is not None:  #372 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_37[0]  #372 (line in Coconut source)
                _coconut_case_match_check_2 = True  #372 (line in Coconut source)
        if _coconut_case_match_check_2:  #372 (line in Coconut source)
            text = _coconut_match_set_name_text  #372 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #372 (line in Coconut source)
            return text  #373 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #374 (line in Coconut source)
        if TYPE_CHECKING:  #374 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #374 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #374 (line in Coconut source)
            n = _coconut_sentinel  #374 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Number):  #374 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Number and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Number, 'Number', 1)  #374 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #374 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_38[0]  #374 (line in Coconut source)
                _coconut_case_match_check_2 = True  #374 (line in Coconut source)
        if _coconut_case_match_check_2:  #374 (line in Coconut source)
            n = _coconut_match_set_name_n  #374 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #374 (line in Coconut source)
            return _coconut_tail_call_of(number)(n)  #375 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #376 (line in Coconut source)
        if TYPE_CHECKING:  #376 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #376 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #376 (line in Coconut source)
            b = _coconut_sentinel  #376 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Bool):  #376 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Bool and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Bool, 'Bool', 1)  #376 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #376 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_39[0]  #376 (line in Coconut source)
                _coconut_case_match_check_2 = True  #376 (line in Coconut source)
        if _coconut_case_match_check_2:  #376 (line in Coconut source)
            b = _coconut_match_set_name_b  #376 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #376 (line in Coconut source)
            return b  #377 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #378 (line in Coconut source)
        return None  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #365 (line in Coconut source)


def _from_plain(x: T.Any) -> Value:  #382 (line in Coconut source)
    """The Value for json.loads's result."""  #383 (line in Coconut source)
    _coconut_case_match_to_3 = x  #384 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #385 (line in Coconut source)
    if TYPE_CHECKING:  #385 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #385 (line in Coconut source)
    if _coconut_case_match_to_3 is None:  #385 (line in Coconut source)
        _coconut_case_match_check_3 = True  #385 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #385 (line in Coconut source)
        return Null()  #386 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #387 (line in Coconut source)
        if TYPE_CHECKING:  #387 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #387 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_3, bool, 'bool', 0) is not None)):  #387 (line in Coconut source)
            _coconut_case_match_check_3 = True  #387 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #387 (line in Coconut source)
            return Bool(x)  #388 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #389 (line in Coconut source)
        if TYPE_CHECKING:  #389 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #389 (line in Coconut source)
        _coconut_case_match_check_3 = True  #389 (line in Coconut source)
        if _coconut_case_match_check_3:  #389 (line in Coconut source)
            _coconut_case_match_check_3 = False  #389 (line in Coconut source)
            if not _coconut_case_match_check_3:  #389 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_3, int, 'int', 0) is not None)):  #389 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #389 (line in Coconut source)

            if not _coconut_case_match_check_3:  #389 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_3, float, 'float', 0) is not None)):  #389 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #389 (line in Coconut source)

            if not _coconut_case_match_check_3:  #389 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Scientific):  #389 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_case_match_to_3, Scientific, 'Scientific', 2)  #389 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #389 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #389 (line in Coconut source)


        if _coconut_case_match_check_3 is True:  #389 (line in Coconut source)
            return Number(x)  #390 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #391 (line in Coconut source)
        if TYPE_CHECKING:  #391 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #391 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_3, str, 'str', 0) is not None)):  #391 (line in Coconut source)
            _coconut_case_match_check_3 = True  #391 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #391 (line in Coconut source)
            return String(x)  #392 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #393 (line in Coconut source)
        if TYPE_CHECKING:  #393 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #393 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, list)) and ((list is _coconut.list or _coconut_match_fields(_coconut_case_match_to_3, list, 'list', 0) is not None)):  #393 (line in Coconut source)
            _coconut_case_match_check_3 = True  #393 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #393 (line in Coconut source)
            return Array(tuple(map(_from_plain, x)))  #394 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #395 (line in Coconut source)
        return Object(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #382 (line in Coconut source)


class _NeedsAllDigits(Exception):  #399 (line in Coconut source)
    """Raised for a Value with a number that json.dumps would write as a different one."""  #400 (line in Coconut source)


if TYPE_CHECKING:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    def _plainest(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float, Scientific]:  #403 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #403 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #403 (line in Coconut source)
else:  #403 (line in Coconut source)
    @_coconut_tco  #403 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": '_coconut.typing.Union[int, float, Scientific]'})  #404 (line in Coconut source)
    def _plainest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #403 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #403 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #403 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #403 (line in Coconut source)

        if TYPE_CHECKING:  #403 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #403 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #403 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #403 (line in Coconut source)
        if not _coconut_match_check_2:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #406 (line in Coconut source)
            if TYPE_CHECKING:  #406 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #406 (line in Coconut source)
                n = _coconut_sentinel  #406 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #406 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_41  #406 (line in Coconut source)
                if not _coconut_match_kwargs:  #406 (line in Coconut source)
                    _coconut_match_check_2 = True  #406 (line in Coconut source)
            if _coconut_match_check_2:  #406 (line in Coconut source)
                n = _coconut_match_set_name_n  #406 (line in Coconut source)
                if not (isinstance)(n, Scientific):  #406 (line in Coconut source)
# (up to the exponent that aeson writes an integer out in full for)
                    return n  #406 (line in Coconut source)

                else:  #406 (line in Coconut source)
                    _coconut_match_check_2 = False  #406 (line in Coconut source)

        if not _coconut_match_check_2:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #408 (line in Coconut source)
            if TYPE_CHECKING:  #408 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #408 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #408 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #408 (line in Coconut source)
                n = _coconut_sentinel  #408 (line in Coconut source)
                e = _coconut_sentinel  #408 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #408 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Scientific):  #408 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_42  #408 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, Scientific, 'Scientific', 2)  #408 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #408 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_43[1]  #408 (line in Coconut source)
                        if not _coconut_match_kwargs:  #408 (line in Coconut source)
                            _coconut_match_check_2 = True  #408 (line in Coconut source)
            if _coconut_match_check_2:  #408 (line in Coconut source)
                n = _coconut_match_set_name_n  #408 (line in Coconut source)
                e = _coconut_match_set_name_e  #408 (line in Coconut source)
                if e <= 1024 and isInteger(n):  #408 (line in Coconut source)

                    return int(n)  #408 (line in Coconut source)
                else:  #408 (line in Coconut source)
                    _coconut_match_check_2 = False  #408 (line in Coconut source)

        if not _coconut_match_check_2:  #409 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #409 (line in Coconut source)
            if TYPE_CHECKING:  #409 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #409 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #409 (line in Coconut source)
                n = _coconut_sentinel  #409 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #409 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #409 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_44  #409 (line in Coconut source)
                if not _coconut_match_kwargs:  #409 (line in Coconut source)
                    _coconut_match_check_2 = True  #409 (line in Coconut source)
            if _coconut_match_check_2:  #409 (line in Coconut source)
                n = _coconut_match_set_name_n  #409 (line in Coconut source)

                return _coconut_tail_call_of(_simplest)(n)  #409 (line in Coconut source)



        if _coconut_match_check_2 is False:  #403 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plainest:', _coconut_match_args)  #403 (line in Coconut source)




def _dumpable(n: _coconut.typing.Union[int, float, Scientific]) -> T.Any:  #412 (line in Coconut source)
    """A number for json.dumps to write."""  #413 (line in Coconut source)
    plain = _plainest(n)  #414 (line in Coconut source)
    if (isinstance)(plain, Scientific):  #415 (line in Coconut source)
        raise _NeedsAllDigits()  #416 (line in Coconut source)
    return plain  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumpable)  #412 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def _dumps(v: Value, indent: _coconut.typing.Optional[int]) -> bytes:  #420 (line in Coconut source)
    try:  #421 (line in Coconut source)
        text = _json.dumps(_plain(v, _dumpable), **_style(indent))  #422 (line in Coconut source)
    except _NeedsAllDigits:  #423 (line in Coconut source)
        return _coconut_tail_call_of(_written(indent, "\n", v).encode)("utf-8")  #424 (line in Coconut source)
    return _coconut_tail_call_of(text.encode)("utf-8")  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumps)  #420 (line in Coconut source)


def _style(indent: _coconut.typing.Optional[int]) -> dict[str, T.Any]:  #428 (line in Coconut source)
    return {"indent": indent, "separators": (",", ":" if indent is None else ": "), "ensure_ascii": False, "allow_nan": False}  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style)  #428 (line in Coconut source)


if TYPE_CHECKING:  #432 (line in Coconut source)
    @_coconut_tco  #432 (line in Coconut source)
    def _written(indent: _coconut.typing.Optional[int], margin: str, v: Value) -> str:  #432 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #432 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #432 (line in Coconut source)
else:  #432 (line in Coconut source)
    @_coconut_tco  #432 (line in Coconut source)
    @_coconut_match_params('0 indent, margin, v', {"indent": '_coconut.typing.Optional[int]', "margin": 'str', "v": 'Value', "return": 'str'})  #433 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #432 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #432 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #432 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #432 (line in Coconut source)

        if TYPE_CHECKING:  #432 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #432 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #432 (line in Coconut source)
        if not _coconut_match_check_3:  #435 (line in Coconut source)
            if TYPE_CHECKING:  #435 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #435 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_sentinel  #435 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #435 (line in Coconut source)
                indent = _coconut_sentinel  #435 (line in Coconut source)
                margin = _coconut_sentinel  #435 (line in Coconut source)
                items = _coconut_sentinel  #435 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #435 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #435 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #435 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2]  #435 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Object):  #435 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Object and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, Object, 'Object', 1)  #435 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #435 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_46[0]  #435 (line in Coconut source)
                        if not _coconut_match_kwargs:  #435 (line in Coconut source)
                            _coconut_match_check_3 = True  #435 (line in Coconut source)
            if _coconut_match_check_3:  #435 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #435 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #435 (line in Coconut source)
                items = _coconut_match_set_name_items  #435 (line in Coconut source)
                if items:  #435 (line in Coconut source)

                    colon = ":" if indent is None else ": "  #436 (line in Coconut source)
                    inner = margin + " " * ((0 if indent is None else indent))  #437 (line in Coconut source)
                    return _coconut_tail_call_of(_bracketed)("{", "}", indent, margin, [  #438 (line in Coconut source)
                        _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item) for k, item in items.items()])  #439 (line in Coconut source)
                else:  #435 (line in Coconut source)
                    _coconut_match_check_3 = False  #435 (line in Coconut source)

        if not _coconut_match_check_3:  #441 (line in Coconut source)
            if TYPE_CHECKING:  #441 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #441 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #441 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_sentinel  #441 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #441 (line in Coconut source)
                indent = _coconut_sentinel  #441 (line in Coconut source)
                margin = _coconut_sentinel  #441 (line in Coconut source)
                elems = _coconut_sentinel  #441 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #441 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #441 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #441 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #441 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Array):  #441 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Array and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, Array, 'Array', 1)  #441 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #441 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_48[0]  #441 (line in Coconut source)
                        if not _coconut_match_kwargs:  #441 (line in Coconut source)
                            _coconut_match_check_3 = True  #441 (line in Coconut source)
            if _coconut_match_check_3:  #441 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #441 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #441 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #441 (line in Coconut source)
                if elems:  #441 (line in Coconut source)

                    return _coconut_tail_call_of(_bracketed)("[", "]", indent, margin, [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #442 (line in Coconut source)
                else:  #441 (line in Coconut source)
                    _coconut_match_check_3 = False  #441 (line in Coconut source)

        if not _coconut_match_check_3:  #443 (line in Coconut source)
            if TYPE_CHECKING:  #443 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #443 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #443 (line in Coconut source)
                n = _coconut_sentinel  #443 (line in Coconut source)
            if _coconut_match_args_len == 3:  #443 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #443 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Number):  #443 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Number and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Number, 'Number', 1)  #443 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #443 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_50[0]  #443 (line in Coconut source)
                        if not _coconut_match_kwargs:  #443 (line in Coconut source)
                            _coconut_match_check_3 = True  #443 (line in Coconut source)
            if _coconut_match_check_3:  #443 (line in Coconut source)
                n = _coconut_match_set_name_n  #443 (line in Coconut source)
                if (isinstance)(_plainest(n), Scientific):  #444 (line in Coconut source)

                    return _coconut_tail_call_of(formatScientific)(Generic(), nothing, T.cast(T.Any, n))  #445 (line in Coconut source)
                else:  #444 (line in Coconut source)
                    _coconut_match_check_3 = False  #443 (line in Coconut source)

        if not _coconut_match_check_3:  #446 (line in Coconut source)
            if TYPE_CHECKING:  #446 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #446 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #446 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #446 (line in Coconut source)
                indent = _coconut_sentinel  #446 (line in Coconut source)
                v = _coconut_sentinel  #446 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("indent" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #446 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #446 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #446 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_51  #446 (line in Coconut source)
                if not _coconut_match_kwargs:  #446 (line in Coconut source)
                    _coconut_match_check_3 = True  #446 (line in Coconut source)
            if _coconut_match_check_3:  #446 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #446 (line in Coconut source)
                v = _coconut_match_set_name_v  #446 (line in Coconut source)

                return _coconut_tail_call_of(_json.dumps)(_plain(v, _dumpable), **_style(indent))  #446 (line in Coconut source)



        if _coconut_match_check_3 is False:  #432 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written:', _coconut_match_args)  #432 (line in Coconut source)




def _bracketed(start: str, end: str, indent: _coconut.typing.Optional[int], margin: str, items: T.List[str]) -> str:  #449 (line in Coconut source)
    _coconut_where_gap_0 = "" if indent is None else margin + " " * indent  #451 (line in Coconut source)


    return start + ",{_coconut_format_0}".format(_coconut_format_0=(_coconut_where_gap_0)).join(["", *items])[1:] + ("" if indent is None else margin) + end  #450 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #449 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #454 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), None)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #454 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #463 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #467 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), indent)  #468 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #463 (line in Coconut source)


class _coconut_union_Result(_coconut.union_base):  #474 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #477 (line in Coconut source)
    __slots__ = ()  #474 (line in Coconut source)
    if TYPE_CHECKING:  #474 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Error], _coconut.typing.Type[Success]], ...]]'  #474 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result]]'  #474 (line in Coconut source)
    else:  #474 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #474 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #474 (line in Coconut source)
class Error(_coconut_union_Result, _coconut.typing.NamedTuple("Error", [("msg", 'str')]), _coconut.union_variant):  #478 (line in Coconut source)
    __slots__ = ()  #478 (line in Coconut source)
    _coconut_is_data = True  #478 (line in Coconut source)
    __match_args__ = ('msg',)  #478 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #478 (line in Coconut source)
    def __eq__(self, other):  #478 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #478 (line in Coconut source)
    def __hash__(self):  #478 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #478 (line in Coconut source)
    if not TYPE_CHECKING:  #478 (line in Coconut source)
        msg: str  #478 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #478 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #478 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #478 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #478 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #478 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #478 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #478 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #478 (line in Coconut source)
class Success(_coconut_union_Result, _coconut.typing.NamedTuple("Success", [("x", 'T.Any')]), _coconut.union_variant):  #479 (line in Coconut source)
    __slots__ = ()  #479 (line in Coconut source)
    _coconut_is_data = True  #479 (line in Coconut source)
    __match_args__ = ('x',)  #479 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #479 (line in Coconut source)
    def __eq__(self, other):  #479 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #479 (line in Coconut source)
    def __hash__(self):  #479 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #479 (line in Coconut source)
    if not TYPE_CHECKING:  #479 (line in Coconut source)
        x: T.Any  #479 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #479 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #479 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #479 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #479 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #479 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #479 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #479 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #479 (line in Coconut source)


if TYPE_CHECKING:  #474 (line in Coconut source)
    Result = Error | Success  #474 (line in Coconut source)
else:  #474 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #474 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #474 (line in Coconut source)
    Result = _coconut_union_Result  #474 (line in Coconut source)

@_coconut_tco  #482 (line in Coconut source)
def _type_name(tp: T.Any) -> str:  #482 (line in Coconut source)
    if TYPE_CHECKING:  #483 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #483 (line in Coconut source)
    else:  #483 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #483 (line in Coconut source)
        if _coconut_tail_operand_0:  #483 (line in Coconut source)
            return _coconut_tail_operand_0  #483 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)("typing.", "")  #483 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #482 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #486 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(tp_name), _coconut_format_1=(expected), _coconut_format_2=(_value_type_name(v))))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #486 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #490 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #491 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #493 (line in Coconut source)


    if (__coconut_none_coalesce_1__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None:  #492 (line in Coconut source)
        return _coconut_tail_call_of(Right)([r.x for r in _coconut_where_items_1])  #492 (line in Coconut source)
    return __coconut_none_coalesce_1__  #492 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #490 (line in Coconut source)


def _key_path(key: str) -> str:  #496 (line in Coconut source)
    return "." + key if key.isidentifier() else "[" + repr(key) + "]"  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_path)  #496 (line in Coconut source)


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
                    _coconut_match_temp_52 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #531 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_52  #531 (line in Coconut source)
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
                _coconut_match_temp_53 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #534 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_53  #534 (line in Coconut source)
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
                _coconut_match_temp_54 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #535 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_54  #535 (line in Coconut source)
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
                _coconut_match_temp_55 = _coconut_match_args[3]  #536 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Null):  #536 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is Null and _coconut.len(_coconut_match_temp_55) == 0 else _coconut_match_data_fields(_coconut_match_temp_55, Null, 'Null', 0)  #536 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #536 (line in Coconut source)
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
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #537 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #537 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_57  #537 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_58  #537 (line in Coconut source)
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
                    _coconut_match_temp_59 = _coconut_match_args[3]  #538 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, Bool):  #538 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is Bool and _coconut.len(_coconut_match_temp_59) == 1 else _coconut_match_data_fields(_coconut_match_temp_59, Bool, 'Bool', 1)  #538 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #538 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_60[0]  #538 (line in Coconut source)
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
                    _coconut_match_temp_61 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #539 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_61  #539 (line in Coconut source)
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
                    _coconut_match_temp_62 = _coconut_match_args[3]  #540 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Number):  #540 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is Number and _coconut.len(_coconut_match_temp_62) == 1 else _coconut_match_data_fields(_coconut_match_temp_62, Number, 'Number', 1)  #540 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #540 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_63[0]  #540 (line in Coconut source)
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
                    _coconut_match_temp_64 = _coconut_match_args[3]  #541 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Number):  #541 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Number and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, Number, 'Number', 1)  #541 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #541 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_65[0]  #541 (line in Coconut source)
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
                    _coconut_match_temp_66 = _coconut_match_args[3]  #542 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, Number):  #542 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Number and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, Number, 'Number', 1)  #542 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #542 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_67[0]  #542 (line in Coconut source)
                            if not _coconut_match_kwargs:  #542 (line in Coconut source)
                                _coconut_match_check_4 = True  #542 (line in Coconut source)
            if _coconut_match_check_4:  #542 (line in Coconut source)
                m = _coconut_match_set_name_m  #542 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing Int failed, unexpected floating number {_coconut_format_0}".format(_coconut_format_0=(m)))  #542 (line in Coconut source)

        if not _coconut_match_check_4:  #543 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #543 (line in Coconut source)
            if TYPE_CHECKING:  #543 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #543 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #543 (line in Coconut source)
                v = _coconut_sentinel  #543 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #543 (line in Coconut source)
                if _coconut_match_args[0] == int:  #543 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #543 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_68  #543 (line in Coconut source)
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
                    _coconut_match_temp_69 = _coconut_match_args[3]  #544 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, Number):  #544 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_temp_69 if _coconut_type(_coconut_match_temp_69) is Number and _coconut.len(_coconut_match_temp_69) == 1 else _coconut_match_data_fields(_coconut_match_temp_69, Number, 'Number', 1)  #544 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #544 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_70[0]  #544 (line in Coconut source)
                            if not _coconut_match_kwargs:  #544 (line in Coconut source)
                                _coconut_match_check_4 = True  #544 (line in Coconut source)
            if _coconut_match_check_4:  #544 (line in Coconut source)
                f = _coconut_match_set_name_f  #544 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(f))  #544 (line in Coconut source)

        if not _coconut_match_check_4:  #545 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #545 (line in Coconut source)
            if TYPE_CHECKING:  #545 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #545 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #545 (line in Coconut source)
                v = _coconut_sentinel  #545 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #545 (line in Coconut source)
                if _coconut_match_args[0] == float:  #545 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #545 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_71  #545 (line in Coconut source)
                    if not _coconut_match_kwargs:  #545 (line in Coconut source)
                        _coconut_match_check_4 = True  #545 (line in Coconut source)
            if _coconut_match_check_4:  #545 (line in Coconut source)
                v = _coconut_match_set_name_v  #545 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #545 (line in Coconut source)

        if not _coconut_match_check_4:  #546 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #546 (line in Coconut source)
            if TYPE_CHECKING:  #546 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #546 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #546 (line in Coconut source)
                text = _coconut_sentinel  #546 (line in Coconut source)
            if _coconut_match_args_len == 4:  #546 (line in Coconut source)
                if _coconut_match_args[0] == str:  #546 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[3]  #546 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_72, String):  #546 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_temp_72 if _coconut_type(_coconut_match_temp_72) is String and _coconut.len(_coconut_match_temp_72) == 1 else _coconut_match_data_fields(_coconut_match_temp_72, String, 'String', 1)  #546 (line in Coconut source)
                        if _coconut_match_temp_73 is not None:  #546 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_73[0]  #546 (line in Coconut source)
                            if not _coconut_match_kwargs:  #546 (line in Coconut source)
                                _coconut_match_check_4 = True  #546 (line in Coconut source)
            if _coconut_match_check_4:  #546 (line in Coconut source)
                text = _coconut_match_set_name_text  #546 (line in Coconut source)

                return _coconut_tail_call_of(Right)(text)  #546 (line in Coconut source)

        if not _coconut_match_check_4:  #547 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #547 (line in Coconut source)
            if TYPE_CHECKING:  #547 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #547 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #547 (line in Coconut source)
                v = _coconut_sentinel  #547 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #547 (line in Coconut source)
                if _coconut_match_args[0] == str:  #547 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #547 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_74  #547 (line in Coconut source)
                    if not _coconut_match_kwargs:  #547 (line in Coconut source)
                        _coconut_match_check_4 = True  #547 (line in Coconut source)
            if _coconut_match_check_4:  #547 (line in Coconut source)
                v = _coconut_match_set_name_v  #547 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #547 (line in Coconut source)

        if not _coconut_match_check_4:  #548 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #548 (line in Coconut source)
            if TYPE_CHECKING:  #548 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #548 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #548 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #548 (line in Coconut source)
                origin = _coconut_sentinel  #548 (line in Coconut source)
                v = _coconut_sentinel  #548 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #548 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #548 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #548 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_75  #548 (line in Coconut source)
                if not _coconut_match_kwargs:  #548 (line in Coconut source)
                    _coconut_match_check_4 = True  #548 (line in Coconut source)
            if _coconut_match_check_4:  #548 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #548 (line in Coconut source)
                v = _coconut_match_set_name_v  #548 (line in Coconut source)
                if (_is_subclass)(origin, int):  #548 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_int_type)(origin, v)  #548 (line in Coconut source)
                else:  #548 (line in Coconut source)
                    _coconut_match_check_4 = False  #548 (line in Coconut source)

        if not _coconut_match_check_4:  #549 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #549 (line in Coconut source)
            if TYPE_CHECKING:  #549 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #549 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #549 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #549 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #549 (line in Coconut source)
                args = _coconut_sentinel  #549 (line in Coconut source)
                tp = _coconut_sentinel  #549 (line in Coconut source)
                v = _coconut_sentinel  #549 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #549 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #549 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #549 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #549 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #549 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_76  #549 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_77  #549 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_78  #549 (line in Coconut source)
                    if not _coconut_match_kwargs:  #549 (line in Coconut source)
                        _coconut_match_check_4 = True  #549 (line in Coconut source)
            if _coconut_match_check_4:  #549 (line in Coconut source)
                args = _coconut_match_set_name_args  #549 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #549 (line in Coconut source)
                v = _coconut_match_set_name_v  #549 (line in Coconut source)

                return _coconut_tail_call_of(_parse_union)(tp, args, v)  #549 (line in Coconut source)

        if not _coconut_match_check_4:  #550 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #550 (line in Coconut source)
            if TYPE_CHECKING:  #550 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #550 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #550 (line in Coconut source)
                origin = _coconut_sentinel  #550 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #550 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #550 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[3]  #550 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Null):  #550 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is Null and _coconut.len(_coconut_match_temp_79) == 0 else _coconut_match_data_fields(_coconut_match_temp_79, Null, 'Null', 0)  #550 (line in Coconut source)
                    if _coconut_match_temp_80 is not None:  #550 (line in Coconut source)
                        if not _coconut_match_kwargs:  #550 (line in Coconut source)
                            _coconut_match_check_4 = True  #550 (line in Coconut source)
            if _coconut_match_check_4:  #550 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #550 (line in Coconut source)
                if origin is Maybe or origin is Just:  #550 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #550 (line in Coconut source)
                else:  #550 (line in Coconut source)
                    _coconut_match_check_4 = False  #550 (line in Coconut source)

        if not _coconut_match_check_4:  #551 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #551 (line in Coconut source)
            if TYPE_CHECKING:  #551 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #551 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #551 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #551 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #551 (line in Coconut source)
                origin = _coconut_sentinel  #551 (line in Coconut source)
                args = _coconut_sentinel  #551 (line in Coconut source)
                v = _coconut_sentinel  #551 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #551 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #551 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #551 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #551 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_81  #551 (line in Coconut source)
                if not _coconut_match_kwargs:  #551 (line in Coconut source)
                    _coconut_match_check_4 = True  #551 (line in Coconut source)
            if _coconut_match_check_4:  #551 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #551 (line in Coconut source)
                args = _coconut_match_set_name_args  #551 (line in Coconut source)
                v = _coconut_match_set_name_v  #551 (line in Coconut source)
                if origin is Maybe or origin is Just:  #551 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Just, _parse(args[0] if args else T.Any, v))  #551 (line in Coconut source)
                else:  #551 (line in Coconut source)
                    _coconut_match_check_4 = False  #551 (line in Coconut source)

        if not _coconut_match_check_4:  #554 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #554 (line in Coconut source)
            if TYPE_CHECKING:  #554 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #554 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #554 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #554 (line in Coconut source)
                args = _coconut_sentinel  #554 (line in Coconut source)
                items = _coconut_sentinel  #554 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #554 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #554 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #554 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_args[3]  #554 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_82, Object):  #554 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_match_temp_82 if _coconut_type(_coconut_match_temp_82) is Object and _coconut.len(_coconut_match_temp_82) == 1 else _coconut_match_data_fields(_coconut_match_temp_82, Object, 'Object', 1)  #554 (line in Coconut source)
                        if _coconut_match_temp_83 is not None:  #554 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_83[0]  #554 (line in Coconut source)
                            if not _coconut_match_kwargs:  #554 (line in Coconut source)
                                _coconut_match_check_4 = True  #554 (line in Coconut source)
            if _coconut_match_check_4:  #554 (line in Coconut source)
                args = _coconut_match_set_name_args  #554 (line in Coconut source)
                items = _coconut_match_set_name_items  #554 (line in Coconut source)
                if len(items) == 1 and ("Left" in items or "Right" in items):  #554 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_either)(args, items)  #555 (line in Coconut source)
                else:  #554 (line in Coconut source)
                    _coconut_match_check_4 = False  #554 (line in Coconut source)

        if not _coconut_match_check_4:  #557 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #557 (line in Coconut source)
            if _coconut_match_args_len == 4:  #557 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #557 (line in Coconut source)
                    if not _coconut_match_kwargs:  #557 (line in Coconut source)
                        _coconut_match_check_4 = True  #557 (line in Coconut source)
            if _coconut_match_check_4:  #557 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #557 (line in Coconut source)
                    'parsing Either failed, expected an object with a single property "Left" or "Right"')  #558 (line in Coconut source)

        if not _coconut_match_check_4:  #560 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #560 (line in Coconut source)
            if TYPE_CHECKING:  #560 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #560 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #560 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #560 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #560 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #560 (line in Coconut source)
                origin = _coconut_sentinel  #560 (line in Coconut source)
                args = _coconut_sentinel  #560 (line in Coconut source)
                tp = _coconut_sentinel  #560 (line in Coconut source)
                elems = _coconut_sentinel  #560 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #560 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #560 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #560 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #560 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[2]  #560 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[3]  #560 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_84, Array):  #560 (line in Coconut source)
                        _coconut_match_temp_85 = _coconut_match_temp_84 if _coconut_type(_coconut_match_temp_84) is Array and _coconut.len(_coconut_match_temp_84) == 1 else _coconut_match_data_fields(_coconut_match_temp_84, Array, 'Array', 1)  #560 (line in Coconut source)
                        if _coconut_match_temp_85 is not None:  #560 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_85[0]  #560 (line in Coconut source)
                            if not _coconut_match_kwargs:  #560 (line in Coconut source)
                                _coconut_match_check_4 = True  #560 (line in Coconut source)
            if _coconut_match_check_4:  #560 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #560 (line in Coconut source)
                args = _coconut_match_set_name_args  #560 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #560 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #560 (line in Coconut source)

                return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #560 (line in Coconut source)

        if not _coconut_match_check_4:  #561 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #561 (line in Coconut source)
            if TYPE_CHECKING:  #561 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #561 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #561 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #561 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #561 (line in Coconut source)
                origin = _coconut_sentinel  #561 (line in Coconut source)
                tp = _coconut_sentinel  #561 (line in Coconut source)
                v = _coconut_sentinel  #561 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #561 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #561 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #561 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #561 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #561 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_86  #561 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_87  #561 (line in Coconut source)
                    if not _coconut_match_kwargs:  #561 (line in Coconut source)
                        _coconut_match_check_4 = True  #561 (line in Coconut source)
            if _coconut_match_check_4:  #561 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #561 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #561 (line in Coconut source)
                v = _coconut_match_set_name_v  #561 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #561 (line in Coconut source)

        if not _coconut_match_check_4:  #562 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #562 (line in Coconut source)
            if TYPE_CHECKING:  #562 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #562 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #562 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #562 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #562 (line in Coconut source)
                origin = _coconut_sentinel  #562 (line in Coconut source)
                args = _coconut_sentinel  #562 (line in Coconut source)
                items = _coconut_sentinel  #562 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #562 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #562 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #562 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[3]  #562 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, Object):  #562 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_temp_88 if _coconut_type(_coconut_match_temp_88) is Object and _coconut.len(_coconut_match_temp_88) == 1 else _coconut_match_data_fields(_coconut_match_temp_88, Object, 'Object', 1)  #562 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #562 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_89[0]  #562 (line in Coconut source)
                        if not _coconut_match_kwargs:  #562 (line in Coconut source)
                            _coconut_match_check_4 = True  #562 (line in Coconut source)
            if _coconut_match_check_4:  #562 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #562 (line in Coconut source)
                args = _coconut_match_set_name_args  #562 (line in Coconut source)
                items = _coconut_match_set_name_items  #562 (line in Coconut source)
                if origin in _MAPPINGS:  #562 (line in Coconut source)
# (keys that aren't text are written as an Array of pairs)
                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #562 (line in Coconut source)

                else:  #562 (line in Coconut source)
                    _coconut_match_check_4 = False  #562 (line in Coconut source)

        if not _coconut_match_check_4:  #564 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #564 (line in Coconut source)
            if TYPE_CHECKING:  #564 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #564 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #564 (line in Coconut source)
                _coconut_match_set_name_key_tp = _coconut_sentinel  #564 (line in Coconut source)
                _coconut_match_set_name_value_tp = _coconut_sentinel  #564 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #564 (line in Coconut source)
                origin = _coconut_sentinel  #564 (line in Coconut source)
                key_tp = _coconut_sentinel  #564 (line in Coconut source)
                value_tp = _coconut_sentinel  #564 (line in Coconut source)
                elems = _coconut_sentinel  #564 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #564 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #564 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[1]  #564 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[3]  #564 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_90, _coconut.list) or _coconut.isinstance(_coconut_match_temp_90, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_90) == 2) and (_coconut.isinstance(_coconut_match_temp_91, Array)):  #564 (line in Coconut source)
                    _coconut_match_set_name_key_tp = _coconut_match_temp_90[0]  #564 (line in Coconut source)
                    _coconut_match_set_name_value_tp = _coconut_match_temp_90[1]  #564 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_temp_91 if _coconut_type(_coconut_match_temp_91) is Array and _coconut.len(_coconut_match_temp_91) == 1 else _coconut_match_data_fields(_coconut_match_temp_91, Array, 'Array', 1)  #564 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #564 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_92[0]  #564 (line in Coconut source)
                        if not _coconut_match_kwargs:  #564 (line in Coconut source)
                            _coconut_match_check_4 = True  #564 (line in Coconut source)
            if _coconut_match_check_4:  #564 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #564 (line in Coconut source)
                key_tp = _coconut_match_set_name_key_tp  #564 (line in Coconut source)
                value_tp = _coconut_match_set_name_value_tp  #564 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #564 (line in Coconut source)
                if origin in _MAPPINGS and key_tp not in (str, int):  #564 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_90, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_90, _coconut.str_like_types)):  #564 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_as:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #564 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(elems)))  #565 (line in Coconut source)
                else:  #564 (line in Coconut source)
                    _coconut_match_check_4 = False  #564 (line in Coconut source)

        if not _coconut_match_check_4:  #566 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #566 (line in Coconut source)
            if TYPE_CHECKING:  #566 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #566 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #566 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #566 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #566 (line in Coconut source)
                origin = _coconut_sentinel  #566 (line in Coconut source)
                tp = _coconut_sentinel  #566 (line in Coconut source)
                v = _coconut_sentinel  #566 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #566 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #566 (line in Coconut source)
                _coconut_match_temp_93 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #566 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #566 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_93  #566 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_94  #566 (line in Coconut source)
                if not _coconut_match_kwargs:  #566 (line in Coconut source)
                    _coconut_match_check_4 = True  #566 (line in Coconut source)
            if _coconut_match_check_4:  #566 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #566 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #566 (line in Coconut source)
                v = _coconut_match_set_name_v  #566 (line in Coconut source)
                if origin in _MAPPINGS:  #566 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #566 (line in Coconut source)
                else:  #566 (line in Coconut source)
                    _coconut_match_check_4 = False  #566 (line in Coconut source)

        if not _coconut_match_check_4:  #567 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #567 (line in Coconut source)
            if TYPE_CHECKING:  #567 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #567 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #567 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #567 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #567 (line in Coconut source)
                origin = _coconut_sentinel  #567 (line in Coconut source)
                args = _coconut_sentinel  #567 (line in Coconut source)
                v = _coconut_sentinel  #567 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #567 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #567 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #567 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #567 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_95  #567 (line in Coconut source)
                if not _coconut_match_kwargs:  #567 (line in Coconut source)
                    _coconut_match_check_4 = True  #567 (line in Coconut source)
            if _coconut_match_check_4:  #567 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #567 (line in Coconut source)
                args = _coconut_match_set_name_args  #567 (line in Coconut source)
                v = _coconut_match_set_name_v  #567 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #567 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin, _parse(_wrapped(origin, args), v))  #567 (line in Coconut source)
                else:  #567 (line in Coconut source)
                    _coconut_match_check_4 = False  #567 (line in Coconut source)

        if not _coconut_match_check_4:  #568 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #568 (line in Coconut source)
            if TYPE_CHECKING:  #568 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #568 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #568 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #568 (line in Coconut source)
                tp = _coconut_sentinel  #568 (line in Coconut source)
                v = _coconut_sentinel  #568 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #568 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #568 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #568 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_96  #568 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_97  #568 (line in Coconut source)
                if not _coconut_match_kwargs:  #568 (line in Coconut source)
                    _coconut_match_check_4 = True  #568 (line in Coconut source)
            if _coconut_match_check_4:  #568 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #568 (line in Coconut source)
                v = _coconut_match_set_name_v  #568 (line in Coconut source)
                if _is_data(tp):  #568 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseJSON)(defaultOptions, tp, v)  #568 (line in Coconut source)
                else:  #568 (line in Coconut source)
                    _coconut_match_check_4 = False  #568 (line in Coconut source)

        if not _coconut_match_check_4:  #569 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #569 (line in Coconut source)
            if TYPE_CHECKING:  #569 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #569 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #569 (line in Coconut source)
                tp = _coconut_sentinel  #569 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #569 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #569 (line in Coconut source)
                if not _coconut_match_kwargs:  #569 (line in Coconut source)
                    _coconut_match_check_4 = True  #569 (line in Coconut source)
            if _coconut_match_check_4:  #569 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #569 (line in Coconut source)

                raise TypeError("no FromJSON instance for " + _type_name(tp))  #570 (line in Coconut source)



        if _coconut_match_check_4 is False:  #528 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as:', _coconut_match_args)  #528 (line in Coconut source)




def _is_subclass(origin: T.Any, cls: type) -> bool:  #573 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, cls)  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #573 (line in Coconut source)


def _wrapped(newtype: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #576 (line in Coconut source)
    """The type that a newtype wraps."""  #577 (line in Coconut source)
    return (  #578 (line in Coconut source)
        (next)(  #581 (line in Coconut source)
        (iter)(  #580 (line in Coconut source)
        field_types(newtype, args).values())))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #576 (line in Coconut source)


def _is_data(tp: T.Any) -> bool:  #585 (line in Coconut source)
    """Whether tp is a data type or a union."""  #586 (line in Coconut source)
    _coconut_where_origin_2 = type_parts(tp)[0]  #588 (line in Coconut source)


    return (hasattr)(_coconut_where_origin_2, "_fields") or (isinstance)(_coconut_where_origin_2, type) and bool(_cases(_coconut_where_origin_2))  #587 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #585 (line in Coconut source)


if TYPE_CHECKING:  #591 (line in Coconut source)
    @_coconut_tco  #591 (line in Coconut source)
    def _bounded(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _coconut.typing.Union[int, float, Scientific]]:  #591 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #591 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #591 (line in Coconut source)
else:  #591 (line in Coconut source)
    @_coconut_tco  #591 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _coconut.typing.Union[int, float, Scientific]]'})  #592 (line in Coconut source)
    def _bounded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #591 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #591 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #591 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #591 (line in Coconut source)

        if TYPE_CHECKING:  #591 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #591 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #591 (line in Coconut source)
        if not _coconut_match_check_5:  #594 (line in Coconut source)
            if TYPE_CHECKING:  #594 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_sentinel  #594 (line in Coconut source)
                e = _coconut_sentinel  #594 (line in Coconut source)
            if _coconut_match_args_len == 1:  #594 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0]  #594 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_98, Scientific):  #594 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_fields(_coconut_match_temp_98, Scientific, 'Scientific', 2)  #594 (line in Coconut source)
                    if _coconut_match_temp_99 is not None:  #594 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_99[1]  #594 (line in Coconut source)
                        if not _coconut_match_kwargs:  #594 (line in Coconut source)
                            _coconut_match_check_5 = True  #594 (line in Coconut source)
            if _coconut_match_check_5:  #594 (line in Coconut source)
                e = _coconut_match_set_name_e  #594 (line in Coconut source)
                if abs(e) > 1024:  #594 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #594 (line in Coconut source)
                        "found a number with exponent {_coconut_format_0}, but it must not be greater than 1024 (or less than -1024)".format(_coconut_format_0=(e)))  #595 (line in Coconut source)
                else:  #594 (line in Coconut source)
                    _coconut_match_check_5 = False  #594 (line in Coconut source)

        if not _coconut_match_check_5:  #597 (line in Coconut source)
            if TYPE_CHECKING:  #597 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #597 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #597 (line in Coconut source)
                n = _coconut_sentinel  #597 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #597 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #597 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_100  #597 (line in Coconut source)
                if not _coconut_match_kwargs:  #597 (line in Coconut source)
                    _coconut_match_check_5 = True  #597 (line in Coconut source)
            if _coconut_match_check_5:  #597 (line in Coconut source)
                n = _coconut_match_set_name_n  #597 (line in Coconut source)

                return _coconut_tail_call_of(Right)(n)  #597 (line in Coconut source)



        if _coconut_match_check_5 is False:  #591 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounded:', _coconut_match_args)  #591 (line in Coconut source)




@_coconut_tco  #600 (line in Coconut source)
def _parse_integral(n: T.Any) -> Either:  #600 (line in Coconut source)
    if isInteger(n):  #601 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(n))  #601 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing Int failed, unexpected floating number {_coconut_format_0}".format(_coconut_format_0=(n)))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_integral)  #600 (line in Coconut source)


if TYPE_CHECKING:  #604 (line in Coconut source)
    @_coconut_tco  #604 (line in Coconut source)
    def _exact(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _Fraction]:  #604 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #604 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #604 (line in Coconut source)
else:  #604 (line in Coconut source)
    @_coconut_tco  #604 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _Fraction]'})  #605 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #604 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #604 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #604 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #604 (line in Coconut source)

        if TYPE_CHECKING:  #604 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #604 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #604 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #604 (line in Coconut source)
        if not _coconut_match_check_6:  #607 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #607 (line in Coconut source)
            if TYPE_CHECKING:  #607 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #607 (line in Coconut source)
                n = _coconut_sentinel  #607 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #607 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #607 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_101, Scientific):  #607 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_101  #607 (line in Coconut source)
                    if not _coconut_match_kwargs:  #607 (line in Coconut source)
                        _coconut_match_check_6 = True  #607 (line in Coconut source)
            if _coconut_match_check_6:  #607 (line in Coconut source)
                n = _coconut_match_set_name_n  #607 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_Fraction, _bounded(n))  #607 (line in Coconut source)

        if not _coconut_match_check_6:  #608 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #608 (line in Coconut source)
            if TYPE_CHECKING:  #608 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #608 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #608 (line in Coconut source)
                n = _coconut_sentinel  #608 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #608 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #608 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_102  #608 (line in Coconut source)
                if not _coconut_match_kwargs:  #608 (line in Coconut source)
                    _coconut_match_check_6 = True  #608 (line in Coconut source)
            if _coconut_match_check_6:  #608 (line in Coconut source)
                n = _coconut_match_set_name_n  #608 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(str(n)))  #608 (line in Coconut source)



        if _coconut_match_check_6 is False:  #604 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact:', _coconut_match_args)  #604 (line in Coconut source)




@_coconut_tco  #611 (line in Coconut source)
def _parse_int_type(tp: T.Any, v: Value) -> Either:  #611 (line in Coconut source)
    """Natural, or one of the sized integers of Data.Int and Data.Word."""  #612 (line in Coconut source)
    return _coconut_tail_call_of(_parse(int, v).__bind__)(lambda n:  #613 (line in Coconut source)
        (lambda x: (  #614 (line in Coconut source)
            Right(x) if x is not None and int(x) == n  #615 (line in Coconut source)
            else Left("parsing {_coconut_format_0} failed, value is out of range: {_coconut_format_1}".format(_coconut_format_0=(tp.__name__), _coconut_format_1=(n)))))(  #616 (line in Coconut source)
        (safe_call(tp, n)).result_or(None)))  #614 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_int_type)  #611 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #621 (line in Coconut source)
    if (__coconut_none_coalesce_2__ := next((r for r in (_parse(a, v) for a in args) if (isinstance)(r, Right)), None)) is None:  #622 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #622 (line in Coconut source)
            "parsing {_coconut_format_0} failed, no alternative matched {_coconut_format_1}".format(_coconut_format_0=(_type_name(tp)), _coconut_format_1=(_value_type_name(v))))  #623 (line in Coconut source)
    return __coconut_none_coalesce_2__  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #621 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #627 (line in Coconut source)
    if "Left" in items:  #629 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"])))  #628 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Right, _at('.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"])))  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #627 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #634 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #635 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping, frozendict)  #636 (line in Coconut source)


if TYPE_CHECKING:  #639 (line in Coconut source)
    @_coconut_tco  #639 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #639 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #639 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #639 (line in Coconut source)
else:  #639 (line in Coconut source)
    @_coconut_tco  #639 (line in Coconut source)
    @_coconut_match_params('1 tp, origin, args, elems', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "elems": 'T.Tuple[Value, ...]', "return": 'Either'})  #640 (line in Coconut source)
    def _parse_array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #639 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #639 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #639 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #639 (line in Coconut source)

        if TYPE_CHECKING:  #639 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #639 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #639 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #639 (line in Coconut source)
        if not _coconut_match_check_7:  #643 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #643 (line in Coconut source)
            if TYPE_CHECKING:  #643 (line in Coconut source)
                _coconut_match_set_name_elem_tp = _coconut_sentinel  #643 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #643 (line in Coconut source)
                elem_tp = _coconut_sentinel  #643 (line in Coconut source)
                elems = _coconut_sentinel  #643 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #643 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #643 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_args[2]  #643 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #643 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_103, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_103, _coconut.list) or _coconut.isinstance(_coconut_match_temp_103, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_103) == 2) and (_coconut_match_temp_103[1] == Ellipsis):  #643 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_103[0]  #643 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_104  #643 (line in Coconut source)
                        if not _coconut_match_kwargs:  #643 (line in Coconut source)
                            _coconut_match_check_7 = True  #643 (line in Coconut source)
            if _coconut_match_check_7:  #643 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #643 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #643 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_103, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_103, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_103, _coconut.str_like_types)):  #643 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_array:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #643 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #643 (line in Coconut source)

        if not _coconut_match_check_7:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #644 (line in Coconut source)
            if TYPE_CHECKING:  #644 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #644 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #644 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #644 (line in Coconut source)
                args = _coconut_sentinel  #644 (line in Coconut source)
                elems = _coconut_sentinel  #644 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #644 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #644 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #644 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #644 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_105  #644 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_106  #644 (line in Coconut source)
                    if not _coconut_match_kwargs:  #644 (line in Coconut source)
                        _coconut_match_check_7 = True  #644 (line in Coconut source)
            if _coconut_match_check_7:  #644 (line in Coconut source)
                args = _coconut_match_set_name_args  #644 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #644 (line in Coconut source)
                if args and len(args) != len(elems):  #644 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #644 (line in Coconut source)
                        "parsing {_coconut_format_0}-tuple failed, expected an array of length {_coconut_format_1}, but encountered an array of length {_coconut_format_2}".format(_coconut_format_0=(len(args)), _coconut_format_1=(len(args)), _coconut_format_2=(len(elems))))  #645 (line in Coconut source)
                else:  #644 (line in Coconut source)
                    _coconut_match_check_7 = False  #644 (line in Coconut source)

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
                    _coconut_match_temp_107 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #647 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #647 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_107  #647 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_108  #647 (line in Coconut source)
                    if not _coconut_match_kwargs:  #647 (line in Coconut source)
                        _coconut_match_check_7 = True  #647 (line in Coconut source)
            if _coconut_match_check_7:  #647 (line in Coconut source)
                args = _coconut_match_set_name_args  #647 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #647 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #647 (line in Coconut source)

        if not _coconut_match_check_7:  #648 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #648 (line in Coconut source)
            if TYPE_CHECKING:  #648 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #648 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #648 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #648 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #648 (line in Coconut source)
                origin = _coconut_sentinel  #648 (line in Coconut source)
                args = _coconut_sentinel  #648 (line in Coconut source)
                elems = _coconut_sentinel  #648 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #648 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #648 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #648 (line in Coconut source)
                _coconut_match_temp_111 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #648 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_109  #648 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_110  #648 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_111  #648 (line in Coconut source)
                if not _coconut_match_kwargs:  #648 (line in Coconut source)
                    _coconut_match_check_7 = True  #648 (line in Coconut source)
            if _coconut_match_check_7:  #648 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #648 (line in Coconut source)
                args = _coconut_match_set_name_args  #648 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #648 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #648 (line in Coconut source)
                    origin if origin in (list, frozenset, set) else list if origin in _SEQUENCES else frozenset,  #649 (line in Coconut source)
                    _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #648 (line in Coconut source)



        if _coconut_match_check_7 is False:  #639 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array:', _coconut_match_args)  #639 (line in Coconut source)




@_coconut_tco  #653 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #653 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at("[{_coconut_format_0}]".format(_coconut_format_0=(i)), _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #653 (line in Coconut source)


if TYPE_CHECKING:  #657 (line in Coconut source)
    @_coconut_tco  #657 (line in Coconut source)
    def fromJSONKey(tp: T.Any, key: str) -> Either:  #657 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #657 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #657 (line in Coconut source)
else:  #657 (line in Coconut source)
    @_coconut_tco  #657 (line in Coconut source)
    @_coconut_match_params('0 tp, key', {"tp": 'T.Any', "key": 'str', "return": 'Either'})  #663 (line in Coconut source)
    def fromJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #657 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #657 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #657 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #657 (line in Coconut source)

        if TYPE_CHECKING:  #657 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #657 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #657 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #657 (line in Coconut source)
        if not _coconut_match_check_8:  #665 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #665 (line in Coconut source)
            if TYPE_CHECKING:  #665 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #665 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #665 (line in Coconut source)
                tp = _coconut_sentinel  #665 (line in Coconut source)
                key = _coconut_sentinel  #665 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #665 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #665 (line in Coconut source)
                _coconut_match_temp_113 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #665 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_112  #665 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_113  #665 (line in Coconut source)
                if not _coconut_match_kwargs:  #665 (line in Coconut source)
                    _coconut_match_check_8 = True  #665 (line in Coconut source)
            if _coconut_match_check_8:  #665 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #665 (line in Coconut source)
                key = _coconut_match_set_name_key  #665 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__parseJSONKey__"):  #666 (line in Coconut source)

                    return _coconut_tail_call_of(method(type_parts(tp)[0], "__parseJSONKey__"))(key)  #667 (line in Coconut source)
                else:  #666 (line in Coconut source)
                    _coconut_match_check_8 = False  #665 (line in Coconut source)

        if not _coconut_match_check_8:  #668 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #668 (line in Coconut source)
            if TYPE_CHECKING:  #668 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #668 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #668 (line in Coconut source)
                key = _coconut_sentinel  #668 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #668 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #668 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #668 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_114  #668 (line in Coconut source)
                    if not _coconut_match_kwargs:  #668 (line in Coconut source)
                        _coconut_match_check_8 = True  #668 (line in Coconut source)
            if _coconut_match_check_8:  #668 (line in Coconut source)
                key = _coconut_match_set_name_key  #668 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(  #668 (line in Coconut source)
                    key, Left("parsing Bool failed, cannot parse key {_coconut_format_0!r} into Bool".format(_coconut_format_0=(key))))  #669 (line in Coconut source)

        if not _coconut_match_check_8:  #671 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #671 (line in Coconut source)
            if TYPE_CHECKING:  #671 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #671 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #671 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #671 (line in Coconut source)
                tp = _coconut_sentinel  #671 (line in Coconut source)
                key = _coconut_sentinel  #671 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #671 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #671 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #671 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_115  #671 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_116  #671 (line in Coconut source)
                if not _coconut_match_kwargs:  #671 (line in Coconut source)
                    _coconut_match_check_8 = True  #671 (line in Coconut source)
            if _coconut_match_check_8:  #671 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #671 (line in Coconut source)
                key = _coconut_match_set_name_key  #671 (line in Coconut source)
                if (_is_subclass)(tp, int) or tp is float:  #671 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right,  #673 (line in Coconut source)
                        safe_call(tp, key)))  #672 (line in Coconut source)
                        .result_or)(Left("parsing {_coconut_format_0} failed, could not parse key {_coconut_format_1!r}".format(_coconut_format_0=(_haskell_names.get(tp, tp.__name__)), _coconut_format_1=(key))))  #674 (line in Coconut source)
                else:  #671 (line in Coconut source)
                    _coconut_match_check_8 = False  #671 (line in Coconut source)

        if not _coconut_match_check_8:  #676 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #676 (line in Coconut source)
            if TYPE_CHECKING:  #676 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #676 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #676 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #676 (line in Coconut source)
                tp = _coconut_sentinel  #676 (line in Coconut source)
                key = _coconut_sentinel  #676 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #676 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #676 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #676 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_117  #676 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_118  #676 (line in Coconut source)
                if not _coconut_match_kwargs:  #676 (line in Coconut source)
                    _coconut_match_check_8 = True  #676 (line in Coconut source)
            if _coconut_match_check_8:  #676 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #676 (line in Coconut source)
                key = _coconut_match_set_name_key  #676 (line in Coconut source)
                if (_is_subclass)(type_parts(tp)[0], Wrapper):  #676 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type_parts(tp)[0], fromJSONKey(_wrapped(*type_parts(tp)), key))  #677 (line in Coconut source)
                else:  #676 (line in Coconut source)
                    _coconut_match_check_8 = False  #676 (line in Coconut source)

        if not _coconut_match_check_8:  #679 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #679 (line in Coconut source)
            if TYPE_CHECKING:  #679 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #679 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #679 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #679 (line in Coconut source)
                tp = _coconut_sentinel  #679 (line in Coconut source)
                key = _coconut_sentinel  #679 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #679 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #679 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #679 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_119  #679 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_120  #679 (line in Coconut source)
                if not _coconut_match_kwargs:  #679 (line in Coconut source)
                    _coconut_match_check_8 = True  #679 (line in Coconut source)
            if _coconut_match_check_8:  #679 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #679 (line in Coconut source)
                key = _coconut_match_set_name_key  #679 (line in Coconut source)
                if _is_data(tp):  #679 (line in Coconut source)

                    return _coconut_tail_call_of(_parse)(tp, String(key))  #679 (line in Coconut source)
                else:  #679 (line in Coconut source)
                    _coconut_match_check_8 = False  #679 (line in Coconut source)

        if not _coconut_match_check_8:  #680 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #680 (line in Coconut source)
            if TYPE_CHECKING:  #680 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #680 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #680 (line in Coconut source)
                key = _coconut_sentinel  #680 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #680 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #680 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_121  #680 (line in Coconut source)
                if not _coconut_match_kwargs:  #680 (line in Coconut source)
                    _coconut_match_check_8 = True  #680 (line in Coconut source)
            if _coconut_match_check_8:  #680 (line in Coconut source)
                key = _coconut_match_set_name_key  #680 (line in Coconut source)

                return _coconut_tail_call_of(Right)(key)  #680 (line in Coconut source)



        if _coconut_match_check_8 is False:  #657 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromJSONKey:', _coconut_match_args)  #657 (line in Coconut source)




_haskell_names = {int: "Int", float: "Double"}  #683 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #686 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #691 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #692 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(dict, _sequence(  #687 (line in Coconut source)
        (_at(_key_path(k), (_both)(fromJSONKey(_coconut_where_key_tp_0, k), _parse(_coconut_where_value_tp_0, item)))  #688 (line in Coconut source)
        for k, item in items.items())))  #689 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #686 (line in Coconut source)


@_coconut_tco  #695 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #695 (line in Coconut source)
    if (isinstance)(a, Left):  #696 (line in Coconut source)
        return a  #696 (line in Coconut source)
    if (isinstance)(b, Left):  #696 (line in Coconut source)
        return b  #696 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #695 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def genericParseJSON(opts: Options, tp: T.Any, v: Value) -> Either:  #699 (line in Coconut source)
    """
    genericParseJSON :: (Generic a, GFromJSON (Rep a)) => Options -> Value -> Parser a
    -- parses a data type, or a union, as opts say
    """  #703 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_1 = type_parts(tp)  #709 (line in Coconut source)


    if (hasattr)(_coconut_where_origin_3, "_fields") and not opts.tagSingleConstructors:  #706 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(opts, _coconut_where_origin_3, _coconut_where_args_1, _coconut_where_origin_3, v)  #705 (line in Coconut source)
    return _coconut_tail_call_of(_parse_variant)(opts, _coconut_where_origin_3, _coconut_where_args_1, _cases(_coconut_where_origin_3) or (_coconut_where_origin_3,), v)  #707 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseJSON)  #699 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def _parse_data(opts: Options, cls: T.Any, args: T.Tuple[T.Any, ...], owner: T.Any, v: Value) -> Either:  #712 (line in Coconut source)
    """A data type (or a variant of the union owner) from an Object of its fields."""  #713 (line in Coconut source)
    types = field_types(cls, args, owner)  #714 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(types) == 1 and _variant_base(cls) is None:  #715 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, _parse(types[cls._fields[0]], v))  #716 (line in Coconut source)
    if not (isinstance)(v, Object):  #717 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #718 (line in Coconut source)
    unknown = v.items.keys() - {*map(opts.fieldLabelModifier, types), _tag_field(opts.sumEncoding)}  #719 (line in Coconut source)
    if opts.rejectUnknownFields and unknown:  #720 (line in Coconut source)
        return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, unknown fields: {_coconut_format_1!r}".format(_coconut_format_0=(cls.__name__), _coconut_format_1=(sorted(unknown))))  #721 (line in Coconut source)
    fields = (_parse_field(opts, cls, tp, v.items, name) for name, tp in types.items())  #722 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda values: cls(*values), _sequence(fields))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #712 (line in Coconut source)


def _tag_field(encoding: SumEncoding) -> _coconut.typing.Optional[str]:  #726 (line in Coconut source)
    return encoding.tagFieldName if (isinstance)(encoding, TaggedObject) else None  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_field)  #726 (line in Coconut source)


@_coconut_tco  #729 (line in Coconut source)
def _parse_field(opts: Options, cls: T.Any, tp: T.Any, items: T.Mapping[str, Value], name: str) -> Either:  #729 (line in Coconut source)
    """The field called name (of type tp) of a cls, from the items of an Object."""  #730 (line in Coconut source)
    label = opts.fieldLabelModifier(name)  #731 (line in Coconut source)
    if label in items:  #732 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(label), _parse(tp, items[label]))  #733 (line in Coconut source)
    if name in cls._field_defaults:  #734 (line in Coconut source)
        return _coconut_tail_call_of(Right)(cls._field_defaults[name])  #735 (line in Coconut source)
    if opts.allowOmittedFields and _is_optional(tp):  #736 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(Just[T.Any], omittedField(tp)).x)  #737 (line in Coconut source)
    return _coconut_tail_call_of(Left)('parsing {_coconut_format_0} failed, key "{_coconut_format_1}" not found'.format(_coconut_format_0=(cls.__name__), _coconut_format_1=(label)))  #738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #729 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def omittedField(tp: T.Any) -> Maybe:  #741 (line in Coconut source)
    """
    omittedField :: FromJSON a => Maybe a
    -- what a missing field of type tp is, if it can be missing
    """  #745 (line in Coconut source)
    if not _is_optional(tp):  #746 (line in Coconut source)
        return nothing  #746 (line in Coconut source)
    return _coconut_tail_call_of(Just)(nothing if type_parts(tp)[0] in (Maybe, Just) else None)  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omittedField)  #741 (line in Coconut source)


@_coconut_tco  #749 (line in Coconut source)
def _parse_variant(  #749 (line in Coconut source)
    opts: Options, base: T.Any, args: T.Tuple[T.Any, ...], classes: T.Tuple[T.Any, ...], v: Value  #750 (line in Coconut source)
    ) -> Either:  #751 (line in Coconut source)
    """A union, by the name of its variant, however opts say that's written."""  #752 (line in Coconut source)
    variants = {opts.constructorTagModifier(cls.__name__): cls for cls in classes}  #753 (line in Coconut source)
    if opts.allNullaryToStringTag and _all_nullary(base) and (isinstance)(v, String) and v.text in variants:  #754 (line in Coconut source)
        return _coconut_tail_call_of(Right)(variants[v.text]())  #755 (line in Coconut source)
    if (isinstance)(opts.sumEncoding, UntaggedValue):  #756 (line in Coconut source)
        return _coconut_tail_call_of(_parse_untagged)(opts, base, args, variants, v)  #757 (line in Coconut source)
    _coconut_case_match_to_4 = _untag(opts.sumEncoding, v)  #758 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #759 (line in Coconut source)
    if TYPE_CHECKING:  #759 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #759 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #759 (line in Coconut source)
        name = _coconut_sentinel  #759 (line in Coconut source)
        contents = _coconut_sentinel  #759 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #759 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_4[0]  #759 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_case_match_to_4[1]  #759 (line in Coconut source)
        _coconut_case_match_check_4 = True  #759 (line in Coconut source)
    if _coconut_case_match_check_4:  #759 (line in Coconut source)
        name = _coconut_match_set_name_name  #759 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #759 (line in Coconut source)
    if _coconut_case_match_check_4 and not (name in variants):  #759 (line in Coconut source)
        _coconut_case_match_check_4 = False  #759 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #759 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (name, contents) if name in variants:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #759 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #759 (line in Coconut source)
        if TYPE_CHECKING:  #759 (line in Coconut source)
            assert name in variants  #759 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(  #760 (line in Coconut source)
            opts, variants[name], args, base, contents if variants[name]._fields else emptyObject)  #761 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #763 (line in Coconut source)
        return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, expected one of the tags {_coconut_format_1!r}".format(_coconut_format_0=(base.__name__), _coconut_format_1=(sorted(variants))))  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #749 (line in Coconut source)


if TYPE_CHECKING:  #767 (line in Coconut source)
    def _untag(encoding: SumEncoding, v: Value) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]:  #767 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #767 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #767 (line in Coconut source)
else:  #767 (line in Coconut source)
    @_coconut_match_params('2 encoding, v', {"encoding": 'SumEncoding', "v": 'Value', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]'})  #767 (line in Coconut source)
    def _untag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #767 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #767 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #767 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #767 (line in Coconut source)

        if TYPE_CHECKING:  #767 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #767 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #767 (line in Coconut source)
        if not _coconut_match_check_9:  #770 (line in Coconut source)
            if TYPE_CHECKING:  #770 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_sentinel  #770 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #770 (line in Coconut source)
                tag = _coconut_sentinel  #770 (line in Coconut source)
                items = _coconut_sentinel  #770 (line in Coconut source)
            if _coconut_match_args_len == 2:  #770 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0]  #770 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[1]  #770 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_122, TaggedObject)) and (_coconut.isinstance(_coconut_match_temp_123, Object)):  #770 (line in Coconut source)
                    _coconut_match_temp_124 = _coconut_match_temp_122 if _coconut_type(_coconut_match_temp_122) is TaggedObject and _coconut.len(_coconut_match_temp_122) == 2 else _coconut_match_data_fields(_coconut_match_temp_122, TaggedObject, 'TaggedObject', 2)  #770 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_temp_123 if _coconut_type(_coconut_match_temp_123) is Object and _coconut.len(_coconut_match_temp_123) == 1 else _coconut_match_data_fields(_coconut_match_temp_123, Object, 'Object', 1)  #770 (line in Coconut source)
                    if (_coconut_match_temp_124 is not None) and (_coconut_match_temp_125 is not None):  #770 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_124[0]  #770 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_125[0]  #770 (line in Coconut source)
                        if not _coconut_match_kwargs:  #770 (line in Coconut source)
                            _coconut_match_check_9 = True  #770 (line in Coconut source)
            if _coconut_match_check_9:  #770 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #770 (line in Coconut source)
                items = _coconut_match_set_name_items  #770 (line in Coconut source)
                if tag in items and (isinstance)(items[tag], String):  #770 (line in Coconut source)

                    return (items[tag].text, Object(items))  #771 (line in Coconut source)
                else:  #770 (line in Coconut source)
                    _coconut_match_check_9 = False  #770 (line in Coconut source)

        if not _coconut_match_check_9:  #772 (line in Coconut source)
            if TYPE_CHECKING:  #772 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #772 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_sentinel  #772 (line in Coconut source)
                items = _coconut_sentinel  #772 (line in Coconut source)
            if _coconut_match_args_len == 2:  #772 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0]  #772 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1]  #772 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_126, ObjectWithSingleField)) and (_coconut.isinstance(_coconut_match_temp_127, Object)):  #772 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_temp_126 if _coconut_type(_coconut_match_temp_126) is ObjectWithSingleField and _coconut.len(_coconut_match_temp_126) == 0 else _coconut_match_data_fields(_coconut_match_temp_126, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #772 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_temp_127 if _coconut_type(_coconut_match_temp_127) is Object and _coconut.len(_coconut_match_temp_127) == 1 else _coconut_match_data_fields(_coconut_match_temp_127, Object, 'Object', 1)  #772 (line in Coconut source)
                    if (_coconut_match_temp_128 is not None) and (_coconut_match_temp_129 is not None):  #772 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_129[0]  #772 (line in Coconut source)
                        if not _coconut_match_kwargs:  #772 (line in Coconut source)
                            _coconut_match_check_9 = True  #772 (line in Coconut source)
            if _coconut_match_check_9:  #772 (line in Coconut source)
                items = _coconut_match_set_name_items  #772 (line in Coconut source)
                if len(items) == 1:  #772 (line in Coconut source)

                    return tuple(items.items())[0]  #772 (line in Coconut source)
                else:  #772 (line in Coconut source)
                    _coconut_match_check_9 = False  #772 (line in Coconut source)

        if not _coconut_match_check_9:  #773 (line in Coconut source)
            if TYPE_CHECKING:  #773 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #773 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #773 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_sentinel  #773 (line in Coconut source)
                name = _coconut_sentinel  #773 (line in Coconut source)
                contents = _coconut_sentinel  #773 (line in Coconut source)
            if _coconut_match_args_len == 2:  #773 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[0]  #773 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[1]  #773 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_130, TwoElemArray)) and (_coconut.isinstance(_coconut_match_temp_131, Array)):  #773 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_temp_130 if _coconut_type(_coconut_match_temp_130) is TwoElemArray and _coconut.len(_coconut_match_temp_130) == 0 else _coconut_match_data_fields(_coconut_match_temp_130, TwoElemArray, 'TwoElemArray', 0)  #773 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_temp_131 if _coconut_type(_coconut_match_temp_131) is Array and _coconut.len(_coconut_match_temp_131) == 1 else _coconut_match_data_fields(_coconut_match_temp_131, Array, 'Array', 1)  #773 (line in Coconut source)
                    if (_coconut_match_temp_132 is not None) and (_coconut_match_temp_133 is not None):  #773 (line in Coconut source)
                        _coconut_match_temp_134 = _coconut_match_temp_133[0]  #773 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_134, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_134, _coconut.list) or _coconut.isinstance(_coconut_match_temp_134, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_134) == 2):  #773 (line in Coconut source)
                            _coconut_match_temp_135 = _coconut_match_temp_134[0]  #773 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_134[1]  #773 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_135, String):  #773 (line in Coconut source)
                                _coconut_match_temp_136 = _coconut_match_temp_135 if _coconut_type(_coconut_match_temp_135) is String and _coconut.len(_coconut_match_temp_135) == 1 else _coconut_match_data_fields(_coconut_match_temp_135, String, 'String', 1)  #773 (line in Coconut source)
                                if _coconut_match_temp_136 is not None:  #773 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_136[0]  #773 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #773 (line in Coconut source)
                                        _coconut_match_check_9 = True  #773 (line in Coconut source)
            if _coconut_match_check_9:  #773 (line in Coconut source)
                name = _coconut_match_set_name_name  #773 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #773 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_134, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_134, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_134, _coconut.str_like_types)):  #773 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _untag:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #773 (line in Coconut source)

                return (name, contents)  #773 (line in Coconut source)

        if not _coconut_match_check_9:  #774 (line in Coconut source)
            if TYPE_CHECKING:  #774 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #774 (line in Coconut source)
            if _coconut_match_args_len == 2:  #774 (line in Coconut source)
                if not _coconut_match_kwargs:  #774 (line in Coconut source)
                    _coconut_match_check_9 = True  #774 (line in Coconut source)
            if _coconut_match_check_9:  #774 (line in Coconut source)

                return None  #774 (line in Coconut source)



        if _coconut_match_check_9 is False:  #767 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _untag:', _coconut_match_args)  #767 (line in Coconut source)




@_coconut_tco  #777 (line in Coconut source)
def _parse_untagged(  #777 (line in Coconut source)
    opts: Options, base: T.Any, args: T.Tuple[T.Any, ...], variants: T.Mapping[str, T.Any], v: Value  #778 (line in Coconut source)
    ) -> Either:  #779 (line in Coconut source)
    """The first variant that v can be."""  #780 (line in Coconut source)
    _coconut_where_results_0 = (  #782 (line in Coconut source)
        _parse_data(opts, cls, args, base, v) if cls._fields  #783 (line in Coconut source)
        else Right(cls()) if v == String(name) else Left(name)  #784 (line in Coconut source)
        for name, cls in variants.items())  #785 (line in Coconut source)
    _coconut_where_successes_0 = (result for result in _coconut_where_results_0 if (isinstance)(result, Right))  #787 (line in Coconut source)


    if (__coconut_none_coalesce_3__ := next(_coconut_where_successes_0, None)) is None:  #781 (line in Coconut source)
        return _coconut_tail_call_of(Left)("parsing {_coconut_format_0} failed, no variant matched {_coconut_format_1}".format(_coconut_format_0=(base.__name__), _coconut_format_1=(_value_type_name(v))))  #781 (line in Coconut source)
    return __coconut_none_coalesce_3__  #781 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_untagged)  #777 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #793 (line in Coconut source)
class _Deriver(T.Protocol):  #790 (line in Coconut source)
    """A decorator that returns the type it's given."""  #791 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_0, /) -> _coconut_typevar_A_0:  #793 (line in Coconut source)
        ...  #793 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #793 (line in Coconut source)

def deriveJSON(opts: Options) -> _Deriver:  #796 (line in Coconut source)
    """
    deriveJSON :: Options -> Name -> Q [Dec]
    -- (from Data.Aeson.TH) a decorator for a data type, or a function to
    --  call on a union, that makes it convert to and from JSON as opts say:
    --      instance ToJSON a where toJSON = genericToJSON opts
    --      instance FromJSON a where parseJSON = genericParseJSON opts
    """  #803 (line in Coconut source)
    return _coconut_partial(_derive_json, opts)  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveJSON)  #796 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #807 (line in Coconut source)

def _derive_json(opts: Options, tp: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #807 (line in Coconut source)
    @instance(tp)  #808 (line in Coconut source)
    class _Derived():  #809 (line in Coconut source)
        @_coconut_tco  #810 (line in Coconut source)
        def __toJSON__(self) -> Value:  #810 (line in Coconut source)
            return _coconut_tail_call_of(genericToJSON)(opts, self)  #810 (line in Coconut source)


        @classmethod  #812 (line in Coconut source)
        @_coconut_tco  #813 (line in Coconut source)
        def __parseJSON__(cls, v: Value, *args: T.Any) -> Either:  #813 (line in Coconut source)
            return _coconut_tail_call_of(genericParseJSON)(opts, T.cast(T.Any, cls)[args] if args else cls, v)  #814 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Value": lambda: Value, "T": lambda: T, "Either": lambda: Either})  #814 (line in Coconut source)

    return tp  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_json)  #807 (line in Coconut source)


@_coconut_tco  #819 (line in Coconut source)
def fromJSON(tp: T.Any, v: Value) -> Result:  #819 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #822 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #819 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def parseJSON(tp: T.Any, v: Value) -> Either:  #826 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #830 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #826 (line in Coconut source)


@_coconut_tco  #834 (line in Coconut source)
def _float_or_exact(s: str) -> _coconut.typing.Union[float, Scientific]:  #834 (line in Coconut source)
    """The number that s is, as a float if that has the same digits."""  #835 (line in Coconut source)
    near = float(s)  #836 (line in Coconut source)
# (every number of up to 15 digits does)
    if len(s) <= 16 and 1e-300 < abs(near) < 1e300:  #838 (line in Coconut source)
        return near  #839 (line in Coconut source)
    exact = T.cast(Just[Scientific], _from_text(s)).x  #840 (line in Coconut source)
    if near == 0 and not exact:  #841 (line in Coconut source)
        return near  #841 (line in Coconut source)
    return _coconut_tail_call_of(_simplest)(exact)  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_or_exact)  #834 (line in Coconut source)


@_coconut_tco  #844 (line in Coconut source)
def _loads(s: _coconut.typing.Union[bytes, str]) -> Either[str, Value]:  #844 (line in Coconut source)
    """The Value for some JSON, or what's wrong with it."""  #845 (line in Coconut source)
    try:  #846 (line in Coconut source)
        plain = _json.loads(s, parse_constant=_no_constant, parse_float=_float_or_exact)  #847 (line in Coconut source)
    except ValueError as err:  #848 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #849 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_from_plain(plain))  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loads)  #844 (line in Coconut source)


def _no_constant(name: str) -> T.NoReturn:  #853 (line in Coconut source)
    raise ValueError("{_coconut_format_0} isn't JSON".format(_coconut_format_0=(name)))  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_constant)  #853 (line in Coconut source)


@_coconut_tco  #857 (line in Coconut source)
def eitherDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Either:  #857 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #860 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_loads(s).__bind__(_coconut_partial(_parse, tp)))  #861 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #857 (line in Coconut source)


@_coconut_tco  #864 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #864 (line in Coconut source)
# aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #866 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #866 (line in Coconut source)
    return result  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #864 (line in Coconut source)


@_coconut_tco  #869 (line in Coconut source)
def decode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> Maybe:  #869 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #872 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #873 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #869 (line in Coconut source)


decodeStrict = decode  #876 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #877 (line in Coconut source)
decodeStrictText = decode  #878 (line in Coconut source)
eitherDecodeStrictText = eitherDecode  #879 (line in Coconut source)
# (the versions with a prime parse eagerly, as these always do)
decode_ = decode  #881 (line in Coconut source)
eitherDecode_ = eitherDecode  #882 (line in Coconut source)
decodeStrict_ = decode  #883 (line in Coconut source)
eitherDecodeStrict_ = eitherDecode  #884 (line in Coconut source)


class AesonException(Exception):  #887 (line in Coconut source)
    """
    newtype AesonException = AesonException String
    -- what throwDecode throws
    """  #891 (line in Coconut source)


@_coconut_tco  #894 (line in Coconut source)
def throwDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> T.Any:  #894 (line in Coconut source)
    """
    throwDecode :: (FromJSON a, MonadThrow m) => ByteString -> m a
    """  #897 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: pure(r.x) if (isinstance)(r, Right) else throwM(AesonException(r.x)))))(eitherDecode(tp, s))  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwDecode)  #894 (line in Coconut source)


throwDecodeStrict = throwDecode  #901 (line in Coconut source)
throwDecodeStrictText = throwDecode  #902 (line in Coconut source)


@_coconut_tco  #905 (line in Coconut source)
def encodeFile(path: str, x: T.Any) -> IO[Unit]:  #905 (line in Coconut source)
    """
    encodeFile :: ToJSON a => FilePath -> a -> IO ()
    """  #908 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, encode(x)))  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #905 (line in Coconut source)


def _write_file(path: str, contents: bytes) -> Unit:  #912 (line in Coconut source)
    with open(path, "wb") as handle:  #913 (line in Coconut source)
        handle.write(contents)  #914 (line in Coconut source)
    return ()  #915 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #912 (line in Coconut source)


def _read_file(path: str) -> bytes:  #918 (line in Coconut source)
    with open(path, "rb") as handle:  #919 (line in Coconut source)
        return handle.read()  #920 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #918 (line in Coconut source)


@_coconut_tco  #923 (line in Coconut source)
def decodeFileStrict(tp: T.Any, path: str) -> IO[Maybe]:  #923 (line in Coconut source)
    """
    decodeFileStrict :: FromJSON a => FilePath -> IO (Maybe a)
    """  #926 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: decode(tp, _read_file(path)))  #927 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileStrict)  #923 (line in Coconut source)


@_coconut_tco  #930 (line in Coconut source)
def eitherDecodeFileStrict(tp: T.Any, path: str) -> IO[Either]:  #930 (line in Coconut source)
    """
    eitherDecodeFileStrict :: FromJSON a => FilePath -> IO (Either String a)
    """  #933 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: eitherDecode(tp, _read_file(path)))  #934 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecodeFileStrict)  #930 (line in Coconut source)


decodeFileStrict_ = decodeFileStrict  #937 (line in Coconut source)
eitherDecodeFileStrict_ = eitherDecodeFileStrict  #938 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #944 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #944 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #947 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #948 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #944 (line in Coconut source)


@_coconut_tco  #951 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #951 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #954 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #955 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #951 (line in Coconut source)


@_coconut_tco  #958 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #958 (line in Coconut source)
    if (isinstance)(v, kind):  #959 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #959 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #959 (line in Coconut source)
        "parsing {_coconut_format_0} failed, expected {_coconut_format_1}, but encountered {_coconut_format_2}".format(_coconut_format_0=(name), _coconut_format_1=(kind.__name__), _coconut_format_2=(_value_type_name(v))))  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #958 (line in Coconut source)


@_coconut_tco  #964 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #964 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #967 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #964 (line in Coconut source)


@_coconut_tco  #971 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #971 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #974 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #975 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #971 (line in Coconut source)


@_coconut_tco  #978 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #978 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #981 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #982 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #978 (line in Coconut source)


@_coconut_tco  #985 (line in Coconut source)
def withScientific(name: str, func: _coconut.typing.Callable[[_coconut.typing.Union[int, float, Scientific]], Either], v: Value) -> Either:  #985 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #988 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #989 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #985 (line in Coconut source)


@_coconut_tco  #992 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #992 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #995 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #996 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #992 (line in Coconut source)


@_coconut_tco  #999 (line in Coconut source)
def withEmbeddedJSON(name: str, func: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #999 (line in Coconut source)
    """
    withEmbeddedJSON :: String -> (Value -> Parser a) -> Value -> Parser a
    -- for a String that itself holds JSON
    """  #1003 (line in Coconut source)
    return _coconut_tail_call_of(withText)(name, lambda s: _loads(s).__bind__(func), v)  #1004 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEmbeddedJSON)  #999 (line in Coconut source)


@_coconut_tco  #1007 (line in Coconut source)
def typeMismatch(expected: str, v: Value) -> Either:  #1007 (line in Coconut source)
    """
    typeMismatch :: String -> Value -> Parser a
    -- fails, saying what kind of JSON value was expected instead of v
    """  #1011 (line in Coconut source)
    return _coconut_tail_call_of(Left)("expected {_coconut_format_0}, but encountered {_coconut_format_1}".format(_coconut_format_0=(expected), _coconut_format_1=(_value_type_name(v))))  #1012 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeMismatch)  #1007 (line in Coconut source)


@_coconut_tco  #1015 (line in Coconut source)
def unexpected(v: Value) -> Either:  #1015 (line in Coconut source)
    """
    unexpected :: Value -> Parser a
    """  #1018 (line in Coconut source)
    return _coconut_tail_call_of(Left)("unexpected {_coconut_format_0}".format(_coconut_format_0=(_value_type_name(v))))  #1019 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #1015 (line in Coconut source)


@_coconut_tco  #1022 (line in Coconut source)
def parseFail(msg: str) -> Either:  #1022 (line in Coconut source)
    """
    parseFail :: String -> Parser a
    """  #1025 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #1026 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFail)  #1022 (line in Coconut source)


@_coconut_tco  #1029 (line in Coconut source)
def modifyFailure(func: _coconut.typing.Callable[[str], str], parser: Either) -> Either:  #1029 (line in Coconut source)
    """
    modifyFailure :: (String -> String) -> Parser a -> Parser a
    -- changes the message of a failure (but not where it happened)
    """  #1033 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_msg_0 = _split_path(parser.x) if (isinstance)(parser, Left) else ("", "")  #1035 (line in Coconut source)


    if (isinstance)(parser, Left):  #1034 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_path_0 + (": " if _coconut_where_path_0 else "") + func(_coconut_where_msg_0))  #1034 (line in Coconut source)
    return parser  #1034 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyFailure)  #1029 (line in Coconut source)


def _split_path(msg: str) -> (_coconut.typing.Tuple[str, str]):  #1038 (line in Coconut source)
    """Where a failure happened, and its message."""  #1039 (line in Coconut source)
    _coconut_where_found_0 = _re.match(r"((?:\.\w+|\[\d+\]|\['.*?'\])+): (.*)", msg, _re.DOTALL)  #1041 (line in Coconut source)


    return (_coconut_where_found_0.group(1), _coconut_where_found_0.group(2)) if _coconut_where_found_0 else ("", msg)  #1040 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path)  #1038 (line in Coconut source)


@_coconut_tco  #1044 (line in Coconut source)
def prependFailure(prefix: str, parser: Either) -> Either:  #1044 (line in Coconut source)
    """
    prependFailure :: String -> Parser a -> Parser a
    """  #1047 (line in Coconut source)
    return _coconut_tail_call_of(modifyFailure)((_coconut_left_section(_coconut.operator.add, prefix)), parser)  #1048 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependFailure)  #1044 (line in Coconut source)


class _coconut_union_JSONPathElement(_coconut.union_base):  #1051 (line in Coconut source)
    """
    data JSONPathElement = Key Key | Index Int
    """  #1054 (line in Coconut source)
    __slots__ = ()  #1051 (line in Coconut source)
    if TYPE_CHECKING:  #1051 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Key], _coconut.typing.Type[Index]], ...]]'  #1051 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_JSONPathElement]]'  #1051 (line in Coconut source)
    else:  #1051 (line in Coconut source)
        _coconut_union_variants = ('Key', 'Index')  #1051 (line in Coconut source)
_coconut.class_named(_coconut_py_str('JSONPathElement'))(_coconut_union_JSONPathElement)  #1051 (line in Coconut source)
class Key(_coconut_union_JSONPathElement, _coconut.typing.NamedTuple("Key", [("key", 'str')]), _coconut.union_variant):  #1055 (line in Coconut source)
    __slots__ = ()  #1055 (line in Coconut source)
    _coconut_is_data = True  #1055 (line in Coconut source)
    __match_args__ = ('key',)  #1055 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1055 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1055 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1055 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1055 (line in Coconut source)
    def __eq__(self, other):  #1055 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1055 (line in Coconut source)
    def __hash__(self):  #1055 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1055 (line in Coconut source)
    if not TYPE_CHECKING:  #1055 (line in Coconut source)
        key: str  #1055 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1055 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1055 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1055 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1055 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1055 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #1055 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1055 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #1055 (line in Coconut source)
class Index(_coconut_union_JSONPathElement, _coconut.typing.NamedTuple("Index", [("index", 'int')]), _coconut.union_variant):  #1056 (line in Coconut source)
    __slots__ = ()  #1056 (line in Coconut source)
    _coconut_is_data = True  #1056 (line in Coconut source)
    __match_args__ = ('index',)  #1056 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1056 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1056 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1056 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1056 (line in Coconut source)
    def __eq__(self, other):  #1056 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #1056 (line in Coconut source)
    def __hash__(self):  #1056 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #1056 (line in Coconut source)
    if not TYPE_CHECKING:  #1056 (line in Coconut source)
        index: int  #1056 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1056 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1056 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1056 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1056 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1056 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #1056 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1056 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #1056 (line in Coconut source)


if TYPE_CHECKING:  #1051 (line in Coconut source)
    JSONPathElement = Key | Index  #1051 (line in Coconut source)
else:  #1051 (line in Coconut source)
    _coconut_union_JSONPathElement.__union_variants__ = (Key, Index)  #1051 (line in Coconut source)
    _coconut_union_JSONPathElement.__union__ = _coconut_union_JSONPathElement  #1051 (line in Coconut source)
    JSONPathElement = _coconut_union_JSONPathElement  #1051 (line in Coconut source)

if TYPE_CHECKING:  #1059 (line in Coconut source)
    @_coconut_tco  #1059 (line in Coconut source)
    def _element_path(elem: JSONPathElement) -> str:  #1059 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1059 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(elem: JSONPathElement) -> None:  #1059 (line in Coconut source)
        if _coconut.isinstance(elem, Key) or _coconut.isinstance(elem, Index):  #1059 (line in Coconut source)
            pass  #1059 (line in Coconut source)
        else:  #1059 (line in Coconut source)
            _coconut.match_must_be_total(elem)  #1059 (line in Coconut source)

else:  #1059 (line in Coconut source)
    @_coconut_tco  #1059 (line in Coconut source)
    @_coconut_match_params('1 elem', {"elem": 'JSONPathElement', "return": 'str'})  #1060 (line in Coconut source)
    def _element_path(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1059 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #1059 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1059 (line in Coconut source)

        if TYPE_CHECKING:  #1059 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1059 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1059 (line in Coconut source)
        if not _coconut_match_check_10:  #1061 (line in Coconut source)
            if TYPE_CHECKING:  #1061 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #1061 (line in Coconut source)
                key = _coconut_sentinel  #1061 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1061 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[0]  #1061 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_137, Key):  #1061 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_temp_137 if _coconut_type(_coconut_match_temp_137) is Key and _coconut.len(_coconut_match_temp_137) == 1 else _coconut_match_data_fields(_coconut_match_temp_137, Key, 'Key', 1)  #1061 (line in Coconut source)
                    if _coconut_match_temp_138 is not None:  #1061 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_138[0]  #1061 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1061 (line in Coconut source)
                            _coconut_match_check_10 = True  #1061 (line in Coconut source)
            if _coconut_match_check_10:  #1061 (line in Coconut source)
                key = _coconut_match_set_name_key  #1061 (line in Coconut source)

                return _coconut_tail_call_of(_key_path)(key)  #1061 (line in Coconut source)

        if not _coconut_match_check_10:  #1062 (line in Coconut source)
            if TYPE_CHECKING:  #1062 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1062 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #1062 (line in Coconut source)
                i = _coconut_sentinel  #1062 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1062 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[0]  #1062 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_139, Index):  #1062 (line in Coconut source)
                    _coconut_match_temp_140 = _coconut_match_temp_139 if _coconut_type(_coconut_match_temp_139) is Index and _coconut.len(_coconut_match_temp_139) == 1 else _coconut_match_data_fields(_coconut_match_temp_139, Index, 'Index', 1)  #1062 (line in Coconut source)
                    if _coconut_match_temp_140 is not None:  #1062 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_140[0]  #1062 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1062 (line in Coconut source)
                            _coconut_match_check_10 = True  #1062 (line in Coconut source)
            if _coconut_match_check_10:  #1062 (line in Coconut source)
                i = _coconut_match_set_name_i  #1062 (line in Coconut source)

                return "[{_coconut_format_0}]".format(_coconut_format_0=(i))  #1062 (line in Coconut source)



        if _coconut_match_check_10 is False:  #1059 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _element_path:', _coconut_match_args)  #1059 (line in Coconut source)




@_coconut_tco  #1065 (line in Coconut source)
def withPath(parser: Either, elem: JSONPathElement) -> Either:  #1065 (line in Coconut source)
    """
    (<?>) :: Parser a -> JSONPathElement -> Parser a
    -- adds where in a value parser was parsing to its error message
    """  #1069 (line in Coconut source)
    return _coconut_tail_call_of(_at)(_element_path(elem), parser)  #1070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPath)  #1065 (line in Coconut source)


_coconut_op_U3c_U3f_U3e = withPath  #1074 (line in Coconut source)


@_coconut_tco  #1077 (line in Coconut source)
def formatRelativePath(path: _coconut.typing.Iterable[JSONPathElement]) -> str:  #1077 (line in Coconut source)
    """
    formatRelativePath :: JSONPath -> String
    """  #1080 (line in Coconut source)
    return _coconut_tail_call_of(("".join))(  #1081 (line in Coconut source)
        (map)(_element_path, path))  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatRelativePath)  #1077 (line in Coconut source)


def formatPath(path: _coconut.typing.Iterable[JSONPathElement]) -> str:  #1088 (line in Coconut source)
    """
    formatPath :: JSONPath -> String
    -- formatPath([Key("a"), Index(0)]) == "$.a[0]"
    """  #1092 (line in Coconut source)
    return "$" + formatRelativePath(path)  #1093 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatPath)  #1088 (line in Coconut source)


def formatError(path: _coconut.typing.Iterable[JSONPathElement], msg: str) -> str:  #1096 (line in Coconut source)
    """
    formatError :: JSONPath -> String -> String
    """  #1099 (line in Coconut source)
    return "Error in {_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(formatPath(path)), _coconut_format_1=(msg))  #1100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatError)  #1096 (line in Coconut source)


@_coconut_tco  #1103 (line in Coconut source)
def explicitParseField(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1103 (line in Coconut source)
    """
    explicitParseField :: (Value -> Parser a) -> Object -> Key -> Parser a
    -- the key's value, parsed with parser
    """  #1107 (line in Coconut source)
    if key in obj:  #1108 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(key), parser(obj[key]))  #1108 (line in Coconut source)
    return _coconut_tail_call_of(Left)('key "{_coconut_format_0}" not found'.format(_coconut_format_0=(key)))  #1108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseField)  #1103 (line in Coconut source)


@_coconut_tco  #1111 (line in Coconut source)
def explicitParseFieldMaybe(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1111 (line in Coconut source)
    """
    explicitParseFieldMaybe :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1115 (line in Coconut source)
    if (isinstance)(obj.get(key), Null):  #1116 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #1116 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(parser, obj, key)  #1116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe)  #1111 (line in Coconut source)


@_coconut_tco  #1119 (line in Coconut source)
def explicitParseFieldMaybe_(parser: _coconut.typing.Callable[[Value], Either], obj: T.Mapping[str, Value], key: str) -> Either:  #1119 (line in Coconut source)
    """
    explicitParseFieldMaybe' :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing
    """  #1123 (line in Coconut source)
    if key in obj:  #1124 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Just, explicitParseField(parser, obj, key))  #1124 (line in Coconut source)
    return _coconut_tail_call_of(Right)(nothing)  #1124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe_)  #1119 (line in Coconut source)


@_coconut_tco  #1127 (line in Coconut source)
def field(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #1127 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #1131 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseField)(_coconut_partial(_parse, tp), obj, key)  #1132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #1127 (line in Coconut source)


@_coconut_tco  #1135 (line in Coconut source)
def fieldMaybe(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #1135 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1139 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe)(_coconut_partial(_parse, tp), obj, key)  #1140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #1135 (line in Coconut source)


@_coconut_tco  #1143 (line in Coconut source)
def fieldMaybe_(obj: T.Mapping[str, Value], key: str, tp: T.Any=T.Any) -> Either:  #1143 (line in Coconut source)
    """
    (.:!) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing (a null has to parse as a tp)
    """  #1147 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(_coconut_partial(_parse, tp), obj, key)  #1148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe_)  #1143 (line in Coconut source)


@_coconut_tco  #1151 (line in Coconut source)
def fieldOmit(obj: T.Mapping[str, Value], key: str, tp: T.Any) -> Either:  #1151 (line in Coconut source)
    """
    (.:?=) :: FromJSON a => Object -> Key -> Parser a
    -- the omittedField of tp if the key is missing or null
    """  #1155 (line in Coconut source)
    _coconut_case_match_to_5 = omittedField(tp)  #1156 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1157 (line in Coconut source)
    if TYPE_CHECKING:  #1157 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1157 (line in Coconut source)
        _coconut_match_set_name_default = _coconut_sentinel  #1157 (line in Coconut source)
        default = _coconut_sentinel  #1157 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #1157 (line in Coconut source)
        _coconut_match_temp_141 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  #1157 (line in Coconut source)
        if _coconut_match_temp_141 is not None:  #1157 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_141[0]  #1157 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1157 (line in Coconut source)
    if _coconut_case_match_check_5:  #1157 (line in Coconut source)
        default = _coconut_match_set_name_default  #1157 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1157 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, fieldMaybe(obj, key, tp))  #1157 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1158 (line in Coconut source)
        if TYPE_CHECKING:  #1158 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1158 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1158 (line in Coconut source)
            _coconut_match_temp_142 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  #1158 (line in Coconut source)
            if _coconut_match_temp_142 is not None:  #1158 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1158 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1158 (line in Coconut source)
            return _coconut_tail_call_of(field)(obj, key, tp)  #1158 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1156 (line in Coconut source)
        if TYPE_CHECKING:  #1156 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1156 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Just) or _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1156 (line in Coconut source)
                _coconut.match_already_handled()  #1156 (line in Coconut source)
            else:  #1156 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1156 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1156 (line in Coconut source)

    raise _coconut_MatchError('match omittedField(tp):', _coconut_case_match_to_5)  #1156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldOmit)  #1151 (line in Coconut source)


parseField = field  #1161 (line in Coconut source)
parseFieldMaybe = fieldMaybe  #1162 (line in Coconut source)
parseFieldMaybe_ = fieldMaybe_  #1163 (line in Coconut source)
parseFieldOmit = fieldOmit  #1164 (line in Coconut source)


@_coconut_tco  #1167 (line in Coconut source)
def parseIndexedJSON(parser: _coconut.typing.Callable[[Value], Either], i: int, v: Value) -> Either:  #1167 (line in Coconut source)
    """
    parseIndexedJSON :: (Value -> Parser a) -> Int -> Value -> Parser a
    -- parses an element of an Array, adding its index to an error
    """  #1171 (line in Coconut source)
    return _coconut_tail_call_of(_at)("[{_coconut_format_0}]".format(_coconut_format_0=(i)), parser(v))  #1172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIndexedJSON)  #1167 (line in Coconut source)


@_coconut_tco  #1175 (line in Coconut source)
def listParser(parser: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1175 (line in Coconut source)
    """
    listParser :: (Value -> Parser a) -> Value -> Parser [a]
    """  #1178 (line in Coconut source)
    return _coconut_tail_call_of(withArray)("[]", lambda xs: _sequence((parseIndexedJSON(parser, i, x) for i, x in enumerate(xs))), v)  #1179 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(listParser)  #1175 (line in Coconut source)


@_coconut_tco  #1185 (line in Coconut source)
def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #1185 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #1189 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #1190 (line in Coconut source)


# Instances for the prelude's own types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #1185 (line in Coconut source)


@_coconut_tco  #1196 (line in Coconut source)
def _parse_text(name: str, parser: _coconut.typing.Callable[[str], Maybe[T.Any]], text: str) -> Either:  #1196 (line in Coconut source)
    _coconut_case_match_to_6 = parser(text)  #1197 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1198 (line in Coconut source)
    if TYPE_CHECKING:  #1198 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1198 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1198 (line in Coconut source)
        x = _coconut_sentinel  #1198 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Just):  #1198 (line in Coconut source)
        _coconut_match_temp_143 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  #1198 (line in Coconut source)
        if _coconut_match_temp_143 is not None:  #1198 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_143[0]  #1198 (line in Coconut source)
            _coconut_case_match_check_6 = True  #1198 (line in Coconut source)
    if _coconut_case_match_check_6:  #1198 (line in Coconut source)
        x = _coconut_match_set_name_x  #1198 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1198 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #1198 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1199 (line in Coconut source)
        if TYPE_CHECKING:  #1199 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1199 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Nothing):  #1199 (line in Coconut source)
            _coconut_match_temp_144 = _coconut_match_fields(_coconut_case_match_to_6, Nothing, 'Nothing', 0)  #1199 (line in Coconut source)
            if _coconut_match_temp_144 is not None:  #1199 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1199 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1199 (line in Coconut source)
            return _coconut_tail_call_of(Left)("could not parse {_coconut_format_0}: {_coconut_format_1!r}".format(_coconut_format_0=(name), _coconut_format_1=(text)))  #1199 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #1197 (line in Coconut source)
        if TYPE_CHECKING:  #1197 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1197 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Just) or _coconut.isinstance(_coconut_case_match_to_6, Nothing):  #1197 (line in Coconut source)
                _coconut.match_already_handled()  #1197 (line in Coconut source)
            else:  #1197 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #1197 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1197 (line in Coconut source)

    raise _coconut_MatchError('match parser(text):', _coconut_case_match_to_6)  #1197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_text)  #1196 (line in Coconut source)


@_coconut_tco  #1202 (line in Coconut source)
def _parse_iso(tp: T.Any, text: str) -> Maybe[T.Any]:  #1202 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(iso8601ParseM(tp, text), nothing)  #1202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_iso)  #1202 (line in Coconut source)


@instance(Day, TimeOfDay, LocalTime, Month, CalendarDiffDays, CalendarDiffTime)  #1205 (line in Coconut source)
class _ISO8601JSON():  #1206 (line in Coconut source)
    """The types that are written in their ISO 8601 formats."""  #1207 (line in Coconut source)

    @_coconut_tco  #1209 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1209 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1209 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1211 (line in Coconut source)
        return String(iso8601Show(self))  #1211 (line in Coconut source)


    @classmethod  #1213 (line in Coconut source)
    @_coconut_tco  #1214 (line in Coconut source)
    def __parseJSONKey__(cls, text: str) -> Either:  #1214 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(cls.__name__, _coconut_partial(_parse_iso, cls), text)  #1214 (line in Coconut source)


    @classmethod  #1216 (line in Coconut source)
    @_coconut_tco  #1217 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1217 (line in Coconut source)
        return _coconut_tail_call_of(withText)(cls.__name__, _coconut_partial(fromJSONKey, cls), v)  #1217 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1217 (line in Coconut source)

@_coconut_tco  #1220 (line in Coconut source)
def _parse_zoned(text: str) -> Maybe[ZonedTime]:  #1220 (line in Coconut source)
    """A time with an offset, which can be Z, and with a space for the T."""  #1221 (line in Coconut source)
    return _coconut_tail_call_of(_parse_iso)(ZonedTime, _re.sub("Z$", "+00:00", text.replace(" ", "T", 1)))  #1222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_zoned)  #1220 (line in Coconut source)


@instance(ZonedTime)  #1225 (line in Coconut source)
class _ZonedTimeJSON():  #1226 (line in Coconut source)
    @_coconut_tco  #1227 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1227 (line in Coconut source)
        return _coconut_tail_call_of((_re.sub))(r"\+00:00$", "Z", iso8601Show(self))  #1227 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1229 (line in Coconut source)
        return String(_ZonedTimeJSON.__toJSONKey__(self))  #1229 (line in Coconut source)


    @staticmethod  #1231 (line in Coconut source)
    @_coconut_tco  #1232 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1232 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("ZonedTime", _parse_zoned, text)  #1232 (line in Coconut source)


    @staticmethod  #1234 (line in Coconut source)
    @_coconut_tco  #1235 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1235 (line in Coconut source)
        return _coconut_tail_call_of(withText)("ZonedTime", _coconut_partial(fromJSONKey, ZonedTime), v)  #1235 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1235 (line in Coconut source)

@instance(UTCTime)  #1238 (line in Coconut source)
class _UTCTimeJSON():  #1239 (line in Coconut source)
    @_coconut_tco  #1240 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1240 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1240 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1242 (line in Coconut source)
        return String(iso8601Show(self))  #1242 (line in Coconut source)


    @staticmethod  #1244 (line in Coconut source)
    @_coconut_tco  #1245 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1245 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("UTCTime", lambda s: (fmap)(zonedTimeToUTC, _parse_zoned(s)), text)  #1246 (line in Coconut source)


    @staticmethod  #1248 (line in Coconut source)
    @_coconut_tco  #1249 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1249 (line in Coconut source)
        return _coconut_tail_call_of(withText)("UTCTime", _coconut_partial(fromJSONKey, UTCTime), v)  #1249 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1249 (line in Coconut source)

def _number(x: _Fraction) -> Value:  #1252 (line in Coconut source)
    """The Number for x, or the nearest one to it if its digits never end."""  #1253 (line in Coconut source)
    return Number(x.numerator if x.denominator == 1 else maybe(float(x), _simplest, _terminating(x)))  #1254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #1252 (line in Coconut source)


@instance(Scientific)  #1257 (line in Coconut source)
class _ScientificJSON():  #1258 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1259 (line in Coconut source)
        return str(self)  #1259 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1261 (line in Coconut source)
        return Number(_plainest(T.cast(Scientific, self)))  #1261 (line in Coconut source)


    @staticmethod  #1263 (line in Coconut source)
    @_coconut_tco  #1264 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1264 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("Scientific", _from_text, text)  #1264 (line in Coconut source)


    @staticmethod  #1266 (line in Coconut source)
    @_coconut_tco  #1267 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1267 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)("Scientific", _coconut_base_compose(_as_scientific, (Right, 0, False)), v)  #1267 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1267 (line in Coconut source)

@instance(DiffTime, NominalDiffTime)  #1270 (line in Coconut source)
class _DiffTimeJSON():  #1271 (line in Coconut source)
    """Lengths of time, as numbers of seconds."""  #1272 (line in Coconut source)

    @_coconut_tco  #1274 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1274 (line in Coconut source)
        return _coconut_tail_call_of(_number)(T.cast(DiffTime, self).seconds())  #1274 (line in Coconut source)


    @classmethod  #1276 (line in Coconut source)
    @_coconut_tco  #1277 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1277 (line in Coconut source)
        _coconut_where_to_diff_time_0: T.Any = secondsToDiffTime if (issubclass)(cls, DiffTime) else secondsToNominalDiffTime  #1279 (line in Coconut source)


        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, _coconut_where_to_diff_time_0), 0, False)), v)  #1278 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1277 (line in Coconut source)

deriveJSON(defaultOptions._replace(constructorTagModifier=((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))))(DayOfWeek)  #1282 (line in Coconut source)


@instance(Fixed)  #1285 (line in Coconut source)
class _FixedJSON():  #1286 (line in Coconut source)
    @_coconut_tco  #1287 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1287 (line in Coconut source)
        return _coconut_tail_call_of(_number)(_Fraction(T.cast(Fixed, self)))  #1287 (line in Coconut source)


    @classmethod  #1289 (line in Coconut source)
    @_coconut_tco  #1290 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1290 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, cls), 0, False)), v)  #1290 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1290 (line in Coconut source)

@instance(_Fraction)  #1293 (line in Coconut source)
class _RatioJSON():  #1294 (line in Coconut source)
    @_coconut_tco  #1295 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1295 (line in Coconut source)
        return _coconut_tail_call_of(object)(numerator=T.cast(_Fraction, self).numerator, denominator=T.cast(_Fraction, self).denominator)  #1296 (line in Coconut source)


    @staticmethod  #1298 (line in Coconut source)
    @_coconut_tco  #1299 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1299 (line in Coconut source)
        return _coconut_tail_call_of(withObject("Rational", lambda o: (_both)(field(o, "numerator", int), field(o, "denominator", int)), v).__bind__)(  #1300 (line in Coconut source)
            _ratio)  #1301 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1300 (line in Coconut source)

if TYPE_CHECKING:  #1305 (line in Coconut source)
    @_coconut_tco  #1305 (line in Coconut source)
    def _ratio(parts: (_coconut.typing.Tuple[int, int])) -> Either:  #1305 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1305 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(parts: (_coconut.typing.Tuple[int, int])) -> None:  #1305 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #1305 (line in Coconut source)
            pass  #1305 (line in Coconut source)
        else:  #1305 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1305 (line in Coconut source)

else:  #1305 (line in Coconut source)
    @_coconut_tco  #1305 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[int, int])', "return": 'Either'})  #1306 (line in Coconut source)
    def _ratio(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1305 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #1305 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1305 (line in Coconut source)

        if TYPE_CHECKING:  #1305 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1305 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1305 (line in Coconut source)
        if not _coconut_match_check_11:  #1307 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1307 (line in Coconut source)
                _coconut_match_temp_145 = _coconut_match_args[0]  #1307 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_145, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_145, _coconut.list) or _coconut.isinstance(_coconut_match_temp_145, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_145) == 2) and (_coconut_match_temp_145[1] == 0):  #1307 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1307 (line in Coconut source)
                        _coconut_match_check_11 = True  #1307 (line in Coconut source)
            if _coconut_match_check_11:  #1307 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_145, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_145, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_145, _coconut.str_like_types)):  #1307 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1307 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Ratio has zero denominator")  #1307 (line in Coconut source)

        if not _coconut_match_check_11:  #1308 (line in Coconut source)
            if TYPE_CHECKING:  #1308 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1308 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #1308 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #1308 (line in Coconut source)
                n = _coconut_sentinel  #1308 (line in Coconut source)
                d = _coconut_sentinel  #1308 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1308 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[0]  #1308 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_146, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_146, _coconut.list) or _coconut.isinstance(_coconut_match_temp_146, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_146) == 2):  #1308 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_146[0]  #1308 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_146[1]  #1308 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1308 (line in Coconut source)
                        _coconut_match_check_11 = True  #1308 (line in Coconut source)
            if _coconut_match_check_11:  #1308 (line in Coconut source)
                n = _coconut_match_set_name_n  #1308 (line in Coconut source)
                d = _coconut_match_set_name_d  #1308 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_146, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_146, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_146, _coconut.str_like_types)):  #1308 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _ratio:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1308 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(n, d))  #1308 (line in Coconut source)



        if _coconut_match_check_11 is False:  #1305 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ratio:', _coconut_match_args)  #1305 (line in Coconut source)




@instance(NonEmpty)  #1311 (line in Coconut source)
class _NonEmptyJSON():  #1312 (line in Coconut source)
    @_coconut_tco  # type: ignore  #1313 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1313 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)([self.head, *self.tail])  # type: ignore  #1313 (line in Coconut source)


    @staticmethod  #1315 (line in Coconut source)
    @_coconut_tco  #1316 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1316 (line in Coconut source)
        return _coconut_tail_call_of(_parse(T.List[tp], v).__bind__)(_nonempty)  #1316 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1316 (line in Coconut source)

if TYPE_CHECKING:  #1319 (line in Coconut source)
    @_coconut_tco  #1319 (line in Coconut source)
    def _nonempty(xs: T.List[T.Any]) -> Either:  #1319 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #1319 (line in Coconut source)
else:  #1319 (line in Coconut source)
    @_coconut_tco  #1319 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Either'})  #1320 (line in Coconut source)
    def _nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1319 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #1319 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1319 (line in Coconut source)

        if TYPE_CHECKING:  #1319 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #1319 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1319 (line in Coconut source)
        if not _coconut_match_check_12:  #1321 (line in Coconut source)
            if TYPE_CHECKING:  #1321 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1321 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #1321 (line in Coconut source)
                x = _coconut_sentinel  #1321 (line in Coconut source)
                xs = _coconut_sentinel  #1321 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1321 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[0]  #1321 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list) or _coconut.isinstance(_coconut_match_temp_147, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_147) >= 1):  #1321 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_147[0]  #1321 (line in Coconut source)
                    _coconut_match_temp_148 = _coconut.list(_coconut_match_temp_147[1:])  #1321 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_148  #1321 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1321 (line in Coconut source)
                        _coconut_match_check_12 = True  #1321 (line in Coconut source)
            if _coconut_match_check_12:  #1321 (line in Coconut source)
                x = _coconut_match_set_name_x  #1321 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1321 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_147, _coconut.str_like_types)):  #1321 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _nonempty:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1321 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NonEmpty(x, xs))  #1321 (line in Coconut source)

        if not _coconut_match_check_12:  #1322 (line in Coconut source)
            if TYPE_CHECKING:  #1322 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #1322 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1322 (line in Coconut source)
                if not _coconut_match_kwargs:  #1322 (line in Coconut source)
                    _coconut_match_check_12 = True  #1322 (line in Coconut source)
            if _coconut_match_check_12:  #1322 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing NonEmpty failed, unexpected empty list")  #1322 (line in Coconut source)



        if _coconut_match_check_12 is False:  #1319 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonempty:', _coconut_match_args)  #1319 (line in Coconut source)




@instance(Seq)  #1325 (line in Coconut source)
class _SeqJSON():  #1326 (line in Coconut source)
    @_coconut_tco  #1327 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1327 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(T.cast(T.Any, self)))  #1327 (line in Coconut source)


    @staticmethod  #1329 (line in Coconut source)
    @_coconut_tco  #1330 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1330 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: Seq(*xs), _parse(T.List[tp], v))  #1330 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1330 (line in Coconut source)

@instance(Node)  #1333 (line in Coconut source)
class _TreeJSON():  #1334 (line in Coconut source)
    """A Tree, as [its label, [its subtrees]]."""  #1335 (line in Coconut source)

    @_coconut_tco  # type: ignore  #1337 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1337 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)((self.rootLabel, self.subForest))  # type: ignore  #1337 (line in Coconut source)


    @staticmethod  #1339 (line in Coconut source)
    @_coconut_tco  #1340 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1340 (line in Coconut source)
        if TYPE_CHECKING:  #1341 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1341 (line in Coconut source)
        else:  #1341 (line in Coconut source)
            @_coconut_tco  #1341 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1341 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1341 (line in Coconut source)
                _coconut_match_check_13 = False  #1341 (line in Coconut source)
                if TYPE_CHECKING:  #1341 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_sentinel  #1341 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_sentinel  #1341 (line in Coconut source)
                    label = _coconut_sentinel  #1341 (line in Coconut source)
                    forest = _coconut_sentinel  #1341 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1341 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #1341 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1341 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1341 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1341 (line in Coconut source)
                    _coconut_match_temp_149 = _coconut_match_args[0]  #1341 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list) or _coconut.isinstance(_coconut_match_temp_149, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_149) == 2):  #1341 (line in Coconut source)
                        _coconut_match_set_name_label = _coconut_match_temp_149[0]  #1341 (line in Coconut source)
                        _coconut_match_set_name_forest = _coconut_match_temp_149[1]  #1341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1341 (line in Coconut source)
                            _coconut_match_check_13 = True  #1341 (line in Coconut source)
                if _coconut_match_check_13:  #1341 (line in Coconut source)
                    label = _coconut_match_set_name_label  #1341 (line in Coconut source)
                    forest = _coconut_match_set_name_forest  #1341 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_149, _coconut.str_like_types)):  #1341 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_parse(T.Tuple[tp, T.List[Node[tp]]], v) |> fmap$(def ((label, forest)) => Node(label, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1341 (line in Coconut source)
                if _coconut_match_check_13 is False:  #1341 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_parse(T.Tuple[tp, T.List[Node[tp]]], v) |> fmap$(def ((label, forest)) => Node(label, forest))', _coconut_match_args)  #1341 (line in Coconut source)
                return _coconut_tail_call_of(Node)(label, forest)  #1341 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), _parse(T.Tuple[tp, T.List[Node[tp]]], v))  #1341 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1341 (line in Coconut source)

@instance(These_)  #1344 (line in Coconut source)
class _TheseJSON():  #1345 (line in Coconut source)
    """{"This": x}, {"That": y}, or both."""  #1346 (line in Coconut source)

    @_coconut_tco  #1348 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1348 (line in Coconut source)
        _coconut_case_match_to_7 = T.cast(These_[T.Any, T.Any], self)  #1349 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #1350 (line in Coconut source)
        if TYPE_CHECKING:  #1350 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1350 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1350 (line in Coconut source)
            x = _coconut_sentinel  #1350 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, This):  #1350 (line in Coconut source)
            _coconut_match_temp_150 = _coconut_match_fields(_coconut_case_match_to_7, This, 'This', 1)  #1350 (line in Coconut source)
            if _coconut_match_temp_150 is not None:  #1350 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_150[0]  #1350 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1350 (line in Coconut source)
        if _coconut_case_match_check_7:  #1350 (line in Coconut source)
            x = _coconut_match_set_name_x  #1350 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1350 (line in Coconut source)
            return _coconut_tail_call_of(object)(This=x)  #1350 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1351 (line in Coconut source)
            if TYPE_CHECKING:  #1351 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1351 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1351 (line in Coconut source)
                y = _coconut_sentinel  #1351 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, That):  #1351 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_fields(_coconut_case_match_to_7, That, 'That', 1)  #1351 (line in Coconut source)
                if _coconut_match_temp_151 is not None:  #1351 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_151[0]  #1351 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1351 (line in Coconut source)
            if _coconut_case_match_check_7:  #1351 (line in Coconut source)
                y = _coconut_match_set_name_y  #1351 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1351 (line in Coconut source)
                return _coconut_tail_call_of(object)(That=y)  #1351 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1352 (line in Coconut source)
            if TYPE_CHECKING:  #1352 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1352 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1352 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1352 (line in Coconut source)
                x = _coconut_sentinel  #1352 (line in Coconut source)
                y = _coconut_sentinel  #1352 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, These):  #1352 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_fields(_coconut_case_match_to_7, These, 'These', 2)  #1352 (line in Coconut source)
                if _coconut_match_temp_152 is not None:  #1352 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_152[0]  #1352 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_152[1]  #1352 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1352 (line in Coconut source)
            if _coconut_case_match_check_7:  #1352 (line in Coconut source)
                x = _coconut_match_set_name_x  #1352 (line in Coconut source)
                y = _coconut_match_set_name_y  #1352 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1352 (line in Coconut source)
                return _coconut_tail_call_of(object)(This=x, That=y)  #1352 (line in Coconut source)

        if _coconut_case_match_check_7 is False:  #1349 (line in Coconut source)
            if TYPE_CHECKING:  #1349 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1349 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_7, This) or _coconut.isinstance(_coconut_case_match_to_7, That) or _coconut.isinstance(_coconut_case_match_to_7, These):  #1349 (line in Coconut source)
                    _coconut.match_already_handled()  #1349 (line in Coconut source)
                else:  #1349 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_7)  #1349 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_7)  #1349 (line in Coconut source)

        raise _coconut_MatchError('match T.cast(These_[T.Any, T.Any], self):', _coconut_case_match_to_7)  #1349 (line in Coconut source)


    @staticmethod  #1354 (line in Coconut source)
    @_coconut_tco  #1355 (line in Coconut source)
    def __parseJSON__(v: Value, a: T.Any=T.Any, b: T.Any=T.Any) -> Either:  #1355 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("These", _coconut_partial(_parse_these, a, b), v)  #1356 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1356 (line in Coconut source)

@_coconut_tco  #1359 (line in Coconut source)
def _parse_these(a: T.Any, b: T.Any, obj: T.Mapping[str, Value]) -> Either:  #1359 (line in Coconut source)
    _coconut_case_match_to_8 = (set(obj), field(obj, "This", a), field(obj, "That", b))  #1360 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #1361 (line in Coconut source)
    if TYPE_CHECKING:  #1361 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1361 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1361 (line in Coconut source)
        x = _coconut_sentinel  #1361 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("This" in _coconut_case_match_to_8[0]):  #1361 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1361 (line in Coconut source)
        _coconut_case_match_check_8 = True  #1361 (line in Coconut source)
    if _coconut_case_match_check_8:  #1361 (line in Coconut source)
        x = _coconut_match_set_name_x  #1361 (line in Coconut source)
    if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1361 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", *()}, x, _) = x |> fmap$(This)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1361 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #1361 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(This, x)  #1361 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1362 (line in Coconut source)
        if not TYPE_CHECKING:  #1362 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_8) if (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence)) else -1  #1362 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1362 (line in Coconut source)
            if TYPE_CHECKING:  #1362 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1362 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1362 (line in Coconut source)
                y = _coconut_sentinel  #1362 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("That" in _coconut_case_match_to_8[0]):  #1362 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1362 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1362 (line in Coconut source)
            if _coconut_case_match_check_8:  #1362 (line in Coconut source)
                y = _coconut_match_set_name_y  #1362 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1362 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"That", *()}, _, y) = y |> fmap$(That)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1362 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1362 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(That, y)  #1362 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1363 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1363 (line in Coconut source)
            if TYPE_CHECKING:  #1363 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1363 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1363 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1363 (line in Coconut source)
                x = _coconut_sentinel  #1363 (line in Coconut source)
                y = _coconut_sentinel  #1363 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 2) and ("This" in _coconut_case_match_to_8[0]) and ("That" in _coconut_case_match_to_8[0]):  #1363 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1363 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1363 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1363 (line in Coconut source)
            if _coconut_case_match_check_8:  #1363 (line in Coconut source)
                x = _coconut_match_set_name_x  #1363 (line in Coconut source)
                y = _coconut_match_set_name_y  #1363 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1363 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1363 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1363 (line in Coconut source)
            if TYPE_CHECKING:  #1364 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1364 (line in Coconut source)
            else:  #1364 (line in Coconut source)
                @_coconut_tco  #1364 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1364 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1364 (line in Coconut source)
                    _coconut_match_check_14 = False  #1364 (line in Coconut source)
                    if TYPE_CHECKING:  #1364 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #1364 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #1364 (line in Coconut source)
                        x = _coconut_sentinel  #1364 (line in Coconut source)
                        y = _coconut_sentinel  #1364 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1364 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1364 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #1364 (line in Coconut source)
                        _coconut_match_temp_153 = _coconut_match_args[0]  #1364 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_153, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_153, _coconut.list) or _coconut.isinstance(_coconut_match_temp_153, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_153) == 2):  #1364 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_153[0]  #1364 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_153[1]  #1364 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1364 (line in Coconut source)
                                _coconut_match_check_14 = True  #1364 (line in Coconut source)
                    if _coconut_match_check_14:  #1364 (line in Coconut source)
                        x = _coconut_match_set_name_x  #1364 (line in Coconut source)
                        y = _coconut_match_set_name_y  #1364 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_153, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_153, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_153, _coconut.str_like_types)):  #1364 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1364 (line in Coconut source)
                    if _coconut_match_check_14 is False:  #1364 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case ({"This", "That", *()}, x, y) = x `_both` y |> fmap$(def ((x, y)) => These(x, y))', _coconut_match_args)  #1364 (line in Coconut source)
                    return _coconut_tail_call_of(These)(x, y)  #1364 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (_both)(x, y))  #1363 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing These failed, expected 'This' or 'That' or both")  #1364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_these)  #1359 (line in Coconut source)


def _parse_version(text: str) -> Maybe[Version]:  #1367 (line in Coconut source)
    return (nothing if (__coconut_none_coalesce_4__ := next((Just(version) for version, rest in readP_to_S(parseVersion, text) if not rest), None)) is None else __coconut_none_coalesce_4__)  #1368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_version)  #1367 (line in Coconut source)


@instance(Version)  #1371 (line in Coconut source)
class _VersionJSON():  #1372 (line in Coconut source)
    @_coconut_tco  #1373 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1373 (line in Coconut source)
        return _coconut_tail_call_of(showVersion)(T.cast(Version, self))  #1373 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1375 (line in Coconut source)
        return String(showVersion(T.cast(Version, self)))  #1375 (line in Coconut source)


    @staticmethod  #1377 (line in Coconut source)
    @_coconut_tco  #1378 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1378 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("Version", _parse_version, text)  #1378 (line in Coconut source)


    @staticmethod  #1380 (line in Coconut source)
    @_coconut_tco  #1381 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1381 (line in Coconut source)
        return _coconut_tail_call_of(withText)("Version", _coconut_partial(fromJSONKey, Version), v)  #1381 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1381 (line in Coconut source)

__all__ = [  #1384 (line in Coconut source)
    "Value",  #1385 (line in Coconut source)
    "Object",  #1386 (line in Coconut source)
    "Array",  #1387 (line in Coconut source)
    "String",  #1388 (line in Coconut source)
    "Number",  #1389 (line in Coconut source)
    "Bool",  #1390 (line in Coconut source)
    "Null",  #1391 (line in Coconut source)
    "object",  #1392 (line in Coconut source)
    "pair",  #1393 (line in Coconut source)
    "emptyObject",  #1394 (line in Coconut source)
    "emptyArray",  #1395 (line in Coconut source)
    "toJSON",  #1396 (line in Coconut source)
    "encode",  #1397 (line in Coconut source)
    "encodePretty",  #1398 (line in Coconut source)
    "Result",  #1399 (line in Coconut source)
    "Error",  #1400 (line in Coconut source)
    "Success",  #1401 (line in Coconut source)
    "fromJSON",  #1402 (line in Coconut source)
    "parseJSON",  #1403 (line in Coconut source)
    "eitherDecode",  #1404 (line in Coconut source)
    "eitherDecodeStrict",  #1405 (line in Coconut source)
    "decode",  #1406 (line in Coconut source)
    "decodeStrict",  #1407 (line in Coconut source)
    "parseEither",  #1408 (line in Coconut source)
    "parseMaybe",  #1409 (line in Coconut source)
    "withObject",  #1410 (line in Coconut source)
    "withArray",  #1411 (line in Coconut source)
    "withText",  #1412 (line in Coconut source)
    "withScientific",  #1413 (line in Coconut source)
    "withBool",  #1414 (line in Coconut source)
    "field",  #1415 (line in Coconut source)
    "fieldMaybe", "_coconut_op_U2e_U21_U3d",  #1416 (line in Coconut source)
    "pairOmit",  #1418 (line in Coconut source)
    "explicitToField",  #1419 (line in Coconut source)
    "isEmptyArray",  #1420 (line in Coconut source)
    "SumEncoding",  #1421 (line in Coconut source)
    "TaggedObject",  #1422 (line in Coconut source)
    "UntaggedValue",  #1423 (line in Coconut source)
    "ObjectWithSingleField",  #1424 (line in Coconut source)
    "TwoElemArray",  #1425 (line in Coconut source)
    "defaultTaggedObject",  #1426 (line in Coconut source)
    "Options",  #1427 (line in Coconut source)
    "defaultOptions",  #1428 (line in Coconut source)
    "camelTo2",  #1429 (line in Coconut source)
    "omitField",  #1430 (line in Coconut source)
    "genericToJSON",  #1431 (line in Coconut source)
    "toJSONKey",  #1432 (line in Coconut source)
    "fromJSONKey",  #1433 (line in Coconut source)
    "genericParseJSON",  #1434 (line in Coconut source)
    "omittedField",  #1435 (line in Coconut source)
    "deriveJSON",  #1436 (line in Coconut source)
    "decodeStrictText",  #1437 (line in Coconut source)
    "eitherDecodeStrictText",  #1438 (line in Coconut source)
    "decode_",  #1439 (line in Coconut source)
    "eitherDecode_",  #1440 (line in Coconut source)
    "decodeStrict_",  #1441 (line in Coconut source)
    "eitherDecodeStrict_",  #1442 (line in Coconut source)
    "AesonException",  #1443 (line in Coconut source)
    "throwDecode",  #1444 (line in Coconut source)
    "throwDecodeStrict",  #1445 (line in Coconut source)
    "throwDecodeStrictText",  #1446 (line in Coconut source)
    "encodeFile",  #1447 (line in Coconut source)
    "decodeFileStrict",  #1448 (line in Coconut source)
    "eitherDecodeFileStrict",  #1449 (line in Coconut source)
    "decodeFileStrict_",  #1450 (line in Coconut source)
    "eitherDecodeFileStrict_",  #1451 (line in Coconut source)
    "withEmbeddedJSON",  #1452 (line in Coconut source)
    "typeMismatch",  #1453 (line in Coconut source)
    "unexpected",  #1454 (line in Coconut source)
    "parseFail",  #1455 (line in Coconut source)
    "modifyFailure",  #1456 (line in Coconut source)
    "prependFailure",  #1457 (line in Coconut source)
    "JSONPathElement",  #1458 (line in Coconut source)
    "Key",  #1459 (line in Coconut source)
    "Index",  #1460 (line in Coconut source)
    "withPath", "_coconut_op_U3c_U3f_U3e",  #1461 (line in Coconut source)
    "formatRelativePath",  #1463 (line in Coconut source)
    "formatPath",  #1464 (line in Coconut source)
    "formatError",  #1465 (line in Coconut source)
    "explicitParseField",  #1466 (line in Coconut source)
    "explicitParseFieldMaybe",  #1467 (line in Coconut source)
    "explicitParseFieldMaybe_",  #1468 (line in Coconut source)
    "fieldMaybe_",  #1469 (line in Coconut source)
    "fieldOmit",  #1470 (line in Coconut source)
    "parseField",  #1471 (line in Coconut source)
    "parseFieldMaybe",  #1472 (line in Coconut source)
    "parseFieldMaybe_",  #1473 (line in Coconut source)
    "parseFieldOmit",  #1474 (line in Coconut source)
    "parseIndexedJSON",  #1475 (line in Coconut source)
    "listParser"]  #1476 (line in Coconut source)
