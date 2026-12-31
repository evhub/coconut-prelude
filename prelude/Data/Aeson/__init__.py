#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1daad965

# Compiled with Coconut version 3.4.0-post_dev116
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
    _coconut_header_info = ('3.4.0-post_dev116', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #49 (line in Coconut source)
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
            return (map)(  #145 (line in Coconut source)
                _coconut_base_compose(frozendict, (Object, 0, False)),  #146 (line in Coconut source)
                shrink(T.Dict[str, Value], items))  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #148 (line in Coconut source)
            if TYPE_CHECKING:  #148 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #148 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_sentinel  #148 (line in Coconut source)
                elems = _coconut_sentinel  #148 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Array):  #148 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Array and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Array, 'Array', 1)  #148 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #148 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_1[0]  #148 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_case_match_check_0:  #148 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #148 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #148 (line in Coconut source)
                return (map)(_coconut_base_compose(tuple, (Array, 0, False)), shrink(T.List[Value], elems))  #148 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #149 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #149 (line in Coconut source)
                text = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, String):  #149 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is String and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, String, 'String', 1)  #149 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #149 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_2[0]  #149 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_case_match_check_0:  #149 (line in Coconut source)
                text = _coconut_match_set_name_text  #149 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
                return (map)(String, shrink(str, text))  #149 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #150 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #150 (line in Coconut source)
                n = _coconut_sentinel  #150 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Number):  #150 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Number and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Number, 'Number', 1)  #150 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #150 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3[0]  #150 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_case_match_check_0:  #150 (line in Coconut source)
                n = _coconut_match_set_name_n  #150 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #150 (line in Coconut source)
                return (map)(Number, shrink(type(n), n))  #150 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #151 (line in Coconut source)
                b = _coconut_sentinel  #151 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Bool):  #151 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Bool and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Bool, 'Bool', 1)  #151 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #151 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_4[0]  #151 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_case_match_check_0:  #151 (line in Coconut source)
                b = _coconut_match_set_name_b  #151 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
                return (map)(Bool, shrink(bool, b))  #151 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #152 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Null):  #152 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Null and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, Null, 'Null', 0)  #152 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #152 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
                return ()  #152 (line in Coconut source)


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
if not TYPE_CHECKING: _coconut_union_Value = _coconut.class_named(_coconut_py_str('Value'))(_coconut_union_Value)  #118 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.NamedTuple("Object", [("items", 'T.Mapping[str, T.Any]')]), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('items',)  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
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

class Array(_coconut_union_Value, _coconut.NamedTuple("Array", [("elems", 'T.Tuple[T.Any, ...]')]), _coconut.union_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('elems',)  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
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

class String(_coconut_union_Value, _coconut.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #130 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('text',)  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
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
class Number(_coconut_union_Value, _coconut.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float, Scientific]')]), _coconut.union_variant):  #131 (line in Coconut source)
    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('n',)  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #131 (line in Coconut source)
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
class Bool(_coconut_union_Value, _coconut.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('b',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)


if TYPE_CHECKING:  #118 (line in Coconut source)
    Value: _coconut.typing.TypeAlias = Object | Array | String | Number | Bool | Null  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, String, Number, Bool, Null)  #118 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #118 (line in Coconut source)
    Value = _coconut_union_Value  #118 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def _arbitrary_value(size: int) -> T.Any:  #155 (line in Coconut source)
    from prelude.Test.QuickCheck import arbitrary  #156 (line in Coconut source)
    from prelude.Test.QuickCheck import elements  #156 (line in Coconut source)
    from prelude.Test.QuickCheck import listOf  #156 (line in Coconut source)
    from prelude.Test.QuickCheck import oneof  #156 (line in Coconut source)
    from prelude.Test.QuickCheck import resize  #156 (line in Coconut source)
    texts = arbitrary(str)  #157 (line in Coconut source)
    parts = resize(size // 4, arbitrary(Value))  #158 (line in Coconut source)
    leaves = [  #159 (line in Coconut source)
        elements([Null(), Bool(True), Bool(False)]),  #160 (line in Coconut source)
        (fmap)(String, texts),  #161 (line in Coconut source)
        (fmap)(Number, arbitrary(int)),  #162 (line in Coconut source)
        (fmap)(_coconut_base_compose(_plainest, (Number, 0, False)), arbitrary(Scientific))]  #163 (line in Coconut source)
    return _coconut_tail_call_of(oneof)(leaves if size < 2 else leaves + [  #165 (line in Coconut source)
        (fmap)(_coconut_base_compose(tuple, (Array, 0, False)), listOf(parts)),  #166 (line in Coconut source)
        (fmap)(_coconut_base_compose(frozendict, (Object, 0, False)), listOf(liftA2((_coconut_comma_op), texts, parts)))])  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_value)  #155 (line in Coconut source)


def _value_type_name(v: T.Any) -> str:  #171 (line in Coconut source)
    return (type(v).__name__ if (isinstance)(v, Value) else "a non-Value")  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #171 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #176 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #181 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(  #183 (line in Coconut source)
        kwargs.items())  #184 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #176 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #188 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #191 (line in Coconut source)
    return (key, toJSON(value))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #188 (line in Coconut source)


def pairOmit(key: str, value: T.Any) -> T.List[(_coconut.typing.Tuple[str, Value])]:  #195 (line in Coconut source)
    """
    (.?=) :: ToJSON v => Key -> v -> [Pair]
    -- no pairs at all if value is Nothing (or None), otherwise one:
    --  object([pair("a", 1), *pairOmit("b", b)])
    """  #200 (line in Coconut source)
    return [] if omitField(value) else [pair(key, value),]  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairOmit)  #195 (line in Coconut source)


def explicitToField(encoder: _coconut.typing.Callable[[T.Any], Value], key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #204 (line in Coconut source)
    """
    explicitToField :: (v -> Value) -> Key -> v -> Pair
    """  #207 (line in Coconut source)
    return (key, encoder(value))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitToField)  #204 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)
emptyArray: Value = Array(())  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)


def isEmptyArray(v: Value) -> bool:  #215 (line in Coconut source)
    """
    isEmptyArray :: Value -> Bool
    """  #218 (line in Coconut source)
    return v == emptyArray  #219 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyArray)  #215 (line in Coconut source)


class _coconut_union_SumEncoding(_coconut.union_base):  #225 (line in Coconut source)
    """
    data SumEncoding
        = TaggedObject {tagFieldName :: String, contentsFieldName :: String}
        | UntaggedValue | ObjectWithSingleField | TwoElemArray
    -- how to write which variant of a union a value is: in a field beside
    --  the variant's own, not at all, as {name: fields}, or as [name, fields]
    --  (the fields of a data type always have names, so contentsFieldName
    --  goes unused)
    """  #234 (line in Coconut source)
    __slots__ = ()  #225 (line in Coconut source)
    if TYPE_CHECKING:  #225 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TaggedObject], _coconut.typing.Type[UntaggedValue], _coconut.typing.Type[ObjectWithSingleField], _coconut.typing.Type[TwoElemArray]], ...]]'  #225 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SumEncoding]]'  #225 (line in Coconut source)
    else:  #225 (line in Coconut source)
        _coconut_union_variants = ('TaggedObject', 'UntaggedValue', 'ObjectWithSingleField', 'TwoElemArray')  #225 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SumEncoding = _coconut.class_named(_coconut_py_str('SumEncoding'))(_coconut_union_SumEncoding)  #225 (line in Coconut source)
class TaggedObject(_coconut_union_SumEncoding, _coconut.NamedTuple("TaggedObject", [("tagFieldName", 'str'), ("contentsFieldName", 'str')]), _coconut.union_variant):  #235 (line in Coconut source)
    __slots__ = ()  #235 (line in Coconut source)
    _coconut_is_data = True  #235 (line in Coconut source)
    __match_args__ = ('tagFieldName', 'contentsFieldName')  #235 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #235 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #235 (line in Coconut source)
    def __eq__(self, other):  #235 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #235 (line in Coconut source)
    def __hash__(self):  #235 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        tagFieldName: str  #235 (line in Coconut source)
        contentsFieldName: str  #235 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #235 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #235 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #235 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #235 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #235 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tagFieldName, contentsFieldName,) = _coconut.data_field_getters(2)  #235 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #235 (line in Coconut source)
    def __new__(cls, tagFieldName: str="tag", contentsFieldName: str="contents"):  #235 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tagFieldName, contentsFieldName))  #235 (line in Coconut source)
    if not TYPE_CHECKING:  #235 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #235 (line in Coconut source)
        _field_defaults = {"tagFieldName": __new__.__defaults__[0], "contentsFieldName": __new__.__defaults__[1]}  #235 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tagFieldName', 'contentsFieldName'))  #235 (line in Coconut source)
class UntaggedValue(_coconut_union_SumEncoding, _coconut.collections.namedtuple("UntaggedValue", ()), _coconut.union_variant):  #236 (line in Coconut source)
    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ()  #236 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)

class ObjectWithSingleField(_coconut_union_SumEncoding, _coconut.collections.namedtuple("ObjectWithSingleField", ()), _coconut.union_variant):  #237 (line in Coconut source)
    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ()  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)

class TwoElemArray(_coconut_union_SumEncoding, _coconut.collections.namedtuple("TwoElemArray", ()), _coconut.union_variant):  #238 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ()  #238 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)



#: defaultTaggedObject :: SumEncoding
if TYPE_CHECKING:  #225 (line in Coconut source)
    SumEncoding: _coconut.typing.TypeAlias = TaggedObject | UntaggedValue | ObjectWithSingleField | TwoElemArray  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    _coconut_union_SumEncoding.__union_variants__ = (TaggedObject, UntaggedValue, ObjectWithSingleField, TwoElemArray)  #225 (line in Coconut source)
    _coconut_union_SumEncoding.__union__ = _coconut_union_SumEncoding  #225 (line in Coconut source)
    SumEncoding = _coconut_union_SumEncoding  #225 (line in Coconut source)

defaultTaggedObject: SumEncoding = TaggedObject("tag", "contents")  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)


class Options(_coconut.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]'), ("constructorTagModifier", '_coconut.typing.Callable[[str], str]'), ("allNullaryToStringTag", 'bool'), ("omitNothingFields", 'bool'), ("allowOmittedFields", 'bool'), ("sumEncoding", 'SumEncoding'), ("unwrapUnaryRecords", 'bool'), ("tagSingleConstructors", 'bool'), ("rejectUnknownFields", 'bool')])):  #245 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String, ...}
    -- how a data type converts to and from JSON, with aeson's fields:
    --  change defaultOptions with _replace
    """  #260 (line in Coconut source)


    #: defaultOptions :: Options
    __slots__ = ()  #245 (line in Coconut source)
    _coconut_is_data = True  #245 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields')  #245 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #245 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #245 (line in Coconut source)
    def __eq__(self, other):  #245 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #245 (line in Coconut source)
    def __hash__(self):  #245 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #245 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]  #245 (line in Coconut source)
        allNullaryToStringTag: bool  #245 (line in Coconut source)
        omitNothingFields: bool  #245 (line in Coconut source)
        allowOmittedFields: bool  #245 (line in Coconut source)
        sumEncoding: SumEncoding  #245 (line in Coconut source)
        unwrapUnaryRecords: bool  #245 (line in Coconut source)
        tagSingleConstructors: bool  #245 (line in Coconut source)
        rejectUnknownFields: bool  #245 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #245 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #245 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #245 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #245 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #245 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields,) = _coconut.data_field_getters(9)  #245 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #245 (line in Coconut source)
    def __new__(cls,  #245 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident,  #246 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]=ident,  #247 (line in Coconut source)
        allNullaryToStringTag: bool=True,  #248 (line in Coconut source)
        omitNothingFields: bool=False,  #249 (line in Coconut source)
        allowOmittedFields: bool=True,  #250 (line in Coconut source)
        sumEncoding: SumEncoding=defaultTaggedObject,  #251 (line in Coconut source)
        unwrapUnaryRecords: bool=False,  #252 (line in Coconut source)
        tagSingleConstructors: bool=False,  #253 (line in Coconut source)
        rejectUnknownFields: bool=False):  #254 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields))  #245 (line in Coconut source)
    if not TYPE_CHECKING:  #245 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #245 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0], "constructorTagModifier": __new__.__defaults__[1], "allNullaryToStringTag": __new__.__defaults__[2], "omitNothingFields": __new__.__defaults__[3], "allowOmittedFields": __new__.__defaults__[4], "sumEncoding": __new__.__defaults__[5], "unwrapUnaryRecords": __new__.__defaults__[6], "tagSingleConstructors": __new__.__defaults__[7], "rejectUnknownFields": __new__.__defaults__[8]}  #245 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields'))  #245 (line in Coconut source)

defaultOptions = Options()  #264 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def camelTo2(sep: str, name: str) -> str:  #267 (line in Coconut source)
    """
    camelTo2 :: Char -> String -> String
    -- camelTo2("_", "CamelAPICase") == "camel_api_case"
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(((_re.sub)(r"([a-z0-9])([A-Z])", fr"\1{sep}\2",  #272 (line in Coconut source)
        (_re.sub)(r"([^\W_])([A-Z][a-z])", fr"\1{sep}\2", name)))  #274 (line in Coconut source)
        .lower)()  #276 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(camelTo2)  #267 (line in Coconut source)


def _all_nullary(base: T.Any) -> bool:  #283 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #283 (line in Coconut source)


if TYPE_CHECKING:  #287 (line in Coconut source)
    @_coconut_tco  #287 (line in Coconut source)
    def toJSON(x: T.Any) -> Value:  #287 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #287 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #292 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #292 (line in Coconut source)
            _coconut_case_x_0 = x  #292 (line in Coconut source)
            return _coconut_case_x_0  #292 (line in Coconut source)
        _coconut_case_x_1 = x  #293 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toJSON__"):  #293 (line in Coconut source)
            return toJSON(method(_coconut_case_x_1, "__toJSON__")())  #293 (line in Coconut source)
        if x is None:  #294 (line in Coconut source)
            return Null()  #294 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #295 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #295 (line in Coconut source)
            return Bool(_coconut_case_x_2)  #295 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #296 (line in Coconut source)
        if (isinstance)(_coconut_case_x_3, float) and _math.isnan(_coconut_case_x_3):  #296 (line in Coconut source)
            return Null()  #296 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #297 (line in Coconut source)
        if (isinstance)(_coconut_case_x_4, float) and _math.isinf(_coconut_case_x_4):  #298 (line in Coconut source)
            return String("+inf" if _coconut_case_x_4 > 0 else "-inf")  #299 (line in Coconut source)
        _coconut_case_item_0 = x  #300 (line in Coconut source)
        if _coconut.bool():  #300 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #300 (line in Coconut source)
            return Number(_coconut_case_x_5)  #300 (line in Coconut source)
        if _coconut.isinstance(x, str):  #301 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #301 (line in Coconut source)
            return String(_coconut_case_x_6)  #301 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #302 (line in Coconut source)
            y = _coconut_sentinel  #302 (line in Coconut source)
            return toJSON(y)  #302 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #303 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #303 (line in Coconut source)
            return Null()  #303 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #304 (line in Coconut source)
            l = _coconut_sentinel  #304 (line in Coconut source)
            return Object(_coconut_frozendict({"Left": toJSON(l)}))  #304 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #305 (line in Coconut source)
            r = _coconut_sentinel  #305 (line in Coconut source)
            return Object(_coconut_frozendict({"Right": toJSON(r)}))  #305 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #306 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #306 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #306 (line in Coconut source)
            return toJSON(_coconut_case_x_7.unwrap())  #306 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #307 (line in Coconut source)
        if (hasattr)(_coconut_case_x_8, "_fields"):  #307 (line in Coconut source)
            return genericToJSON(defaultOptions, _coconut_case_x_8)  #307 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #308 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #308 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #308 (line in Coconut source)
            return _mapping_to_json(_coconut_case_x_9)  #308 (line in Coconut source)
        _coconut_case_item_1 = x  #309 (line in Coconut source)
        if _coconut.bool():  #309 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #309 (line in Coconut source)
            return Array(  #309 (line in Coconut source)
                tuple(map(toJSON, _sorted_if_possible(_coconut_case_x_10))))  #310 (line in Coconut source)
        _coconut_case_item_2 = x  #312 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #312 (line in Coconut source)
        if _coconut.bool():  #313 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #312 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_4)  #313 (line in Coconut source)
            if not (isinstance)(_coconut_case_x_11, (bytes, bytearray)):  #313 (line in Coconut source)
                return Array(tuple(map(toJSON, _coconut_case_x_11)))  #314 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  #315 (line in Coconut source)
        raise TypeError(f"no ToJSON instance for {type(_coconut_case_x_12).__name__}")  #316 (line in Coconut source)


else:  #287 (line in Coconut source)
    @_coconut_tco  #287 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #287 (line in Coconut source)
    def toJSON(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #287 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #287 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #287 (line in Coconut source)
        while True:  #287 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #287 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #287 (line in Coconut source)
            if not _coconut_match_check_0:  #292 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #292 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #292 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Value):  #292 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_0 = True  #292 (line in Coconut source)
                if _coconut_match_check_0:  #292 (line in Coconut source)
                    x = _coconut_match_set_name_x  #292 (line in Coconut source)

                    return x  #292 (line in Coconut source)

            if not _coconut_match_check_0:  #293 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #293 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #293 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #293 (line in Coconut source)
                    if not _coconut_match_kwargs:  #293 (line in Coconut source)
                        _coconut_match_check_0 = True  #293 (line in Coconut source)
                if _coconut_match_check_0:  #293 (line in Coconut source)
                    x = _coconut_match_set_name_x  #293 (line in Coconut source)
                    if (defines)(x, "__toJSON__"):  #293 (line in Coconut source)

                        try:  #293 (line in Coconut source)
                            _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #293 (line in Coconut source)
                        except _coconut.NameError:  #293 (line in Coconut source)
                            _coconut_tre_check_0 = False  #293 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #293 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(method(x, "__toJSON__")())  #293 (line in Coconut source)
                            continue  #293 (line in Coconut source)
                        else:  #293 (line in Coconut source)
                            return _coconut_tail_call_of(toJSON)(method(x, "__toJSON__")())  #293 (line in Coconut source)

                    else:  #293 (line in Coconut source)
                        _coconut_match_check_0 = False  #293 (line in Coconut source)

            if not _coconut_match_check_0:  #294 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #294 (line in Coconut source)
                if _coconut_match_args_len == 1:  #294 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_0 = True  #294 (line in Coconut source)
                if _coconut_match_check_0:  #294 (line in Coconut source)

                    return Null()  #294 (line in Coconut source)

            if not _coconut_match_check_0:  #295 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #295 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #295 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_8, bool):  #295 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #295 (line in Coconut source)
                        if not _coconut_match_kwargs:  #295 (line in Coconut source)
                            _coconut_match_check_0 = True  #295 (line in Coconut source)
                if _coconut_match_check_0:  #295 (line in Coconut source)
                    x = _coconut_match_set_name_x  #295 (line in Coconut source)

                    return Bool(x)  #295 (line in Coconut source)

            if not _coconut_match_check_0:  #296 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #296 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #296 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #296 (line in Coconut source)
                    if not _coconut_match_kwargs:  #296 (line in Coconut source)
                        _coconut_match_check_0 = True  #296 (line in Coconut source)
                if _coconut_match_check_0:  #296 (line in Coconut source)
                    x = _coconut_match_set_name_x  #296 (line in Coconut source)
                    if (isinstance)(x, float) and _math.isnan(x):  #296 (line in Coconut source)

                        return Null()  #296 (line in Coconut source)
                    else:  #296 (line in Coconut source)
                        _coconut_match_check_0 = False  #296 (line in Coconut source)

            if not _coconut_match_check_0:  #297 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #297 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #297 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #297 (line in Coconut source)
                    if not _coconut_match_kwargs:  #297 (line in Coconut source)
                        _coconut_match_check_0 = True  #297 (line in Coconut source)
                if _coconut_match_check_0:  #297 (line in Coconut source)
                    x = _coconut_match_set_name_x  #297 (line in Coconut source)
                    if (isinstance)(x, float) and _math.isinf(x):  #298 (line in Coconut source)

                        return String("+inf" if x > 0 else "-inf")  #299 (line in Coconut source)
                    else:  #298 (line in Coconut source)
                        _coconut_match_check_0 = False  #297 (line in Coconut source)

            if not _coconut_match_check_0:  #300 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #300 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, (int, float)):  #300 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #300 (line in Coconut source)
                        if not _coconut_match_kwargs:  #300 (line in Coconut source)
                            _coconut_match_check_0 = True  #300 (line in Coconut source)
                if _coconut_match_check_0:  #300 (line in Coconut source)
                    x = _coconut_match_set_name_x  #300 (line in Coconut source)

                    return Number(x)  #300 (line in Coconut source)

            if not _coconut_match_check_0:  #301 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #301 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, str):  #301 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_0 = True  #301 (line in Coconut source)
                if _coconut_match_check_0:  #301 (line in Coconut source)
                    x = _coconut_match_set_name_x  #301 (line in Coconut source)

                    return String(x)  #301 (line in Coconut source)

            if not _coconut_match_check_0:  #302 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #302 (line in Coconut source)
                if _coconut_match_args_len == 1:  #302 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #302 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Just):  #302 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #302 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_14[0]  #302 (line in Coconut source)
                            if not _coconut_match_kwargs:  #302 (line in Coconut source)
                                _coconut_match_check_0 = True  #302 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #302 (line in Coconut source)
                            _coconut_match_check_0 = None  #302 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_13, Just, 'Just', 1, ())  #302 (line in Coconut source)
                if _coconut_match_check_0:  #302 (line in Coconut source)
                    y = _coconut_match_set_name_y  #302 (line in Coconut source)

                    try:  #302 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #302 (line in Coconut source)
                    except _coconut.NameError:  #302 (line in Coconut source)
                        _coconut_tre_check_0 = False  #302 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #302 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #302 (line in Coconut source)
                        continue  #302 (line in Coconut source)
                    else:  #302 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(y)  #302 (line in Coconut source)


            if not _coconut_match_check_0:  #303 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #303 (line in Coconut source)
                if _coconut_match_args_len == 1:  #303 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #303 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #303 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #303 (line in Coconut source)
                            if not _coconut_match_kwargs:  #303 (line in Coconut source)
                                _coconut_match_check_0 = True  #303 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #303 (line in Coconut source)
                            _coconut_match_check_0 = None  #303 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #303 (line in Coconut source)
                if _coconut_match_check_0:  #303 (line in Coconut source)

                    return Null()  #303 (line in Coconut source)

            if not _coconut_match_check_0:  #304 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #304 (line in Coconut source)
                if _coconut_match_args_len == 1:  #304 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #304 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Left):  #304 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #304 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_18[0]  #304 (line in Coconut source)
                            if not _coconut_match_kwargs:  #304 (line in Coconut source)
                                _coconut_match_check_0 = True  #304 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #304 (line in Coconut source)
                            _coconut_match_check_0 = None  #304 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_17, Left, 'Left', 1, ())  #304 (line in Coconut source)
                if _coconut_match_check_0:  #304 (line in Coconut source)
                    l = _coconut_match_set_name_l  #304 (line in Coconut source)

                    return Object(_coconut_frozendict({"Left": toJSON(l)}))  #304 (line in Coconut source)

            if not _coconut_match_check_0:  #305 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #305 (line in Coconut source)
                if _coconut_match_args_len == 1:  #305 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #305 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Right):  #305 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Right, 'Right', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #305 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_20[0]  #305 (line in Coconut source)
                            if not _coconut_match_kwargs:  #305 (line in Coconut source)
                                _coconut_match_check_0 = True  #305 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #305 (line in Coconut source)
                            _coconut_match_check_0 = None  #305 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_19, Right, 'Right', 1, ())  #305 (line in Coconut source)
                if _coconut_match_check_0:  #305 (line in Coconut source)
                    r = _coconut_match_set_name_r  #305 (line in Coconut source)

                    return Object(_coconut_frozendict({"Right": toJSON(r)}))  #305 (line in Coconut source)

            if not _coconut_match_check_0:  #306 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #306 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #306 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, Wrapper):  #306 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_0 = True  #306 (line in Coconut source)
                if _coconut_match_check_0:  #306 (line in Coconut source)
                    x = _coconut_match_set_name_x  #306 (line in Coconut source)

                    try:  #306 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #306 (line in Coconut source)
                    except _coconut.NameError:  #306 (line in Coconut source)
                        _coconut_tre_check_0 = False  #306 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #306 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #306 (line in Coconut source)
                        continue  #306 (line in Coconut source)
                    else:  #306 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(x.unwrap())  #306 (line in Coconut source)


            if not _coconut_match_check_0:  #307 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #307 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #307 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #307 (line in Coconut source)
                    if not _coconut_match_kwargs:  #307 (line in Coconut source)
                        _coconut_match_check_0 = True  #307 (line in Coconut source)
                if _coconut_match_check_0:  #307 (line in Coconut source)
                    x = _coconut_match_set_name_x  #307 (line in Coconut source)
                    if (hasattr)(x, "_fields"):  #307 (line in Coconut source)

                        return _coconut_tail_call_of(genericToJSON)(defaultOptions, x)  #307 (line in Coconut source)
                    else:  #307 (line in Coconut source)
                        _coconut_match_check_0 = False  #307 (line in Coconut source)

            if not _coconut_match_check_0:  #308 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #308 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, _abc.Mapping):  #308 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_0 = True  #308 (line in Coconut source)
                if _coconut_match_check_0:  #308 (line in Coconut source)
                    x = _coconut_match_set_name_x  #308 (line in Coconut source)

                    return _coconut_tail_call_of(_mapping_to_json)(x)  #308 (line in Coconut source)

            if not _coconut_match_check_0:  #309 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #309 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_24, (frozenset, set)):  #309 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_0 = True  #309 (line in Coconut source)
                if _coconut_match_check_0:  #309 (line in Coconut source)
                    x = _coconut_match_set_name_x  #309 (line in Coconut source)

                    return Array(  #309 (line in Coconut source)
                        tuple(map(toJSON, _sorted_if_possible(x))))  #310 (line in Coconut source)

            if not _coconut_match_check_0:  #312 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #312 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #312 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #312 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_25, _abc.Iterable):  #312 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_0 = True  #312 (line in Coconut source)
                if _coconut_match_check_0:  #312 (line in Coconut source)
                    x = _coconut_match_set_name_x  #312 (line in Coconut source)
                    if not (isinstance)(x, (bytes, bytearray)):  #313 (line in Coconut source)

                        return Array(tuple(map(toJSON, x)))  #314 (line in Coconut source)
                    else:  #313 (line in Coconut source)
                        _coconut_match_check_0 = False  #312 (line in Coconut source)

            if not _coconut_match_check_0:  #315 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #315 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #315 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #315 (line in Coconut source)
                    if not _coconut_match_kwargs:  #315 (line in Coconut source)
                        _coconut_match_check_0 = True  #315 (line in Coconut source)
                if _coconut_match_check_0:  #315 (line in Coconut source)
                    x = _coconut_match_set_name_x  #315 (line in Coconut source)

                    raise TypeError(f"no ToJSON instance for {type(x).__name__}")  #316 (line in Coconut source)



            if not _coconut_match_check_0:  #287 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #287 (line in Coconut source)
            return None  #287 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #287 (line in Coconut source)



def omitField(x: T.Any) -> bool:  #319 (line in Coconut source)
    """
    omitField :: ToJSON a => a -> Bool
    -- whether omitNothingFields and pairOmit leave x out
    """  #323 (line in Coconut source)
    return x is None or (isinstance)(x, Nothing)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omitField)  #319 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #327 (line in Coconut source)
    return (sorted(xs)  #328 (line in Coconut source)
        if all(((isinstance)(x, (int, float, str, Scientific)) for x in xs))  #329 (line in Coconut source)
        else list(xs))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def genericToJSON(opts: Options, x: T.Any) -> Value:  #334 (line in Coconut source)
    """
    genericToJSON :: (Generic a, GToJSON (Rep a)) => Options -> a -> Value
    -- the Value for a data type (or a variant of a union), as opts say
    """  #338 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #344 (line in Coconut source)
    _coconut_where_name_0 = opts.constructorTagModifier(type(x).__name__)  #345 (line in Coconut source)


    if _coconut_where_base_0 is not None or opts.tagSingleConstructors:  #341 (line in Coconut source)
        return _coconut_tail_call_of(_encode_variant)(opts, _coconut_where_name_0, x)  #340 (line in Coconut source)
    return _coconut_tail_call_of(_encode_fields)(opts, x)  #342 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToJSON)  #334 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def _encode_fields(opts: Options, x: T.Any) -> Value:  #348 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(x._fields) == 1 and _variant_base(type(x)) is None:  #350 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(getattr(x, x._fields[0]))  #349 (line in Coconut source)
    return Object(  #351 (line in Coconut source)
                _coconut_frozendict({opts.fieldLabelModifier(name): toJSON(getattr(x, name)) for name in x._fields  #353 (line in Coconut source)
                if not (opts.omitNothingFields and omitField(getattr(x, name)))}))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_fields)  #348 (line in Coconut source)


def _encode_variant(opts: Options, name: str, x: T.Any) -> Value:  #360 (line in Coconut source)
    if (  #361 (line in Coconut source)
        opts.allNullaryToStringTag  #362 (line in Coconut source)
        and _all_nullary((type(x) if (__coconut_none_coalesce_0__ := _variant_base(type(x))) is None else __coconut_none_coalesce_0__))  #363 (line in Coconut source)
        and not x._fields):  #364 (line in Coconut source)
        return String(name)  #366 (line in Coconut source)
    fields = _encode_fields(opts, x)  #367 (line in Coconut source)
    _coconut_case_match_to_1 = opts.sumEncoding  #368 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #369 (line in Coconut source)
    if TYPE_CHECKING:  #369 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #369 (line in Coconut source)
        _coconut_match_set_name_tag = _coconut_sentinel  #369 (line in Coconut source)
        tag = _coconut_sentinel  #369 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject):  #369 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TaggedObject and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, TaggedObject, 'TaggedObject', 2)  #369 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #369 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_match_temp_27[0]  #369 (line in Coconut source)
            _coconut_case_match_check_1 = True  #369 (line in Coconut source)
    if _coconut_case_match_check_1:  #369 (line in Coconut source)
        tag = _coconut_match_set_name_tag  #369 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #369 (line in Coconut source)
        return Object(  #369 (line in Coconut source)
            _coconut_frozendict({tag: String(name)}) | T.cast(T.Any, fields).items)  #370 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #372 (line in Coconut source)
        if TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #372 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue):  #372 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is UntaggedValue and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, UntaggedValue, 'UntaggedValue', 0)  #372 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #372 (line in Coconut source)
                _coconut_case_match_check_1 = True  #372 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #372 (line in Coconut source)
            return fields if x._fields else String(name)  #372 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #373 (line in Coconut source)
        if TYPE_CHECKING:  #373 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #373 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField):  #373 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ObjectWithSingleField and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #373 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #373 (line in Coconut source)
                _coconut_case_match_check_1 = True  #373 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #373 (line in Coconut source)
            return Object(  #373 (line in Coconut source)
                _coconut_frozendict({name: fields if x._fields else emptyArray}))  #374 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #376 (line in Coconut source)
        if TYPE_CHECKING:  #376 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #376 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #376 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TwoElemArray and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, TwoElemArray, 'TwoElemArray', 0)  #376 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #376 (line in Coconut source)
                _coconut_case_match_check_1 = True  #376 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #376 (line in Coconut source)
            return Array((String(name), fields if x._fields else emptyArray))  #376 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #368 (line in Coconut source)
        if TYPE_CHECKING:  #368 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #368 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject) or _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue) or _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField) or _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #368 (line in Coconut source)
                _coconut.match_already_handled()  #368 (line in Coconut source)
            else:  #368 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #368 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #368 (line in Coconut source)

    raise _coconut_MatchError('return match opts.sumEncoding:', _coconut_case_match_to_1)  #368 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_variant)  #360 (line in Coconut source)


if TYPE_CHECKING:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def toJSONKey(x: T.Any) -> Maybe[str]:  #379 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #379 (line in Coconut source)

        _coconut_case_x_13 = x  #388 (line in Coconut source)
        if (defines)(_coconut_case_x_13, "__toJSONKey__"):  #388 (line in Coconut source)
            return Just(method(_coconut_case_x_13, "__toJSONKey__")())  #388 (line in Coconut source)
        if _coconut.isinstance(x, str):  #389 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #389 (line in Coconut source)
            return Just(_coconut_case_x_14)  #389 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #390 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #390 (line in Coconut source)
            return Just("true" if _coconut_case_x_15 else "false")  #390 (line in Coconut source)
        _coconut_case_item_3 = x  #391 (line in Coconut source)
        if _coconut.bool():  #391 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #391 (line in Coconut source)
            return Just(repr(_coconut_case_x_16))  #391 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #392 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #392 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #392 (line in Coconut source)
            return toJSONKey(_coconut_case_x_17.unwrap())  #392 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #393 (line in Coconut source)
        if _variant_base(type(_coconut_case_x_18)) is not None and _all_nullary(_variant_base(type(_coconut_case_x_18))):  #394 (line in Coconut source)
            return Just(type(_coconut_case_x_18).__name__)  #395 (line in Coconut source)
        return nothing  #396 (line in Coconut source)


else:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Maybe[str]'})  #379 (line in Coconut source)
    def toJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #379 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #379 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #379 (line in Coconut source)
        while True:  #379 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #379 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #379 (line in Coconut source)
            if not _coconut_match_check_1:  #388 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #388 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #388 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #388 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #388 (line in Coconut source)
                    if not _coconut_match_kwargs:  #388 (line in Coconut source)
                        _coconut_match_check_1 = True  #388 (line in Coconut source)
                if _coconut_match_check_1:  #388 (line in Coconut source)
                    x = _coconut_match_set_name_x  #388 (line in Coconut source)
                    if (defines)(x, "__toJSONKey__"):  #388 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(method(x, "__toJSONKey__")())  #388 (line in Coconut source)
                    else:  #388 (line in Coconut source)
                        _coconut_match_check_1 = False  #388 (line in Coconut source)

            if not _coconut_match_check_1:  #389 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #389 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #389 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #389 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, str):  #389 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #389 (line in Coconut source)
                        if not _coconut_match_kwargs:  #389 (line in Coconut source)
                            _coconut_match_check_1 = True  #389 (line in Coconut source)
                if _coconut_match_check_1:  #389 (line in Coconut source)
                    x = _coconut_match_set_name_x  #389 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #389 (line in Coconut source)

            if not _coconut_match_check_1:  #390 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #390 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #390 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, bool):  #390 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #390 (line in Coconut source)
                        if not _coconut_match_kwargs:  #390 (line in Coconut source)
                            _coconut_match_check_1 = True  #390 (line in Coconut source)
                if _coconut_match_check_1:  #390 (line in Coconut source)
                    x = _coconut_match_set_name_x  #390 (line in Coconut source)

                    return _coconut_tail_call_of(Just)("true" if x else "false")  #390 (line in Coconut source)

            if not _coconut_match_check_1:  #391 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #391 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #391 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_34, (int, float)):  #391 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #391 (line in Coconut source)
                        if not _coconut_match_kwargs:  #391 (line in Coconut source)
                            _coconut_match_check_1 = True  #391 (line in Coconut source)
                if _coconut_match_check_1:  #391 (line in Coconut source)
                    x = _coconut_match_set_name_x  #391 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(repr(x))  #391 (line in Coconut source)

            if not _coconut_match_check_1:  #392 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #392 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #392 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_35, Wrapper):  #392 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35  #392 (line in Coconut source)
                        if not _coconut_match_kwargs:  #392 (line in Coconut source)
                            _coconut_match_check_1 = True  #392 (line in Coconut source)
                if _coconut_match_check_1:  #392 (line in Coconut source)
                    x = _coconut_match_set_name_x  #392 (line in Coconut source)

                    try:  #392 (line in Coconut source)
                        _coconut_tre_check_0 = toJSONKey is _coconut_recursive_func_1  #392 (line in Coconut source)
                    except _coconut.NameError:  #392 (line in Coconut source)
                        _coconut_tre_check_0 = False  #392 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #392 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x.unwrap())  #392 (line in Coconut source)
                        continue  #392 (line in Coconut source)
                    else:  #392 (line in Coconut source)
                        return _coconut_tail_call_of(toJSONKey)(x.unwrap())  #392 (line in Coconut source)


            if not _coconut_match_check_1:  #393 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #393 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #393 (line in Coconut source)
                    if not _coconut_match_kwargs:  #393 (line in Coconut source)
                        _coconut_match_check_1 = True  #393 (line in Coconut source)
                if _coconut_match_check_1:  #393 (line in Coconut source)
                    x = _coconut_match_set_name_x  #393 (line in Coconut source)
                    if _variant_base(type(x)) is not None and _all_nullary(_variant_base(type(x))):  #394 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(type(x).__name__)  #395 (line in Coconut source)
                    else:  #394 (line in Coconut source)
                        _coconut_match_check_1 = False  #393 (line in Coconut source)

            if not _coconut_match_check_1:  #396 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #396 (line in Coconut source)
                if _coconut_match_args_len == 1:  #396 (line in Coconut source)
                    if not _coconut_match_kwargs:  #396 (line in Coconut source)
                        _coconut_match_check_1 = True  #396 (line in Coconut source)
                if _coconut_match_check_1:  #396 (line in Coconut source)

                    return nothing  #396 (line in Coconut source)



            if _coconut_match_check_1 is False:  #379 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSONKey', _coconut_match_args, _coconut_match_kwargs)  #379 (line in Coconut source)
            return None  #379 (line in Coconut source)

    _coconut_recursive_func_1 = toJSONKey  #379 (line in Coconut source)



def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #399 (line in Coconut source)
    _coconut_where_keys_0 = (  #404 (line in Coconut source)
        (tuple)(  #407 (line in Coconut source)
        (map)(toJSONKey,  #406 (line in Coconut source)
        m.keys())))  #405 (line in Coconut source)


    return (Object(_coconut_frozendict({T.cast(T.Any, k).x: toJSON(v) for k, v in zip(_coconut_where_keys_0, m.values())}))  #400 (line in Coconut source)
        if all(((isinstance)(k, Just) for k in _coconut_where_keys_0))  #401 (line in Coconut source)
        else Array(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items()))))  #402 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #399 (line in Coconut source)


def _python_number(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float]:  #411 (line in Coconut source)
    return (float(n) if (isinstance)(n, Scientific) else n)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_number)  #411 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def _plain(v: Value, number: _coconut.typing.Callable[[T.Any], T.Any]=_python_number) -> T.Any:  #416 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #417 (line in Coconut source)
    _coconut_case_match_to_2 = v  #418 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #419 (line in Coconut source)
    if TYPE_CHECKING:  #419 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #419 (line in Coconut source)
        _coconut_match_set_name_items = _coconut_sentinel  #419 (line in Coconut source)
        items = _coconut_sentinel  #419 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Object):  #419 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Object and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Object, 'Object', 1)  #419 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #419 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_37[0]  #419 (line in Coconut source)
            _coconut_case_match_check_2 = True  #419 (line in Coconut source)
    if _coconut_case_match_check_2:  #419 (line in Coconut source)
        items = _coconut_match_set_name_items  #419 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #419 (line in Coconut source)
        return {k: _plain(item, number) for k, item in items.items()}  #420 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #421 (line in Coconut source)
        if TYPE_CHECKING:  #421 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #421 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #421 (line in Coconut source)
            elems = _coconut_sentinel  #421 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Array):  #421 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Array and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Array, 'Array', 1)  #421 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #421 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_38[0]  #421 (line in Coconut source)
                _coconut_case_match_check_2 = True  #421 (line in Coconut source)
        if _coconut_case_match_check_2:  #421 (line in Coconut source)
            elems = _coconut_match_set_name_elems  #421 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #421 (line in Coconut source)
            return [_plain(e, number) for e in elems]  #422 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #423 (line in Coconut source)
        if TYPE_CHECKING:  #423 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #423 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #423 (line in Coconut source)
            text = _coconut_sentinel  #423 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, String):  #423 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is String and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, String, 'String', 1)  #423 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #423 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_39[0]  #423 (line in Coconut source)
                _coconut_case_match_check_2 = True  #423 (line in Coconut source)
        if _coconut_case_match_check_2:  #423 (line in Coconut source)
            text = _coconut_match_set_name_text  #423 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #423 (line in Coconut source)
            return text  #424 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #425 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #425 (line in Coconut source)
            n = _coconut_sentinel  #425 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Number):  #425 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Number and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Number, 'Number', 1)  #425 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #425 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_40[0]  #425 (line in Coconut source)
                _coconut_case_match_check_2 = True  #425 (line in Coconut source)
        if _coconut_case_match_check_2:  #425 (line in Coconut source)
            n = _coconut_match_set_name_n  #425 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #425 (line in Coconut source)
            return _coconut_tail_call_of(number)(n)  #426 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #427 (line in Coconut source)
        if TYPE_CHECKING:  #427 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #427 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #427 (line in Coconut source)
            b = _coconut_sentinel  #427 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Bool):  #427 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Bool and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Bool, 'Bool', 1)  #427 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #427 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_41[0]  #427 (line in Coconut source)
                _coconut_case_match_check_2 = True  #427 (line in Coconut source)
        if _coconut_case_match_check_2:  #427 (line in Coconut source)
            b = _coconut_match_set_name_b  #427 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #427 (line in Coconut source)
            return b  #428 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #429 (line in Coconut source)
        return None  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #416 (line in Coconut source)


def _from_plain(x: T.Any) -> Value:  #433 (line in Coconut source)
    """The Value for json.loads's result."""  #434 (line in Coconut source)
    _coconut_case_match_to_3 = x  #435 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #436 (line in Coconut source)
    if TYPE_CHECKING:  #436 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #436 (line in Coconut source)
    if _coconut_case_match_to_3 is None:  #436 (line in Coconut source)
        _coconut_case_match_check_3 = True  #436 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #436 (line in Coconut source)
        return Null()  #437 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #438 (line in Coconut source)
        if TYPE_CHECKING:  #438 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #438 (line in Coconut source)
            assert x is not None  #438 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_3, bool, 'bool', 0) is not None)):  #438 (line in Coconut source)
            _coconut_case_match_check_3 = True  #438 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #438 (line in Coconut source)
            if TYPE_CHECKING:  #438 (line in Coconut source)
                assert _coconut.isinstance(x, bool)  #438 (line in Coconut source)
            return Bool(x)  #439 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #440 (line in Coconut source)
        if TYPE_CHECKING:  #440 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #440 (line in Coconut source)
            assert not _coconut.isinstance(x, bool)  #440 (line in Coconut source)
        _coconut_case_match_check_3 = True  #440 (line in Coconut source)
        if _coconut_case_match_check_3:  #440 (line in Coconut source)
            _coconut_case_match_check_3 = False  #440 (line in Coconut source)
            if not _coconut_case_match_check_3:  #440 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_3, int, 'int', 0) is not None)):  #440 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #440 (line in Coconut source)

            if not _coconut_case_match_check_3:  #440 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_3, float, 'float', 0) is not None)):  #440 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #440 (line in Coconut source)

            if not _coconut_case_match_check_3:  #440 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Scientific):  #440 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_3, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #440 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #440 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #440 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #440 (line in Coconut source)
            if TYPE_CHECKING:  #440 (line in Coconut source)
                assert _coconut.isinstance(x, (int, float, Scientific))  #440 (line in Coconut source)
            return Number(x)  #441 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #442 (line in Coconut source)
        if TYPE_CHECKING:  #442 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #442 (line in Coconut source)
            assert not _coconut.isinstance(x, (int, float, _coconut.unhandled_data_type(Scientific, 2)[0] or Scientific))  #442 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_3, str, 'str', 0) is not None)):  #442 (line in Coconut source)
            _coconut_case_match_check_3 = True  #442 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #442 (line in Coconut source)
            if TYPE_CHECKING:  #442 (line in Coconut source)
                assert _coconut.isinstance(x, str)  #442 (line in Coconut source)
            return String(x)  #443 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #444 (line in Coconut source)
        if TYPE_CHECKING:  #444 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #444 (line in Coconut source)
            assert not _coconut.isinstance(x, str)  #444 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, list)) and ((list is _coconut.list or _coconut_match_fields(_coconut_case_match_to_3, list, 'list', 0) is not None)):  #444 (line in Coconut source)
            _coconut_case_match_check_3 = True  #444 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #444 (line in Coconut source)
            if TYPE_CHECKING:  #444 (line in Coconut source)
                assert _coconut.isinstance(x, list)  #444 (line in Coconut source)
            return Array(tuple(map(_from_plain, x)))  #445 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #446 (line in Coconut source)
        if TYPE_CHECKING:  #446 (line in Coconut source)
            assert not _coconut.isinstance(x, list)  #446 (line in Coconut source)
        return Object(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #433 (line in Coconut source)


class _NeedsAllDigits(Exception):  #450 (line in Coconut source)
    """Raised for a Value with a number that json.dumps would write as a different one."""  #451 (line in Coconut source)


if TYPE_CHECKING:  #454 (line in Coconut source)
    @_coconut_tco  #454 (line in Coconut source)
    def _plainest(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float, Scientific]:  #454 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #454 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #459 (line in Coconut source)
        if not (isinstance)(n, Scientific):  #457 (line in Coconut source)
            return n  #457 (line in Coconut source)
        # (up to the exponent that aeson writes an integer out in full for)
        if _coconut.isinstance(n, Scientific):  #459 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Scientific)(n))[1]  #459 (line in Coconut source)
            _coconut_case_n_0 = n  #459 (line in Coconut source)
            if e <= 1024 and isInteger(_coconut_case_n_0):  #459 (line in Coconut source)
                return int(_coconut_case_n_0)  #459 (line in Coconut source)
        _coconut_case_n_1 = _coconut_sentinel  #460 (line in Coconut source)
        return _simplest(_coconut_case_n_1)  #460 (line in Coconut source)


else:  #454 (line in Coconut source)
    @_coconut_tco  #454 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": '_coconut.typing.Union[int, float, Scientific]'})  #454 (line in Coconut source)
    def _plainest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #454 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #454 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #454 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #454 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #454 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #454 (line in Coconut source)
        if not _coconut_match_check_2:  #457 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #457 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #457 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #457 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_43  #457 (line in Coconut source)
                if not _coconut_match_kwargs:  #457 (line in Coconut source)
                    _coconut_match_check_2 = True  #457 (line in Coconut source)
            if _coconut_match_check_2:  #457 (line in Coconut source)
                n = _coconut_match_set_name_n  #457 (line in Coconut source)
                if not (isinstance)(n, Scientific):  #457 (line in Coconut source)

                    return n  #457 (line in Coconut source)

                else:  #457 (line in Coconut source)
                    _coconut_match_check_2 = False  #457 (line in Coconut source)

        if not _coconut_match_check_2:  #459 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #459 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #459 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #459 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Scientific):  #459 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_44  #459 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #459 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #459 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_45[1]  #459 (line in Coconut source)
                        if not _coconut_match_kwargs:  #459 (line in Coconut source)
                            _coconut_match_check_2 = True  #459 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #459 (line in Coconut source)
                        _coconut_match_check_2 = None  #459 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_44, Scientific, 'Scientific', 2, ())  #459 (line in Coconut source)
            if _coconut_match_check_2:  #459 (line in Coconut source)
                n = _coconut_match_set_name_n  #459 (line in Coconut source)
                e = _coconut_match_set_name_e  #459 (line in Coconut source)
                if e <= 1024 and isInteger(n):  #459 (line in Coconut source)

                    return int(n)  #459 (line in Coconut source)
                else:  #459 (line in Coconut source)
                    _coconut_match_check_2 = False  #459 (line in Coconut source)

        if not _coconut_match_check_2:  #460 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #460 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #460 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #460 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_46  #460 (line in Coconut source)
                if not _coconut_match_kwargs:  #460 (line in Coconut source)
                    _coconut_match_check_2 = True  #460 (line in Coconut source)
            if _coconut_match_check_2:  #460 (line in Coconut source)
                n = _coconut_match_set_name_n  #460 (line in Coconut source)

                return _coconut_tail_call_of(_simplest)(n)  #460 (line in Coconut source)



        if not _coconut_match_check_2:  #454 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plainest', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #454 (line in Coconut source)




def _dumpable(n: _coconut.typing.Union[int, float, Scientific]) -> T.Any:  #463 (line in Coconut source)
    """A number for json.dumps to write."""  #464 (line in Coconut source)
    plain = _plainest(n)  #465 (line in Coconut source)
    if (isinstance)(plain, Scientific):  #466 (line in Coconut source)
        raise _NeedsAllDigits()  #467 (line in Coconut source)
    return plain  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumpable)  #463 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def _dumps(v: Value, indent: _coconut.typing.Optional[int]) -> bytes:  #471 (line in Coconut source)
    try:  #472 (line in Coconut source)
        text = _json.dumps(_plain(v, _dumpable), **_style(indent))  #473 (line in Coconut source)
    except _NeedsAllDigits:  #474 (line in Coconut source)
        return _coconut_tail_call_of(_written(indent, "\n", v).encode)("utf-8")  #475 (line in Coconut source)
    return _coconut_tail_call_of(text.encode)("utf-8")  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumps)  #471 (line in Coconut source)


def _style(indent: _coconut.typing.Optional[int]) -> dict[str, T.Any]:  #479 (line in Coconut source)
    return {  #480 (line in Coconut source)
        "indent": indent,  #481 (line in Coconut source)
        "separators": (",", ":" if indent is None else ": "),  #482 (line in Coconut source)
        "ensure_ascii": False,  #483 (line in Coconut source)
        "allow_nan": False}  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style)  #479 (line in Coconut source)


if TYPE_CHECKING:  #488 (line in Coconut source)
    @_coconut_tco  #488 (line in Coconut source)
    def _written(indent: _coconut.typing.Optional[int], margin: str, v: Value) -> str:  #488 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #488 (line in Coconut source)

        if _coconut.isinstance(v, Object):  #491 (line in Coconut source)
            items = v.items  #491 (line in Coconut source)
            if items:  #491 (line in Coconut source)
                colon = ":" if indent is None else ": "  #492 (line in Coconut source)
                inner = margin + " " * ((0 if indent is None else indent))  #493 (line in Coconut source)
                return _bracketed("{", "}", indent, margin, [  #494 (line in Coconut source)
                    _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item)  #495 (line in Coconut source)
                    for k, item in items.items()])  #496 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #498 (line in Coconut source)
            elems = v.elems  #498 (line in Coconut source)
            if elems:  #498 (line in Coconut source)
                return _bracketed(  #499 (line in Coconut source)
                    "[",  #500 (line in Coconut source)
                    "]",  #501 (line in Coconut source)
                    indent,  #502 (line in Coconut source)
                    margin,  #503 (line in Coconut source)
                    [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #504 (line in Coconut source)
        if _coconut.isinstance(v, Number):  #509 (line in Coconut source)
            n = v.n  #509 (line in Coconut source)
            if (isinstance)(_plainest(n), Scientific):  #509 (line in Coconut source)
                return formatScientific(Generic(), nothing, T.cast(T.Any, n))  #510 (line in Coconut source)
        return _json.dumps(_plain(v, _dumpable), **_style(indent))  #511 (line in Coconut source)


else:  #488 (line in Coconut source)
    @_coconut_tco  #488 (line in Coconut source)
    @_coconut_match_params('0 indent, margin, v', {"indent": '_coconut.typing.Optional[int]', "margin": 'str', "v": 'Value', "return": 'str'})  #488 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #488 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #488 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #488 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #488 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #488 (line in Coconut source)
        if not _coconut_match_check_3:  #491 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #491 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #491 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #491 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #491 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Object):  #491 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Object and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, Object, 'Object', 1)  #491 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #491 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_48[0]  #491 (line in Coconut source)
                        if not _coconut_match_kwargs:  #491 (line in Coconut source)
                            _coconut_match_check_3 = True  #491 (line in Coconut source)
            if _coconut_match_check_3:  #491 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #491 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #491 (line in Coconut source)
                items = _coconut_match_set_name_items  #491 (line in Coconut source)
                if items:  #491 (line in Coconut source)

                    colon = ":" if indent is None else ": "  #492 (line in Coconut source)
                    inner = margin + " " * ((0 if indent is None else indent))  #493 (line in Coconut source)
                    return _coconut_tail_call_of(_bracketed)("{", "}", indent, margin, [  #494 (line in Coconut source)
                        _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item)  #495 (line in Coconut source)
                        for k, item in items.items()])  #496 (line in Coconut source)
                else:  #491 (line in Coconut source)
                    _coconut_match_check_3 = False  #491 (line in Coconut source)

        if not _coconut_match_check_3:  #498 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #498 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #498 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #498 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #498 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Array):  #498 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Array and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Array, 'Array', 1)  #498 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #498 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_50[0]  #498 (line in Coconut source)
                        if not _coconut_match_kwargs:  #498 (line in Coconut source)
                            _coconut_match_check_3 = True  #498 (line in Coconut source)
            if _coconut_match_check_3:  #498 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #498 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #498 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #498 (line in Coconut source)
                if elems:  #498 (line in Coconut source)

                    return _coconut_tail_call_of(_bracketed)(  #499 (line in Coconut source)
                        "[",  #500 (line in Coconut source)
                        "]",  #501 (line in Coconut source)
                        indent,  #502 (line in Coconut source)
                        margin,  #503 (line in Coconut source)
                        [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #504 (line in Coconut source)
                else:  #498 (line in Coconut source)
                    _coconut_match_check_3 = False  #498 (line in Coconut source)

        if not _coconut_match_check_3:  #506 (line in Coconut source)
            if _coconut_match_args_len == 3:  #506 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #506 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Number):  #506 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Number and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, Number, 'Number', 1)  #506 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #506 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_52[0]  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_3 = True  #506 (line in Coconut source)
            if _coconut_match_check_3:  #506 (line in Coconut source)
                n = _coconut_match_set_name_n  #506 (line in Coconut source)
                if (isinstance)(_plainest(n), Scientific):  #509 (line in Coconut source)

                    return _coconut_tail_call_of(formatScientific)(Generic(), nothing, T.cast(T.Any, n))  #510 (line in Coconut source)
                else:  #509 (line in Coconut source)
                    _coconut_match_check_3 = False  #506 (line in Coconut source)

        if not _coconut_match_check_3:  #511 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("indent" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #511 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #511 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #511 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_53  #511 (line in Coconut source)
                if not _coconut_match_kwargs:  #511 (line in Coconut source)
                    _coconut_match_check_3 = True  #511 (line in Coconut source)
            if _coconut_match_check_3:  #511 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #511 (line in Coconut source)
                v = _coconut_match_set_name_v  #511 (line in Coconut source)

                return _coconut_tail_call_of(_json.dumps)(_plain(v, _dumpable), **_style(indent))  #511 (line in Coconut source)



        if _coconut_match_check_3 is False:  #488 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written', _coconut_match_args, _coconut_match_kwargs)  #488 (line in Coconut source)




def _bracketed(  #514 (line in Coconut source)
    start: str,  #515 (line in Coconut source)
    end: str,  #516 (line in Coconut source)
    indent: _coconut.typing.Optional[int],  #517 (line in Coconut source)
    margin: str,  #518 (line in Coconut source)
    items: T.List[str]  #519 (line in Coconut source)
    ) -> str:  #520 (line in Coconut source)
    _coconut_where_gap_0 = "" if indent is None else margin + " " * indent  #527 (line in Coconut source)


    return (  #521 (line in Coconut source)
        start  #522 (line in Coconut source)
        + f",{_coconut_where_gap_0}".join(["", *items])[1:]  #523 (line in Coconut source)
        + ("" if indent is None else margin)  #524 (line in Coconut source)
        + end)  #525 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #514 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #530 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), None)  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #530 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #539 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #543 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), indent)  #544 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #539 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #550 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #550 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #553 (line in Coconut source)
    __slots__ = ()  #550 (line in Coconut source)
    if TYPE_CHECKING:  #550 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #550 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #550 (line in Coconut source)
    else:  #550 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #550 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #550 (line in Coconut source)
if TYPE_CHECKING:  #554 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #554 (line in Coconut source)
        __match_args__ = ('msg',)  #554 (line in Coconut source)
        def __new__(cls, msg: 'str') -> 'Error[_coconut.typing.Any]':  #554 (line in Coconut source)
            raise _coconut.NotImplementedError()  #554 (line in Coconut source)
        @_coconut.property  #554 (line in Coconut source)
        def msg(self) -> 'str':  #554 (line in Coconut source)
            raise _coconut.NotImplementedError()  #554 (line in Coconut source)
else:  #554 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.NamedTuple("Error", [("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #554 (line in Coconut source)
        __slots__ = ()  #554 (line in Coconut source)
class Error(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Error[_coconut_typevar_A_0], _coconut.union_variant):  #554 (line in Coconut source)
    __slots__ = ()  #554 (line in Coconut source)
    _coconut_is_data = True  #554 (line in Coconut source)
    __match_args__ = ('msg',)  #554 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #554 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #554 (line in Coconut source)
    def __eq__(self, other):  #554 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #554 (line in Coconut source)
    def __hash__(self):  #554 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #554 (line in Coconut source)
    if not TYPE_CHECKING:  #554 (line in Coconut source)
        msg: str  #554 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #554 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #554 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #554 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #554 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #554 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #554 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #554 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #554 (line in Coconut source)
if TYPE_CHECKING:  #555 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #555 (line in Coconut source)
        __match_args__ = ('x',)  #555 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #555 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #555 (line in Coconut source)
        @_coconut.property  #555 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #555 (line in Coconut source)
            raise _coconut.NotImplementedError()  #555 (line in Coconut source)
else:  #555 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.NamedTuple("Success", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #555 (line in Coconut source)
        __slots__ = ()  #555 (line in Coconut source)
class Success(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_A_0], _coconut.union_variant):  #555 (line in Coconut source)
    __slots__ = ()  #555 (line in Coconut source)
    _coconut_is_data = True  #555 (line in Coconut source)
    __match_args__ = ('x',)  #555 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #555 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #555 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #555 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #555 (line in Coconut source)
    def __eq__(self, other):  #555 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #555 (line in Coconut source)
    def __hash__(self):  #555 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #555 (line in Coconut source)
    if not TYPE_CHECKING:  #555 (line in Coconut source)
        x: _coconut_typevar_A_0  #555 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #555 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #555 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #555 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #555 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #555 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #555 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #555 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #555 (line in Coconut source)


if TYPE_CHECKING:  #550 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]]  #550 (line in Coconut source)
else:  #550 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #550 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #550 (line in Coconut source)
    Result = _coconut_union_Result  #550 (line in Coconut source)

@_coconut_tco  #558 (line in Coconut source)
def _type_name(tp: T.Any) -> str:  #558 (line in Coconut source)
    if TYPE_CHECKING:  #559 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #559 (line in Coconut source)
    else:  #559 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #559 (line in Coconut source)
        if _coconut_tail_operand_0:  #559 (line in Coconut source)
            return _coconut_tail_operand_0  #559 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)("typing.", "")  #559 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #558 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #562 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #563 (line in Coconut source)
        f"parsing {tp_name} failed, expected {expected}, but encountered {_value_type_name(v)}")  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #562 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #568 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #569 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #573 (line in Coconut source)


    if (__coconut_none_coalesce_1__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None:  #570 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #570 (line in Coconut source)
            [r.x for r in _coconut_where_items_1])  #571 (line in Coconut source)
    return __coconut_none_coalesce_1__  #570 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #568 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #576 (line in Coconut source)
    # prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #578 (line in Coconut source)
        return _coconut_tail_call_of(Left)(path + _path_sep(result.x))  #578 (line in Coconut source)
    return result  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #576 (line in Coconut source)


def _path_sep(msg: str) -> str:  #581 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #581 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #585 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #590 (line in Coconut source)


    return (_coconut_where_origin_0 is Maybe  #586 (line in Coconut source)
        or _coconut_where_origin_0 is Just  #587 (line in Coconut source)
        or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp)))  #588 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #585 (line in Coconut source)


def _is_value_type(origin: T.Any) -> bool:  #593 (line in Coconut source)
    return origin is Value or (isinstance)(origin, type) and (issubclass)(origin, Value)  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_value_type)  #593 (line in Coconut source)


def _is_array_type(origin: T.Any) -> bool:  #597 (line in Coconut source)
    return origin is tuple or origin in _SEQUENCES or origin in _SETS  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array_type)  #597 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def _parse(tp: T.Any, v: Value) -> Either:  #601 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #602 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_0 = type_parts(tp)  #604 (line in Coconut source)


    return _coconut_tail_call_of(_parse_as)(_coconut_where_origin_1, _coconut_where_args_0, tp, v)  #603 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #601 (line in Coconut source)


if TYPE_CHECKING:  #607 (line in Coconut source)
    @_coconut_tco  #607 (line in Coconut source)
    def _parse_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, v: Value) -> Either:  #607 (line in Coconut source)
        """_parse, given tp's origin and args."""  #607 (line in Coconut source)

        _coconut_case_item_4 = origin  #610 (line in Coconut source)
        if _coconut.bool():  #611 (line in Coconut source)
            _coconut_case_origin_0 = _coconut_sentinel  #610 (line in Coconut source)
            return (Right(v)  #611 (line in Coconut source)
                if (isinstance)(v, _coconut_case_origin_0)  #612 (line in Coconut source)
                else _mismatch(_type_name(_coconut_case_origin_0), _coconut_case_origin_0.__name__, v))  #613 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #615 (line in Coconut source)
        if (defines)(_coconut_case_origin_1, "__parseJSON__"):  #619 (line in Coconut source)
            return method(_coconut_case_origin_1, "__parseJSON__")(v, *args)  #620 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #621 (line in Coconut source)
        if _coconut_case_origin_2 is T.Any or _coconut_case_origin_2 is object:  #621 (line in Coconut source)
            return Right(_plain(v))  #621 (line in Coconut source)
        if _coconut.isinstance(v, Null):  #622 (line in Coconut source)
            _coconut_case_origin_3 = _coconut_sentinel  #622 (line in Coconut source)
            _coconut_case_tp_0 = tp  #622 (line in Coconut source)
            if _coconut_case_origin_3 is type(None) or _coconut_case_tp_0 is None:  #622 (line in Coconut source)
                return Right(None)  #622 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_tp_1 = _coconut_case_v_0 = _coconut_sentinel  #623 (line in Coconut source)
        if _coconut_case_origin_4 is type(None) or _coconut_case_tp_1 is None:  #627 (line in Coconut source)
            return _mismatch("()", "Null", _coconut_case_v_0)  #628 (line in Coconut source)
        _coconut_case_item_5 = origin  #629 (line in Coconut source)
        if _coconut.isinstance(v, Bool) and _coconut.bool():  #629 (line in Coconut source)
            b = v.b  #629 (line in Coconut source)
            return Right(b)  #629 (line in Coconut source)
        _coconut_case_item_6 = origin  #630 (line in Coconut source)
        if _coconut.bool():  #630 (line in Coconut source)
            _coconut_case_v_1 = _coconut_sentinel  #630 (line in Coconut source)
            return _mismatch("Bool", "Bool", _coconut_case_v_1)  #630 (line in Coconut source)
        _coconut_case_item_7 = origin  #631 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #635 (line in Coconut source)
            _coconut_case_n_2 = v.n  #635 (line in Coconut source)
            if (isinstance)(_coconut_case_n_2, Scientific):  #635 (line in Coconut source)
                return _bounded(_coconut_case_n_2).__bind__(_parse_integral)  #636 (line in Coconut source)
        _coconut_case_item_8 = origin  #637 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #637 (line in Coconut source)
            _coconut_case_n_3 = _coconut_sentinel  #637 (line in Coconut source)
            if (isinstance)(_coconut_case_n_3, int) or _coconut_case_n_3.is_integer():  #637 (line in Coconut source)
                return Right(int(_coconut_case_n_3))  #637 (line in Coconut source)
        _coconut_case_item_9 = origin  #638 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #638 (line in Coconut source)
            m = _coconut_sentinel  #638 (line in Coconut source)
            return Left(  #638 (line in Coconut source)
                f"parsing Int failed, unexpected floating number {m}")  #639 (line in Coconut source)
        _coconut_case_item_10 = origin  #641 (line in Coconut source)
        if _coconut.bool():  #641 (line in Coconut source)
            _coconut_case_v_2 = _coconut_sentinel  #641 (line in Coconut source)
            return _mismatch("Int", "Number", _coconut_case_v_2)  #641 (line in Coconut source)
        _coconut_case_item_11 = origin  #642 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #642 (line in Coconut source)
            _coconut_case_f_0 = _coconut_sentinel  #642 (line in Coconut source)
            return Right(float(_coconut_case_f_0))  #642 (line in Coconut source)
        # (as toJSON writes the ones that JSON doesn't have)
        _coconut_case_item_12 = origin  #644 (line in Coconut source)
        if _coconut.isinstance(v, Null) and _coconut.bool():  #644 (line in Coconut source)
            return Right(float("nan"))  #644 (line in Coconut source)
        _coconut_case_item_13 = origin  #645 (line in Coconut source)
        if _coconut.isinstance(v, String) and (v.text == "+inf" or v.text == "-inf") and _coconut.bool():  #645 (line in Coconut source)
            s = _coconut_sentinel  #645 (line in Coconut source)
            return Right(float(s))  #645 (line in Coconut source)
        _coconut_case_item_14 = origin  #646 (line in Coconut source)
        if _coconut.bool():  #646 (line in Coconut source)
            _coconut_case_v_3 = _coconut_sentinel  #646 (line in Coconut source)
            return _mismatch("Double", "Number", _coconut_case_v_3)  #646 (line in Coconut source)
        _coconut_case_item_15 = origin  #647 (line in Coconut source)
        if _coconut.isinstance(v, String) and _coconut.bool():  #647 (line in Coconut source)
            text = v.text  #647 (line in Coconut source)
            return Right(text)  #647 (line in Coconut source)
        _coconut_case_item_16 = origin  #648 (line in Coconut source)
        if _coconut.bool():  #648 (line in Coconut source)
            _coconut_case_v_4 = _coconut_sentinel  #648 (line in Coconut source)
            return _mismatch("Text", "String", _coconut_case_v_4)  #648 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_v_5 = _coconut_sentinel  #649 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_5, int):  #649 (line in Coconut source)
            return _parse_int_type(_coconut_case_origin_5, _coconut_case_v_5)  #649 (line in Coconut source)
        if _coconut.bool():  #650 (line in Coconut source)
            _coconut_case_v_6 = _coconut_sentinel  #650 (line in Coconut source)
            return _parse_union(tp, args, _coconut_case_v_6)  #650 (line in Coconut source)
        if _coconut.isinstance(v, Null):  #651 (line in Coconut source)
            _coconut_case_origin_6 = _coconut_sentinel  #651 (line in Coconut source)
            if _coconut_case_origin_6 is Maybe or _coconut_case_origin_6 is Just:  #651 (line in Coconut source)
                return Right(nothing)  #651 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_v_7 = _coconut_sentinel  #652 (line in Coconut source)
        if _coconut_case_origin_7 is Maybe or _coconut_case_origin_7 is Just:  #656 (line in Coconut source)
            return (fmap)(Just, _parse(args[0] if args else T.Any, _coconut_case_v_7))  #657 (line in Coconut source)
        _coconut_case_item_17 = origin  #660 (line in Coconut source)
        if _coconut.isinstance(v, Object) and _coconut.bool():  #664 (line in Coconut source)
            _coconut_case_items_0 = v.items  #664 (line in Coconut source)
            if len(_coconut_case_items_0) == 1 and ("Left" in _coconut_case_items_0 or "Right" in _coconut_case_items_0):  #664 (line in Coconut source)
                return (_parse_either(args, _coconut_case_items_0))  #666 (line in Coconut source)
        _coconut_case_item_18 = origin  #668 (line in Coconut source)
        if _coconut.bool():  #668 (line in Coconut source)
            return Left(  #668 (line in Coconut source)
                'parsing Either failed, expected an object with a single property "Left" or "Right"')  #669 (line in Coconut source)
        _coconut_case_item_19 = origin  #671 (line in Coconut source)
        if _coconut.isinstance(v, Array) and _coconut.bool():  #675 (line in Coconut source)
            _coconut_case_origin_8 = _coconut_sentinel  #671 (line in Coconut source)
            _coconut_case_elems_0 = v.elems  #676 (line in Coconut source)
            return _parse_array(tp, _coconut_case_origin_8, args, _coconut_case_elems_0)  #676 (line in Coconut source)
        _coconut_case_item_20 = origin  #677 (line in Coconut source)
        if _coconut.bool():  #677 (line in Coconut source)
            _coconut_case_origin_9 = _coconut_case_v_8 = _coconut_sentinel  #677 (line in Coconut source)
            return _mismatch(_type_name(tp), "Array", _coconut_case_v_8)  #677 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #682 (line in Coconut source)
            _coconut_case_origin_10 = _coconut_case_items_1 = _coconut_sentinel  #678 (line in Coconut source)
            if _coconut_case_origin_10 in _MAPPINGS:  #682 (line in Coconut source)
                return _parse_mapping(args, _coconut_case_items_1)  #683 (line in Coconut source)
        # (keys that aren't text are written as an Array of pairs)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #685 (line in Coconut source)
        _coconut_case_item_21 = args  #685 (line in Coconut source)
        if _coconut.isinstance(v, Array) and _coconut.bool():  #689 (line in Coconut source)
            _coconut_case_origin_11 = _coconut_sentinel  #685 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #685 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 2  #685 (line in Coconut source)
            key_tp = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #685 (line in Coconut source)
            value_tp = _coconut_case_item_21[1]  # pyright: ignore[reportGeneralTypeIssues]  #685 (line in Coconut source)
            _coconut_case_elems_1 = v.elems  #689 (line in Coconut source)
            if _coconut_case_origin_11 in _MAPPINGS and key_tp not in (str, int):  #689 (line in Coconut source)
                return (fmap)(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(_coconut_case_elems_1)))  #691 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_case_v_9 = _coconut_sentinel  #692 (line in Coconut source)
        _coconut_case_tp_2 = tp  #692 (line in Coconut source)
        if _coconut_case_origin_12 in _MAPPINGS:  #696 (line in Coconut source)
            return _mismatch(_type_name(_coconut_case_tp_2), "Object", _coconut_case_v_9)  #697 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_case_args_0 = _coconut_case_v_10 = _coconut_sentinel  #698 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_13, Wrapper):  #702 (line in Coconut source)
            return (fmap)(_coconut_case_origin_13, _parse(_wrapped(_coconut_case_origin_13, _coconut_case_args_0), _coconut_case_v_10))  #703 (line in Coconut source)
        _coconut_case_v_11 = _coconut_sentinel  #704 (line in Coconut source)
        _coconut_case_tp_3 = tp  #704 (line in Coconut source)
        if _is_data(_coconut_case_tp_3):  #704 (line in Coconut source)
            return genericParseJSON(defaultOptions, _coconut_case_tp_3, _coconut_case_v_11)  #704 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_sentinel  #705 (line in Coconut source)
        raise TypeError("no FromJSON instance for " + _type_name(_coconut_case_tp_4))  #706 (line in Coconut source)


else:  #607 (line in Coconut source)
    @_coconut_tco  #607 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, v', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "v": 'Value', "return": 'Either'})  #607 (line in Coconut source)
    def _parse_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #607 (line in Coconut source)
        """_parse, given tp's origin and args."""  #607 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #607 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #607 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #607 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #607 (line in Coconut source)
        if not _coconut_match_check_4:  #610 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #610 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #610 (line in Coconut source)
                if (_is_value_type)(_coconut_match_args[0]):  #610 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #610 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #610 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_54  #610 (line in Coconut source)
                    if not _coconut_match_kwargs:  #610 (line in Coconut source)
                        _coconut_match_check_4 = True  #610 (line in Coconut source)
            if _coconut_match_check_4:  #610 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #610 (line in Coconut source)
                v = _coconut_match_set_name_v  #610 (line in Coconut source)

                if (isinstance)(v, origin):  #612 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(v)  #611 (line in Coconut source)
                return _coconut_tail_call_of(_mismatch)(_type_name(origin), origin.__name__, v)  #613 (line in Coconut source)

        if not _coconut_match_check_4:  #615 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #615 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #615 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #615 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #615 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #615 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_55  #615 (line in Coconut source)
                if not _coconut_match_kwargs:  #615 (line in Coconut source)
                    _coconut_match_check_4 = True  #615 (line in Coconut source)
            if _coconut_match_check_4:  #615 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #615 (line in Coconut source)
                args = _coconut_match_set_name_args  #615 (line in Coconut source)
                v = _coconut_match_set_name_v  #615 (line in Coconut source)
                if (defines)(origin, "__parseJSON__"):  #619 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseJSON__"))(v, *args)  #620 (line in Coconut source)
                else:  #619 (line in Coconut source)
                    _coconut_match_check_4 = False  #615 (line in Coconut source)

        if not _coconut_match_check_4:  #621 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #621 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #621 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #621 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #621 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_56  #621 (line in Coconut source)
                if not _coconut_match_kwargs:  #621 (line in Coconut source)
                    _coconut_match_check_4 = True  #621 (line in Coconut source)
            if _coconut_match_check_4:  #621 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #621 (line in Coconut source)
                v = _coconut_match_set_name_v  #621 (line in Coconut source)
                if origin is T.Any or origin is object:  #621 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_plain(v))  #621 (line in Coconut source)
                else:  #621 (line in Coconut source)
                    _coconut_match_check_4 = False  #621 (line in Coconut source)

        if not _coconut_match_check_4:  #622 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #622 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #622 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #622 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #622 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[3]  #622 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Null):  #622 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Null and _coconut.len(_coconut_match_temp_57) == 0 else _coconut_match_data_fields(_coconut_match_temp_57, Null, 'Null', 0)  #622 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #622 (line in Coconut source)
                        if not _coconut_match_kwargs:  #622 (line in Coconut source)
                            _coconut_match_check_4 = True  #622 (line in Coconut source)
            if _coconut_match_check_4:  #622 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #622 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #622 (line in Coconut source)
                if origin is type(None) or tp is None:  #622 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #622 (line in Coconut source)
                else:  #622 (line in Coconut source)
                    _coconut_match_check_4 = False  #622 (line in Coconut source)

        if not _coconut_match_check_4:  #623 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #623 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #623 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #623 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #623 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #623 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_59  #623 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_60  #623 (line in Coconut source)
                if not _coconut_match_kwargs:  #623 (line in Coconut source)
                    _coconut_match_check_4 = True  #623 (line in Coconut source)
            if _coconut_match_check_4:  #623 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #623 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #623 (line in Coconut source)
                v = _coconut_match_set_name_v  #623 (line in Coconut source)
                if origin is type(None) or tp is None:  #627 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("()", "Null", v)  #628 (line in Coconut source)
                else:  #627 (line in Coconut source)
                    _coconut_match_check_4 = False  #623 (line in Coconut source)

        if not _coconut_match_check_4:  #629 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #629 (line in Coconut source)
            if _coconut_match_args_len == 4:  #629 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #629 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[3]  #629 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, Bool):  #629 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is Bool and _coconut.len(_coconut_match_temp_61) == 1 else _coconut_match_data_fields(_coconut_match_temp_61, Bool, 'Bool', 1)  #629 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #629 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_62[0]  #629 (line in Coconut source)
                            if not _coconut_match_kwargs:  #629 (line in Coconut source)
                                _coconut_match_check_4 = True  #629 (line in Coconut source)
            if _coconut_match_check_4:  #629 (line in Coconut source)
                b = _coconut_match_set_name_b  #629 (line in Coconut source)

                return _coconut_tail_call_of(Right)(b)  #629 (line in Coconut source)

        if not _coconut_match_check_4:  #630 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #630 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #630 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #630 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #630 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_63  #630 (line in Coconut source)
                    if not _coconut_match_kwargs:  #630 (line in Coconut source)
                        _coconut_match_check_4 = True  #630 (line in Coconut source)
            if _coconut_match_check_4:  #630 (line in Coconut source)
                v = _coconut_match_set_name_v  #630 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Bool", "Bool", v)  #630 (line in Coconut source)

        if not _coconut_match_check_4:  #631 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #631 (line in Coconut source)
            if _coconut_match_args_len == 4:  #631 (line in Coconut source)
                if _coconut_match_args[0] == int:  #631 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3]  #631 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Number):  #631 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Number and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, Number, 'Number', 1)  #631 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #631 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_65[0]  #631 (line in Coconut source)
                            if not _coconut_match_kwargs:  #631 (line in Coconut source)
                                _coconut_match_check_4 = True  #631 (line in Coconut source)
            if _coconut_match_check_4:  #631 (line in Coconut source)
                n = _coconut_match_set_name_n  #631 (line in Coconut source)
                if (isinstance)(n, Scientific):  #635 (line in Coconut source)

                    return _coconut_tail_call_of(_bounded(n).__bind__)(_parse_integral)  #636 (line in Coconut source)
                else:  #635 (line in Coconut source)
                    _coconut_match_check_4 = False  #631 (line in Coconut source)

        if not _coconut_match_check_4:  #637 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #637 (line in Coconut source)
            if _coconut_match_args_len == 4:  #637 (line in Coconut source)
                if _coconut_match_args[0] == int:  #637 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[3]  #637 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, Number):  #637 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Number and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, Number, 'Number', 1)  #637 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #637 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_67[0]  #637 (line in Coconut source)
                            if not _coconut_match_kwargs:  #637 (line in Coconut source)
                                _coconut_match_check_4 = True  #637 (line in Coconut source)
            if _coconut_match_check_4:  #637 (line in Coconut source)
                n = _coconut_match_set_name_n  #637 (line in Coconut source)
                if (isinstance)(n, int) or n.is_integer():  #637 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(int(n))  #637 (line in Coconut source)
                else:  #637 (line in Coconut source)
                    _coconut_match_check_4 = False  #637 (line in Coconut source)

        if not _coconut_match_check_4:  #638 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #638 (line in Coconut source)
            if _coconut_match_args_len == 4:  #638 (line in Coconut source)
                if _coconut_match_args[0] == int:  #638 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[3]  #638 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, Number):  #638 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is Number and _coconut.len(_coconut_match_temp_68) == 1 else _coconut_match_data_fields(_coconut_match_temp_68, Number, 'Number', 1)  #638 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #638 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_69[0]  #638 (line in Coconut source)
                            if not _coconut_match_kwargs:  #638 (line in Coconut source)
                                _coconut_match_check_4 = True  #638 (line in Coconut source)
            if _coconut_match_check_4:  #638 (line in Coconut source)
                m = _coconut_match_set_name_m  #638 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #638 (line in Coconut source)
                    f"parsing Int failed, unexpected floating number {m}")  #639 (line in Coconut source)

        if not _coconut_match_check_4:  #641 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #641 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #641 (line in Coconut source)
                if _coconut_match_args[0] == int:  #641 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #641 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_70  #641 (line in Coconut source)
                    if not _coconut_match_kwargs:  #641 (line in Coconut source)
                        _coconut_match_check_4 = True  #641 (line in Coconut source)
            if _coconut_match_check_4:  #641 (line in Coconut source)
                v = _coconut_match_set_name_v  #641 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Int", "Number", v)  #641 (line in Coconut source)

        if not _coconut_match_check_4:  #642 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #642 (line in Coconut source)
            if _coconut_match_args_len == 4:  #642 (line in Coconut source)
                if _coconut_match_args[0] == float:  #642 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3]  #642 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Number):  #642 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Number and _coconut.len(_coconut_match_temp_71) == 1 else _coconut_match_data_fields(_coconut_match_temp_71, Number, 'Number', 1)  #642 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #642 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_72[0]  #642 (line in Coconut source)
                            if not _coconut_match_kwargs:  #642 (line in Coconut source)
                                _coconut_match_check_4 = True  #642 (line in Coconut source)
            if _coconut_match_check_4:  #642 (line in Coconut source)
                f = _coconut_match_set_name_f  #642 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(f))  #642 (line in Coconut source)


        if not _coconut_match_check_4:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #644 (line in Coconut source)
            if _coconut_match_args_len == 4:  #644 (line in Coconut source)
                if _coconut_match_args[0] == float:  #644 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[3]  #644 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Null):  #644 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Null and _coconut.len(_coconut_match_temp_73) == 0 else _coconut_match_data_fields(_coconut_match_temp_73, Null, 'Null', 0)  #644 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #644 (line in Coconut source)
                            if not _coconut_match_kwargs:  #644 (line in Coconut source)
                                _coconut_match_check_4 = True  #644 (line in Coconut source)
            if _coconut_match_check_4:  #644 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float("nan"))  #644 (line in Coconut source)

        if not _coconut_match_check_4:  #645 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #645 (line in Coconut source)
            if _coconut_match_args_len == 4:  #645 (line in Coconut source)
                if _coconut_match_args[0] == float:  #645 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[3]  #645 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_75, String):  #645 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is String and _coconut.len(_coconut_match_temp_75) == 1 else _coconut_match_data_fields(_coconut_match_temp_75, String, 'String', 1)  #645 (line in Coconut source)
                        if _coconut_match_temp_76 is not None:  #645 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_76[0]  #645 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut_match_temp_76[0]  #645 (line in Coconut source)
                            if not _coconut_match_kwargs:  #645 (line in Coconut source)
                                _coconut_match_check_4 = True  #645 (line in Coconut source)
            if _coconut_match_check_4:  #645 (line in Coconut source)
                _coconut_match_check_4 = False  #645 (line in Coconut source)
                if not _coconut_match_check_4:  #645 (line in Coconut source)
                    if _coconut_match_temp_77 == "+inf":  #645 (line in Coconut source)
                        _coconut_match_check_4 = True  #645 (line in Coconut source)

                if not _coconut_match_check_4:  #645 (line in Coconut source)
                    if _coconut_match_temp_77 == "-inf":  #645 (line in Coconut source)
                        _coconut_match_check_4 = True  #645 (line in Coconut source)

            if _coconut_match_check_4:  #645 (line in Coconut source)
                s = _coconut_match_set_name_s  #645 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(s))  #645 (line in Coconut source)

        if not _coconut_match_check_4:  #646 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #646 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #646 (line in Coconut source)
                if _coconut_match_args[0] == float:  #646 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #646 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_78  #646 (line in Coconut source)
                    if not _coconut_match_kwargs:  #646 (line in Coconut source)
                        _coconut_match_check_4 = True  #646 (line in Coconut source)
            if _coconut_match_check_4:  #646 (line in Coconut source)
                v = _coconut_match_set_name_v  #646 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #646 (line in Coconut source)

        if not _coconut_match_check_4:  #647 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #647 (line in Coconut source)
            if _coconut_match_args_len == 4:  #647 (line in Coconut source)
                if _coconut_match_args[0] == str:  #647 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[3]  #647 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_79, String):  #647 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is String and _coconut.len(_coconut_match_temp_79) == 1 else _coconut_match_data_fields(_coconut_match_temp_79, String, 'String', 1)  #647 (line in Coconut source)
                        if _coconut_match_temp_80 is not None:  #647 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_80[0]  #647 (line in Coconut source)
                            if not _coconut_match_kwargs:  #647 (line in Coconut source)
                                _coconut_match_check_4 = True  #647 (line in Coconut source)
            if _coconut_match_check_4:  #647 (line in Coconut source)
                text = _coconut_match_set_name_text  #647 (line in Coconut source)

                return _coconut_tail_call_of(Right)(text)  #647 (line in Coconut source)

        if not _coconut_match_check_4:  #648 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #648 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #648 (line in Coconut source)
                if _coconut_match_args[0] == str:  #648 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #648 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_81  #648 (line in Coconut source)
                    if not _coconut_match_kwargs:  #648 (line in Coconut source)
                        _coconut_match_check_4 = True  #648 (line in Coconut source)
            if _coconut_match_check_4:  #648 (line in Coconut source)
                v = _coconut_match_set_name_v  #648 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #648 (line in Coconut source)

        if not _coconut_match_check_4:  #649 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #649 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #649 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #649 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #649 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_82  #649 (line in Coconut source)
                if not _coconut_match_kwargs:  #649 (line in Coconut source)
                    _coconut_match_check_4 = True  #649 (line in Coconut source)
            if _coconut_match_check_4:  #649 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #649 (line in Coconut source)
                v = _coconut_match_set_name_v  #649 (line in Coconut source)
                if (_is_subclass)(origin, int):  #649 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_int_type)(origin, v)  #649 (line in Coconut source)
                else:  #649 (line in Coconut source)
                    _coconut_match_check_4 = False  #649 (line in Coconut source)

        if not _coconut_match_check_4:  #650 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #650 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #650 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #650 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #650 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #650 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #650 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_83  #650 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_84  #650 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_85  #650 (line in Coconut source)
                    if not _coconut_match_kwargs:  #650 (line in Coconut source)
                        _coconut_match_check_4 = True  #650 (line in Coconut source)
            if _coconut_match_check_4:  #650 (line in Coconut source)
                args = _coconut_match_set_name_args  #650 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #650 (line in Coconut source)
                v = _coconut_match_set_name_v  #650 (line in Coconut source)

                return _coconut_tail_call_of(_parse_union)(tp, args, v)  #650 (line in Coconut source)

        if not _coconut_match_check_4:  #651 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #651 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #651 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #651 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[3]  #651 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, Null):  #651 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_temp_86 if _coconut_type(_coconut_match_temp_86) is Null and _coconut.len(_coconut_match_temp_86) == 0 else _coconut_match_data_fields(_coconut_match_temp_86, Null, 'Null', 0)  #651 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #651 (line in Coconut source)
                        if not _coconut_match_kwargs:  #651 (line in Coconut source)
                            _coconut_match_check_4 = True  #651 (line in Coconut source)
            if _coconut_match_check_4:  #651 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #651 (line in Coconut source)
                if origin is Maybe or origin is Just:  #651 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #651 (line in Coconut source)
                else:  #651 (line in Coconut source)
                    _coconut_match_check_4 = False  #651 (line in Coconut source)

        if not _coconut_match_check_4:  #652 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #652 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #652 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #652 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #652 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #652 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_88  #652 (line in Coconut source)
                if not _coconut_match_kwargs:  #652 (line in Coconut source)
                    _coconut_match_check_4 = True  #652 (line in Coconut source)
            if _coconut_match_check_4:  #652 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #652 (line in Coconut source)
                args = _coconut_match_set_name_args  #652 (line in Coconut source)
                v = _coconut_match_set_name_v  #652 (line in Coconut source)
                if origin is Maybe or origin is Just:  #656 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Just, _parse(args[0] if args else T.Any, v))  #657 (line in Coconut source)
                else:  #656 (line in Coconut source)
                    _coconut_match_check_4 = False  #652 (line in Coconut source)

        if not _coconut_match_check_4:  #660 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #660 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #660 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #660 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #660 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[3]  #660 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_89, Object):  #660 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_89 if _coconut_type(_coconut_match_temp_89) is Object and _coconut.len(_coconut_match_temp_89) == 1 else _coconut_match_data_fields(_coconut_match_temp_89, Object, 'Object', 1)  #660 (line in Coconut source)
                        if _coconut_match_temp_90 is not None:  #660 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_90[0]  #660 (line in Coconut source)
                            if not _coconut_match_kwargs:  #660 (line in Coconut source)
                                _coconut_match_check_4 = True  #660 (line in Coconut source)
            if _coconut_match_check_4:  #660 (line in Coconut source)
                args = _coconut_match_set_name_args  #660 (line in Coconut source)
                items = _coconut_match_set_name_items  #660 (line in Coconut source)
                if len(items) == 1 and ("Left" in items or "Right" in items):  #664 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_either)(args, items)  #666 (line in Coconut source)
                else:  #664 (line in Coconut source)
                    _coconut_match_check_4 = False  #660 (line in Coconut source)

        if not _coconut_match_check_4:  #668 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #668 (line in Coconut source)
            if _coconut_match_args_len == 4:  #668 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #668 (line in Coconut source)
                    if not _coconut_match_kwargs:  #668 (line in Coconut source)
                        _coconut_match_check_4 = True  #668 (line in Coconut source)
            if _coconut_match_check_4:  #668 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #668 (line in Coconut source)
                    'parsing Either failed, expected an object with a single property "Left" or "Right"')  #669 (line in Coconut source)

        if not _coconut_match_check_4:  #671 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #671 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #671 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #671 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #671 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #671 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[2]  #671 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[3]  #671 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_91, Array):  #671 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut_match_temp_91 if _coconut_type(_coconut_match_temp_91) is Array and _coconut.len(_coconut_match_temp_91) == 1 else _coconut_match_data_fields(_coconut_match_temp_91, Array, 'Array', 1)  #671 (line in Coconut source)
                        if _coconut_match_temp_92 is not None:  #671 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_92[0]  #671 (line in Coconut source)
                            if not _coconut_match_kwargs:  #671 (line in Coconut source)
                                _coconut_match_check_4 = True  #671 (line in Coconut source)
            if _coconut_match_check_4:  #671 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #671 (line in Coconut source)
                args = _coconut_match_set_name_args  #671 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #671 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #671 (line in Coconut source)

                return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #676 (line in Coconut source)

        if not _coconut_match_check_4:  #677 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #677 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #677 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #677 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #677 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #677 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #677 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_93  #677 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_94  #677 (line in Coconut source)
                    if not _coconut_match_kwargs:  #677 (line in Coconut source)
                        _coconut_match_check_4 = True  #677 (line in Coconut source)
            if _coconut_match_check_4:  #677 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #677 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #677 (line in Coconut source)
                v = _coconut_match_set_name_v  #677 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #677 (line in Coconut source)

        if not _coconut_match_check_4:  #678 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #678 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #678 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #678 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #678 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[3]  #678 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Object):  #678 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_temp_95 if _coconut_type(_coconut_match_temp_95) is Object and _coconut.len(_coconut_match_temp_95) == 1 else _coconut_match_data_fields(_coconut_match_temp_95, Object, 'Object', 1)  #678 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #678 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_96[0]  #678 (line in Coconut source)
                        if not _coconut_match_kwargs:  #678 (line in Coconut source)
                            _coconut_match_check_4 = True  #678 (line in Coconut source)
            if _coconut_match_check_4:  #678 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #678 (line in Coconut source)
                args = _coconut_match_set_name_args  #678 (line in Coconut source)
                items = _coconut_match_set_name_items  #678 (line in Coconut source)
                if origin in _MAPPINGS:  #682 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #683 (line in Coconut source)

                else:  #682 (line in Coconut source)
                    _coconut_match_check_4 = False  #678 (line in Coconut source)

        if not _coconut_match_check_4:  #685 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #685 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #685 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #685 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1]  #685 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[3]  #685 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list) or _coconut.isinstance(_coconut_match_temp_97, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_97) == 2) and (  #685 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_98, Array)):  #688 (line in Coconut source)
                    _coconut_match_set_name_key_tp = _coconut_match_temp_97[0]  #685 (line in Coconut source)
                    _coconut_match_set_name_value_tp = _coconut_match_temp_97[1]  #685 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is Array and _coconut.len(_coconut_match_temp_98) == 1 else _coconut_match_data_fields(_coconut_match_temp_98, Array, 'Array', 1)  #685 (line in Coconut source)
                    if _coconut_match_temp_99 is not None:  #685 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_99[0]  #685 (line in Coconut source)
                        if not _coconut_match_kwargs:  #685 (line in Coconut source)
                            _coconut_match_check_4 = True  #685 (line in Coconut source)
            if _coconut_match_check_4:  #685 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #685 (line in Coconut source)
                key_tp = _coconut_match_set_name_key_tp  #685 (line in Coconut source)
                value_tp = _coconut_match_set_name_value_tp  #685 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #685 (line in Coconut source)
                if origin in _MAPPINGS and key_tp not in (str, int):  #689 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_97, _coconut.str_like_types)):  #685 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (key_tp, value_tp), _, Array(elems) if origin in _MAPPINGS and key_tp not in (str, int))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #685 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(elems)))  #691 (line in Coconut source)
                else:  #689 (line in Coconut source)
                    _coconut_match_check_4 = False  #685 (line in Coconut source)

        if not _coconut_match_check_4:  #692 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #692 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #692 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #692 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #692 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #692 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_100  #692 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_101  #692 (line in Coconut source)
                if not _coconut_match_kwargs:  #692 (line in Coconut source)
                    _coconut_match_check_4 = True  #692 (line in Coconut source)
            if _coconut_match_check_4:  #692 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #692 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #692 (line in Coconut source)
                v = _coconut_match_set_name_v  #692 (line in Coconut source)
                if origin in _MAPPINGS:  #696 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #697 (line in Coconut source)
                else:  #696 (line in Coconut source)
                    _coconut_match_check_4 = False  #692 (line in Coconut source)

        if not _coconut_match_check_4:  #698 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #698 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #698 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #698 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #698 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #698 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_102  #698 (line in Coconut source)
                if not _coconut_match_kwargs:  #698 (line in Coconut source)
                    _coconut_match_check_4 = True  #698 (line in Coconut source)
            if _coconut_match_check_4:  #698 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #698 (line in Coconut source)
                args = _coconut_match_set_name_args  #698 (line in Coconut source)
                v = _coconut_match_set_name_v  #698 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #702 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin, _parse(_wrapped(origin, args), v))  #703 (line in Coconut source)
                else:  #702 (line in Coconut source)
                    _coconut_match_check_4 = False  #698 (line in Coconut source)

        if not _coconut_match_check_4:  #704 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #704 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #704 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #704 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #704 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_103  #704 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_104  #704 (line in Coconut source)
                if not _coconut_match_kwargs:  #704 (line in Coconut source)
                    _coconut_match_check_4 = True  #704 (line in Coconut source)
            if _coconut_match_check_4:  #704 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #704 (line in Coconut source)
                v = _coconut_match_set_name_v  #704 (line in Coconut source)
                if _is_data(tp):  #704 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseJSON)(defaultOptions, tp, v)  #704 (line in Coconut source)
                else:  #704 (line in Coconut source)
                    _coconut_match_check_4 = False  #704 (line in Coconut source)

        if not _coconut_match_check_4:  #705 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #705 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #705 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #705 (line in Coconut source)
                if not _coconut_match_kwargs:  #705 (line in Coconut source)
                    _coconut_match_check_4 = True  #705 (line in Coconut source)
            if _coconut_match_check_4:  #705 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #705 (line in Coconut source)

                raise TypeError("no FromJSON instance for " + _type_name(tp))  #706 (line in Coconut source)



        if _coconut_match_check_4 is False:  #607 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as', _coconut_match_args, _coconut_match_kwargs)  #607 (line in Coconut source)




def _is_subclass(origin: T.Any, cls: type) -> bool:  #709 (line in Coconut source)
    return ((isinstance)(origin, type) and (issubclass)(origin, cls))  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #709 (line in Coconut source)


def _wrapped(newtype: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #714 (line in Coconut source)
    """The type that a newtype wraps."""  #715 (line in Coconut source)
    return (  #716 (line in Coconut source)
        (next)(  #719 (line in Coconut source)
        (iter)(  #718 (line in Coconut source)
        field_types(newtype, args).values())))  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #714 (line in Coconut source)


def _is_data(tp: T.Any) -> bool:  #723 (line in Coconut source)
    """Whether tp is a data type or a union."""  #724 (line in Coconut source)
    _coconut_where_origin_2 = type_parts(tp)[0]  #728 (line in Coconut source)


    return (  #725 (line in Coconut source)
        (hasattr)(_coconut_where_origin_2, "_fields") or (isinstance)(_coconut_where_origin_2, type) and bool(_cases(_coconut_where_origin_2)))  #726 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #723 (line in Coconut source)


if TYPE_CHECKING:  #731 (line in Coconut source)
    @_coconut_tco  #731 (line in Coconut source)
    def _bounded(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _coconut.typing.Union[int, float, Scientific]]:  #731 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #731 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #734 (line in Coconut source)
        if _coconut.isinstance(n, Scientific):  #734 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Scientific)(n))[1]  #734 (line in Coconut source)
            if abs(e) > 1024:  #734 (line in Coconut source)
                return Left(  #734 (line in Coconut source)
                    f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #735 (line in Coconut source)
        return Right(n)  #737 (line in Coconut source)


else:  #731 (line in Coconut source)
    @_coconut_tco  #731 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _coconut.typing.Union[int, float, Scientific]]'})  #731 (line in Coconut source)
    def _bounded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #731 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #731 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #731 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #731 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #731 (line in Coconut source)
        if not _coconut_match_check_5:  #734 (line in Coconut source)
            if _coconut_match_args_len == 1:  #734 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0]  #734 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_105, Scientific):  #734 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_fields(_coconut_match_temp_105, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #734 (line in Coconut source)
                    if _coconut_match_temp_106 is not None:  #734 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_106[1]  #734 (line in Coconut source)
                        if not _coconut_match_kwargs:  #734 (line in Coconut source)
                            _coconut_match_check_5 = True  #734 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_106 is None:  #734 (line in Coconut source)
                        _coconut_match_check_5 = None  #734 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_105, Scientific, 'Scientific', 2, ())  #734 (line in Coconut source)
            if _coconut_match_check_5:  #734 (line in Coconut source)
                e = _coconut_match_set_name_e  #734 (line in Coconut source)
                if abs(e) > 1024:  #734 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #734 (line in Coconut source)
                        f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #735 (line in Coconut source)
                else:  #734 (line in Coconut source)
                    _coconut_match_check_5 = False  #734 (line in Coconut source)

        if not _coconut_match_check_5:  #737 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #737 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #737 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_107  #737 (line in Coconut source)
                if not _coconut_match_kwargs:  #737 (line in Coconut source)
                    _coconut_match_check_5 = True  #737 (line in Coconut source)
            if _coconut_match_check_5:  #737 (line in Coconut source)
                n = _coconut_match_set_name_n  #737 (line in Coconut source)

                return _coconut_tail_call_of(Right)(n)  #737 (line in Coconut source)



        if not _coconut_match_check_5:  #731 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_2)  #731 (line in Coconut source)




@_coconut_tco  #740 (line in Coconut source)
def _parse_integral(n: T.Any) -> Either:  #740 (line in Coconut source)
    if isInteger(n):  #742 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(n))  #741 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"parsing Int failed, unexpected floating number {n}")  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_integral)  #740 (line in Coconut source)


if TYPE_CHECKING:  #747 (line in Coconut source)
    @_coconut_tco  #747 (line in Coconut source)
    def _exact(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _Fraction]:  #747 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #747 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(Scientific, _coconut.typing.cast(Scientific, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #750 (line in Coconut source)
        if _coconut.is_instance(n, _coconut_case_instance_6):  #750 (line in Coconut source)
            _coconut_case_n_4 = n  #750 (line in Coconut source)
            return (fmap)(_Fraction, _bounded(_coconut_case_n_4))  #750 (line in Coconut source)
        return Right(_Fraction(str(n)))  #751 (line in Coconut source)


else:  #747 (line in Coconut source)
    @_coconut_tco  #747 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _Fraction]'})  #747 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #747 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #747 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #747 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #747 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #747 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #747 (line in Coconut source)
        if not _coconut_match_check_6:  #750 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #750 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #750 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #750 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_108, Scientific):  #750 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_108  #750 (line in Coconut source)
                    if not _coconut_match_kwargs:  #750 (line in Coconut source)
                        _coconut_match_check_6 = True  #750 (line in Coconut source)
            if _coconut_match_check_6:  #750 (line in Coconut source)
                n = _coconut_match_set_name_n  #750 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_Fraction, _bounded(n))  #750 (line in Coconut source)

        if not _coconut_match_check_6:  #751 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #751 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #751 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #751 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_109  #751 (line in Coconut source)
                if not _coconut_match_kwargs:  #751 (line in Coconut source)
                    _coconut_match_check_6 = True  #751 (line in Coconut source)
            if _coconut_match_check_6:  #751 (line in Coconut source)
                n = _coconut_match_set_name_n  #751 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(str(n)))  #751 (line in Coconut source)



        if _coconut_match_check_6 is False:  #747 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact', _coconut_match_args, _coconut_match_kwargs)  #747 (line in Coconut source)




@_coconut_tco  #754 (line in Coconut source)
def _parse_int_type(tp: T.Any, v: Value) -> Either:  #754 (line in Coconut source)
    """Natural, or one of the sized integers of Data.Int and Data.Word."""  #755 (line in Coconut source)
    return _coconut_tail_call_of(_parse(int, v).__bind__)(lambda n:  #756 (line in Coconut source)
        (lambda x: (  #757 (line in Coconut source)
            Right(x) if x is not None and int(x) == n  #758 (line in Coconut source)
            else Left(f"parsing {tp.__name__} failed, value is out of range: {n}")))(  #759 (line in Coconut source)
        (safe_call(tp, n)).result_or(None)))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_int_type)  #754 (line in Coconut source)


@_coconut_tco  #764 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #764 (line in Coconut source)
    """The first type that v can be, or else the error of the one that got the furthest into it."""  #765 (line in Coconut source)
    _coconut_where_results_0 = reiterable((_parse(a, v) for a in args))  #771 (line in Coconut source)


    if (__coconut_none_coalesce_2__ := next((r for r in _coconut_where_results_0 if (isinstance)(r, Right)), None)) is None:  #766 (line in Coconut source)
        return _coconut_tail_call_of(Left)(max(  #766 (line in Coconut source)
            (r.x for r in _coconut_where_results_0 if r.x.startswith((".", "["))),  #767 (line in Coconut source)
            key=lambda msg: len(_split_path(msg)[0]),  #768 (line in Coconut source)
            default=f"parsing {_type_name(tp)} failed, no alternative matched {_value_type_name(v)}"))  #769 (line in Coconut source)
    return __coconut_none_coalesce_2__  #766 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #764 (line in Coconut source)


@_coconut_tco  #774 (line in Coconut source)
def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #774 (line in Coconut source)
    if "Left" in items:  #776 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"])))  #775 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Right,  #779 (line in Coconut source)
        _at(  #777 (line in Coconut source)
            '.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"])))  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #774 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #783 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #784 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping, frozendict)  #785 (line in Coconut source)


if TYPE_CHECKING:  #788 (line in Coconut source)
    @_coconut_tco  #788 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #788 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #788 (line in Coconut source)

        _coconut_case_item_22 = origin  #797 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #797 (line in Coconut source)
        _coconut_case_item_23 = args  #797 (line in Coconut source)
        if _coconut.bool():  #797 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, _coconut.abc.Sequence)  #797 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_23) == 2  #797 (line in Coconut source)
            _coconut_case_item_24 = _coconut_case_item_23[1]  # pyright: ignore[reportGeneralTypeIssues]  #797 (line in Coconut source)
            elem_tp = _coconut_case_item_23[0]  # pyright: ignore[reportGeneralTypeIssues]  #797 (line in Coconut source)
            return ((fmap)(tuple, _parse_elems([elem_tp,] * len(elems), elems)))  #798 (line in Coconut source)
        _coconut_case_item_25 = origin  #800 (line in Coconut source)
        if _coconut.bool():  #800 (line in Coconut source)
            if args and len(args) != len(elems):  #800 (line in Coconut source)
                return Left(  #800 (line in Coconut source)
                    f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #801 (line in Coconut source)
        _coconut_case_item_26 = origin  #803 (line in Coconut source)
        if _coconut.bool():  #804 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #803 (line in Coconut source)
            return ((fmap)(tuple, _parse_elems(list(_coconut_case_args_1) or [T.Any,] * len(elems), elems)))  #804 (line in Coconut source)
        return (fmap)(  #806 (line in Coconut source)
            origin  #812 (line in Coconut source)
            if origin in (list, frozenset, set)  #813 (line in Coconut source)
            else list  #814 (line in Coconut source)
            if origin in _SEQUENCES  #815 (line in Coconut source)
            else frozenset,  #816 (line in Coconut source)
            _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #811 (line in Coconut source)


else:  #788 (line in Coconut source)
    @_coconut_tco  #788 (line in Coconut source)
    @_coconut_match_params('1 tp, origin, args, elems', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "elems": 'T.Tuple[Value, ...]', "return": 'Either'})  #788 (line in Coconut source)
    def _parse_array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #788 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #788 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #788 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #788 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #788 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #788 (line in Coconut source)
        # a homogeneous tuple, T.Tuple[A, ...]
        if not _coconut_match_check_7:  #797 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #797 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #797 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #797 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_args[2]  #797 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #797 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list) or _coconut.isinstance(_coconut_match_temp_110, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_110) == 2) and (_coconut_match_temp_110[1] == Ellipsis):  #797 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_110[0]  #797 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_111  #797 (line in Coconut source)
                        if not _coconut_match_kwargs:  #797 (line in Coconut source)
                            _coconut_match_check_7 = True  #797 (line in Coconut source)
            if _coconut_match_check_7:  #797 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #797 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #797 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_110, _coconut.str_like_types)):  #797 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ==tuple, (elem_tp, ==Ellipsis), elems)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #797 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #798 (line in Coconut source)

        if not _coconut_match_check_7:  #800 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #800 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #800 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #800 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #800 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #800 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_112  #800 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_113  #800 (line in Coconut source)
                    if not _coconut_match_kwargs:  #800 (line in Coconut source)
                        _coconut_match_check_7 = True  #800 (line in Coconut source)
            if _coconut_match_check_7:  #800 (line in Coconut source)
                args = _coconut_match_set_name_args  #800 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #800 (line in Coconut source)
                if args and len(args) != len(elems):  #800 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #800 (line in Coconut source)
                        f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #801 (line in Coconut source)
                else:  #800 (line in Coconut source)
                    _coconut_match_check_7 = False  #800 (line in Coconut source)

        if not _coconut_match_check_7:  #803 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #803 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #803 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #803 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #803 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #803 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_114  #803 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_115  #803 (line in Coconut source)
                    if not _coconut_match_kwargs:  #803 (line in Coconut source)
                        _coconut_match_check_7 = True  #803 (line in Coconut source)
            if _coconut_match_check_7:  #803 (line in Coconut source)
                args = _coconut_match_set_name_args  #803 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #803 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #804 (line in Coconut source)

        if not _coconut_match_check_7:  #806 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #806 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #806 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #806 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #806 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #806 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_116  #806 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_117  #806 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_118  #806 (line in Coconut source)
                if not _coconut_match_kwargs:  #806 (line in Coconut source)
                    _coconut_match_check_7 = True  #806 (line in Coconut source)
            if _coconut_match_check_7:  #806 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #806 (line in Coconut source)
                args = _coconut_match_set_name_args  #806 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #806 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #811 (line in Coconut source)
                    origin  #812 (line in Coconut source)
                    if origin in (list, frozenset, set)  #813 (line in Coconut source)
                    else list  #814 (line in Coconut source)
                    if origin in _SEQUENCES  #815 (line in Coconut source)
                    else frozenset,  #816 (line in Coconut source)
                    _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #811 (line in Coconut source)



        if _coconut_match_check_7 is False:  #788 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array', _coconut_match_args, _coconut_match_kwargs)  #788 (line in Coconut source)




@_coconut_tco  #820 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #820 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at(f"[{i}]", _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #820 (line in Coconut source)


if TYPE_CHECKING:  #824 (line in Coconut source)
    @_coconut_tco  #824 (line in Coconut source)
    def fromJSONKey(tp: T.Any, key: str) -> Either:  #824 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #824 (line in Coconut source)

        _coconut_case_tp_5 = tp  #832 (line in Coconut source)
        if (defines)(type_parts(_coconut_case_tp_5)[0], "__parseJSONKey__"):  #834 (line in Coconut source)
            return method(type_parts(_coconut_case_tp_5)[0], "__parseJSONKey__")(key)  #835 (line in Coconut source)
        _coconut_case_item_27 = tp  #836 (line in Coconut source)
        if _coconut.bool():  #836 (line in Coconut source)
            return {"true": Right(True), "false": Right(False)}.get(  #836 (line in Coconut source)
                key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #837 (line in Coconut source)
        _coconut_case_tp_6 = _coconut_sentinel  #839 (line in Coconut source)
        if (_is_subclass)(_coconut_case_tp_6, int) or _coconut_case_tp_6 is float:  #839 (line in Coconut source)
            return (((fmap)(Right,  #841 (line in Coconut source)
                safe_call(_coconut_case_tp_6, key)))  #840 (line in Coconut source)
                .result_or(  #842 (line in Coconut source)
                    Left(  #843 (line in Coconut source)
                        f"parsing {_haskell_names.get(_coconut_case_tp_6, _coconut_case_tp_6.__name__)} failed, could not parse key {key!r}")))  #844 (line in Coconut source)
        _coconut_case_tp_7 = _coconut_sentinel  #848 (line in Coconut source)
        if (_is_subclass)(type_parts(_coconut_case_tp_7)[0], Wrapper):  #848 (line in Coconut source)
            return ((fmap)(type_parts(_coconut_case_tp_7)[0], fromJSONKey(_wrapped(*type_parts(_coconut_case_tp_7)), key)))  #849 (line in Coconut source)
        _coconut_case_tp_8 = _coconut_sentinel  #851 (line in Coconut source)
        if _is_data(_coconut_case_tp_8):  #851 (line in Coconut source)
            return _parse(_coconut_case_tp_8, String(key))  #851 (line in Coconut source)
        return Right(key)  #852 (line in Coconut source)


else:  #824 (line in Coconut source)
    @_coconut_tco  #824 (line in Coconut source)
    @_coconut_match_params('0 tp, key', {"tp": 'T.Any', "key": 'str', "return": 'Either'})  #824 (line in Coconut source)
    def fromJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #824 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #824 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #824 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #824 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #824 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #824 (line in Coconut source)
        if not _coconut_match_check_8:  #832 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #832 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #832 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #832 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #832 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_119  #832 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_120  #832 (line in Coconut source)
                if not _coconut_match_kwargs:  #832 (line in Coconut source)
                    _coconut_match_check_8 = True  #832 (line in Coconut source)
            if _coconut_match_check_8:  #832 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #832 (line in Coconut source)
                key = _coconut_match_set_name_key  #832 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__parseJSONKey__"):  #834 (line in Coconut source)

                    return _coconut_tail_call_of(method(type_parts(tp)[0], "__parseJSONKey__"))(key)  #835 (line in Coconut source)
                else:  #834 (line in Coconut source)
                    _coconut_match_check_8 = False  #832 (line in Coconut source)

        if not _coconut_match_check_8:  #836 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #836 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #836 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #836 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #836 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_121  #836 (line in Coconut source)
                    if not _coconut_match_kwargs:  #836 (line in Coconut source)
                        _coconut_match_check_8 = True  #836 (line in Coconut source)
            if _coconut_match_check_8:  #836 (line in Coconut source)
                key = _coconut_match_set_name_key  #836 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(  #836 (line in Coconut source)
                    key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #837 (line in Coconut source)

        if not _coconut_match_check_8:  #839 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #839 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #839 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #839 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #839 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_122  #839 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_123  #839 (line in Coconut source)
                if not _coconut_match_kwargs:  #839 (line in Coconut source)
                    _coconut_match_check_8 = True  #839 (line in Coconut source)
            if _coconut_match_check_8:  #839 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #839 (line in Coconut source)
                key = _coconut_match_set_name_key  #839 (line in Coconut source)
                if (_is_subclass)(tp, int) or tp is float:  #839 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right,  #841 (line in Coconut source)
                        safe_call(tp, key)))  #840 (line in Coconut source)
                        .result_or)(  #842 (line in Coconut source)
                            Left(  #843 (line in Coconut source)
                                f"parsing {_haskell_names.get(tp, tp.__name__)} failed, could not parse key {key!r}"))  #844 (line in Coconut source)
                else:  #839 (line in Coconut source)
                    _coconut_match_check_8 = False  #839 (line in Coconut source)

        if not _coconut_match_check_8:  #848 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #848 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #848 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #848 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #848 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_124  #848 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_125  #848 (line in Coconut source)
                if not _coconut_match_kwargs:  #848 (line in Coconut source)
                    _coconut_match_check_8 = True  #848 (line in Coconut source)
            if _coconut_match_check_8:  #848 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #848 (line in Coconut source)
                key = _coconut_match_set_name_key  #848 (line in Coconut source)
                if (_is_subclass)(type_parts(tp)[0], Wrapper):  #848 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type_parts(tp)[0], fromJSONKey(_wrapped(*type_parts(tp)), key))  #849 (line in Coconut source)
                else:  #848 (line in Coconut source)
                    _coconut_match_check_8 = False  #848 (line in Coconut source)

        if not _coconut_match_check_8:  #851 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #851 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #851 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #851 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #851 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_126  #851 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_127  #851 (line in Coconut source)
                if not _coconut_match_kwargs:  #851 (line in Coconut source)
                    _coconut_match_check_8 = True  #851 (line in Coconut source)
            if _coconut_match_check_8:  #851 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #851 (line in Coconut source)
                key = _coconut_match_set_name_key  #851 (line in Coconut source)
                if _is_data(tp):  #851 (line in Coconut source)

                    return _coconut_tail_call_of(_parse)(tp, String(key))  #851 (line in Coconut source)
                else:  #851 (line in Coconut source)
                    _coconut_match_check_8 = False  #851 (line in Coconut source)

        if not _coconut_match_check_8:  #852 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #852 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #852 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #852 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_128  #852 (line in Coconut source)
                if not _coconut_match_kwargs:  #852 (line in Coconut source)
                    _coconut_match_check_8 = True  #852 (line in Coconut source)
            if _coconut_match_check_8:  #852 (line in Coconut source)
                key = _coconut_match_set_name_key  #852 (line in Coconut source)

                return _coconut_tail_call_of(Right)(key)  #852 (line in Coconut source)



        if _coconut_match_check_8 is False:  #824 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromJSONKey', _coconut_match_args, _coconut_match_kwargs)  #824 (line in Coconut source)




_haskell_names = {int: "Int", float: "Double"}  #855 (line in Coconut source)


@_coconut_tco  #858 (line in Coconut source)
def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #858 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #863 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #864 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(dict, _sequence(  #859 (line in Coconut source)
        (_at(_key_path(k), (_both)(fromJSONKey(_coconut_where_key_tp_0, k), _parse(_coconut_where_value_tp_0, item)))  #860 (line in Coconut source)
        for k, item in items.items())))  #861 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #858 (line in Coconut source)


@_coconut_tco  #867 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #867 (line in Coconut source)
    if (isinstance)(a, Left):  #868 (line in Coconut source)
        return a  #868 (line in Coconut source)
    if (isinstance)(b, Left):  #868 (line in Coconut source)
        return b  #868 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #868 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #867 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #871 (line in Coconut source)

@_coconut_tco  #875 (line in Coconut source)
def genericParseJSON(opts: Options, tp: TypeForm[_coconut_typevar_A_1], v: Value) -> Either[str, _coconut_typevar_A_1]:  #871 (line in Coconut source)
    """
    genericParseJSON :: (Generic a, GFromJSON (Rep a)) => Options -> Value -> Parser a
    -- parses a data type, or a union, as opts say
    """  #875 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_1 = type_parts(tp)  #881 (line in Coconut source)


    if (hasattr)(_coconut_where_origin_3, "_fields") and not opts.tagSingleConstructors:  #878 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(opts, _coconut_where_origin_3, _coconut_where_args_1, _coconut_where_origin_3, v)  #877 (line in Coconut source)
    return _coconut_tail_call_of(_parse_variant)(opts, _coconut_where_origin_3, _coconut_where_args_1, _cases(_coconut_where_origin_3) or (_coconut_where_origin_3,), v)  #879 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseJSON)  #871 (line in Coconut source)


@_coconut_tco  #884 (line in Coconut source)
def _parse_data(  #884 (line in Coconut source)
    opts: Options,  #885 (line in Coconut source)
    cls: T.Any,  #886 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #887 (line in Coconut source)
    owner: T.Any,  #888 (line in Coconut source)
    v: Value  #889 (line in Coconut source)
    ) -> Either:  #890 (line in Coconut source)
    """A data type (or a variant of the union owner) from an Object of its fields."""  #891 (line in Coconut source)
    types = field_types(cls, args, owner)  #892 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(types) == 1 and _variant_base(cls) is None:  #893 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, _parse(types[cls._fields[0]], v))  #894 (line in Coconut source)
    if not (isinstance)(v, Object):  #895 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #896 (line in Coconut source)
    unknown = v.items.keys() - {  #897 (line in Coconut source)
        *map(opts.fieldLabelModifier, types), _tag_field(opts.sumEncoding)}  #898 (line in Coconut source)
    if opts.rejectUnknownFields and unknown:  #900 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #901 (line in Coconut source)
            f"parsing {cls.__name__} failed, unknown fields: {sorted(unknown)!r}")  #902 (line in Coconut source)
    fields = (_parse_field(opts, cls, tp, v.items, name) for name, tp in types.items())  #904 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda values: cls(*values), _sequence(fields))  #905 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #884 (line in Coconut source)


def _tag_field(encoding: SumEncoding) -> _coconut.typing.Optional[str]:  #908 (line in Coconut source)
    return (encoding.tagFieldName if (isinstance)(encoding, TaggedObject) else None)  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_field)  #908 (line in Coconut source)


@_coconut_tco  #913 (line in Coconut source)
def _parse_field(  #913 (line in Coconut source)
    opts: Options,  #914 (line in Coconut source)
    cls: T.Any,  #915 (line in Coconut source)
    tp: T.Any,  #916 (line in Coconut source)
    items: T.Mapping[str, Value],  #917 (line in Coconut source)
    name: str  #918 (line in Coconut source)
    ) -> Either:  #919 (line in Coconut source)
    """The field called name (of type tp) of a cls, from the items of an Object."""  #920 (line in Coconut source)
    label = opts.fieldLabelModifier(name)  #921 (line in Coconut source)
    if label in items:  #922 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(label), _parse(tp, items[label]))  #923 (line in Coconut source)
    if name in cls._field_defaults:  #924 (line in Coconut source)
        return _coconut_tail_call_of(Right)(cls._field_defaults[name])  #925 (line in Coconut source)
    if opts.allowOmittedFields and _is_optional(tp):  #926 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(T.Any, omittedField(tp)).x)  #927 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'parsing {cls.__name__} failed, key "{label}" not found')  #928 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #913 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #931 (line in Coconut source)

@_coconut_tco  #935 (line in Coconut source)
def omittedField(tp: TypeForm[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #931 (line in Coconut source)
    """
    omittedField :: FromJSON a => Maybe a
    -- what a missing field of type tp is, if it can be missing
    """  #935 (line in Coconut source)
    if not _is_optional(tp):  #938 (line in Coconut source)
        return nothing  #938 (line in Coconut source)
    return _coconut_tail_call_of(Just)(T.cast(T.Any, nothing if type_parts(tp)[0] in (Maybe, Just) else None))  #939 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omittedField)  #931 (line in Coconut source)


@_coconut_tco  #943 (line in Coconut source)
def _parse_variant(  #943 (line in Coconut source)
    opts: Options,  #944 (line in Coconut source)
    base: T.Any,  #945 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #946 (line in Coconut source)
    classes: T.Tuple[T.Any, ...],  #947 (line in Coconut source)
    v: Value  #948 (line in Coconut source)
    ) -> Either:  #949 (line in Coconut source)
    """A union, by the name of its variant, however opts say that's written."""  #950 (line in Coconut source)
    variants = {opts.constructorTagModifier(cls.__name__): cls for cls in classes}  #951 (line in Coconut source)
    if (  #952 (line in Coconut source)
        opts.allNullaryToStringTag  #953 (line in Coconut source)
        and _all_nullary(base)  #954 (line in Coconut source)
        and (isinstance)(v, String)  #955 (line in Coconut source)
        and v.text in variants):  #956 (line in Coconut source)
        return _coconut_tail_call_of(Right)(variants[v.text]())  #958 (line in Coconut source)
    if (isinstance)(opts.sumEncoding, UntaggedValue):  #959 (line in Coconut source)
        return _coconut_tail_call_of(_parse_untagged)(opts, base, args, variants, v)  #960 (line in Coconut source)
    _coconut_case_match_to_4 = _untag(opts.sumEncoding, v)  #961 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #962 (line in Coconut source)
    if TYPE_CHECKING:  #962 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #962 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #962 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #962 (line in Coconut source)
        name = _coconut_sentinel  #962 (line in Coconut source)
        contents = _coconut_sentinel  #962 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #962 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_4[0]  #962 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_case_match_to_4[1]  #962 (line in Coconut source)
        _coconut_case_match_check_4 = True  #962 (line in Coconut source)
    if _coconut_case_match_check_4:  #962 (line in Coconut source)
        name = _coconut_match_set_name_name  #962 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #962 (line in Coconut source)
    if _coconut_case_match_check_4 and not (name in variants):  #962 (line in Coconut source)
        _coconut_case_match_check_4 = False  #962 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #962 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (name, contents)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #962 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #962 (line in Coconut source)
        if TYPE_CHECKING:  #962 (line in Coconut source)
            assert name in variants  #962 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(  #963 (line in Coconut source)
            opts,  #964 (line in Coconut source)
            variants[name],  #965 (line in Coconut source)
            args,  #966 (line in Coconut source)
            base,  #967 (line in Coconut source)
            contents if variants[name]._fields else emptyObject)  #968 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #970 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #971 (line in Coconut source)
            f"parsing {base.__name__} failed, expected one of the tags {sorted(variants)!r}")  #972 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #943 (line in Coconut source)


if TYPE_CHECKING:  #976 (line in Coconut source)
    def _untag(encoding: SumEncoding, v: Value) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]:  #976 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #976 (line in Coconut source)

        if _coconut.isinstance(encoding, TaggedObject) and _coconut.isinstance(v,  #980 (line in Coconut source)
            Object):  #981 (line in Coconut source)
            tag = encoding.tagFieldName  #981 (line in Coconut source)
            _coconut_case_items_2 = v.items  #981 (line in Coconut source)
            if tag in _coconut_case_items_2 and (isinstance)(_coconut_case_items_2[tag], String):  #981 (line in Coconut source)
                return (_coconut_case_items_2[tag].text, Object(_coconut_case_items_2))  #983 (line in Coconut source)
        if _coconut.isinstance(encoding, ObjectWithSingleField) and _coconut.isinstance(v,  #985 (line in Coconut source)
            Object):  #986 (line in Coconut source)
            _coconut_case_items_3 = v.items  #986 (line in Coconut source)
            if len(_coconut_case_items_3) == 1:  #986 (line in Coconut source)
                return tuple(_coconut_case_items_3.items())[0]  #987 (line in Coconut source)
        if _coconut.isinstance(encoding, TwoElemArray) and _coconut.isinstance(v, Array) and _coconut.isinstance(v.elems, _coconut.abc.Sequence) and not _coconut.isinstance(v.elems, (_coconut.str, _coconut.bytes)) and _coconut.len(v.elems) == 2 and _coconut.bool():  #988 (line in Coconut source)
            _coconut_case_item_28 = v.elems[0]  # pyright: ignore[reportGeneralTypeIssues]  #988 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, String)  #988 (line in Coconut source)
            name = _coconut_case_item_28.text  #988 (line in Coconut source)
            contents = v.elems[1]  # pyright: ignore[reportGeneralTypeIssues]  #988 (line in Coconut source)
            return (name, contents)  #988 (line in Coconut source)
        return None  #989 (line in Coconut source)


else:  #976 (line in Coconut source)
    @_coconut_match_params('2 encoding, v', {"encoding": 'SumEncoding', "v": 'Value', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]'})  #976 (line in Coconut source)
    def _untag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #976 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #976 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #976 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #976 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #976 (line in Coconut source)
        if not _coconut_match_check_9:  #979 (line in Coconut source)
            if _coconut_match_args_len == 2:  #979 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0]  #979 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1]  #979 (line in Coconut source)
                if (  #979 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_129, TaggedObject)) and (_coconut.isinstance(_coconut_match_temp_130, Object)):  #980 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_temp_129 if _coconut_type(_coconut_match_temp_129) is TaggedObject and _coconut.len(_coconut_match_temp_129) == 2 else _coconut_match_data_fields(_coconut_match_temp_129, TaggedObject, 'TaggedObject', 2)  #979 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_temp_130 if _coconut_type(_coconut_match_temp_130) is Object and _coconut.len(_coconut_match_temp_130) == 1 else _coconut_match_data_fields(_coconut_match_temp_130, Object, 'Object', 1)  #979 (line in Coconut source)
                    if (_coconut_match_temp_131 is not None) and (_coconut_match_temp_132 is not None):  #979 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_131[0]  #979 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_132[0]  #979 (line in Coconut source)
                        if not _coconut_match_kwargs:  #979 (line in Coconut source)
                            _coconut_match_check_9 = True  #979 (line in Coconut source)
            if _coconut_match_check_9:  #979 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #979 (line in Coconut source)
                items = _coconut_match_set_name_items  #979 (line in Coconut source)
                if tag in items and (isinstance)(items[tag], String):  #981 (line in Coconut source)

                    return (items[tag].text, Object(items))  #983 (line in Coconut source)
                else:  #981 (line in Coconut source)
                    _coconut_match_check_9 = False  #979 (line in Coconut source)

        if not _coconut_match_check_9:  #984 (line in Coconut source)
            if _coconut_match_args_len == 2:  #984 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[0]  #984 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[1]  #984 (line in Coconut source)
                if (  #984 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_133, ObjectWithSingleField)) and (_coconut.isinstance(_coconut_match_temp_134, Object)):  #985 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_temp_133 if _coconut_type(_coconut_match_temp_133) is ObjectWithSingleField and _coconut.len(_coconut_match_temp_133) == 0 else _coconut_match_data_fields(_coconut_match_temp_133, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #984 (line in Coconut source)
                    _coconut_match_temp_136 = _coconut_match_temp_134 if _coconut_type(_coconut_match_temp_134) is Object and _coconut.len(_coconut_match_temp_134) == 1 else _coconut_match_data_fields(_coconut_match_temp_134, Object, 'Object', 1)  #984 (line in Coconut source)
                    if (_coconut_match_temp_135 is not None) and (_coconut_match_temp_136 is not None):  #984 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_136[0]  #984 (line in Coconut source)
                        if not _coconut_match_kwargs:  #984 (line in Coconut source)
                            _coconut_match_check_9 = True  #984 (line in Coconut source)
            if _coconut_match_check_9:  #984 (line in Coconut source)
                items = _coconut_match_set_name_items  #984 (line in Coconut source)
                if len(items) == 1:  #986 (line in Coconut source)

                    return tuple(items.items())[0]  #987 (line in Coconut source)
                else:  #986 (line in Coconut source)
                    _coconut_match_check_9 = False  #984 (line in Coconut source)

        if not _coconut_match_check_9:  #988 (line in Coconut source)
            if _coconut_match_args_len == 2:  #988 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[0]  #988 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[1]  #988 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_137, TwoElemArray)) and (_coconut.isinstance(_coconut_match_temp_138, Array)):  #988 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_temp_137 if _coconut_type(_coconut_match_temp_137) is TwoElemArray and _coconut.len(_coconut_match_temp_137) == 0 else _coconut_match_data_fields(_coconut_match_temp_137, TwoElemArray, 'TwoElemArray', 0)  #988 (line in Coconut source)
                    _coconut_match_temp_140 = _coconut_match_temp_138 if _coconut_type(_coconut_match_temp_138) is Array and _coconut.len(_coconut_match_temp_138) == 1 else _coconut_match_data_fields(_coconut_match_temp_138, Array, 'Array', 1)  #988 (line in Coconut source)
                    if (_coconut_match_temp_139 is not None) and (_coconut_match_temp_140 is not None):  #988 (line in Coconut source)
                        _coconut_match_temp_141 = _coconut_match_temp_140[0]  #988 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_141, _coconut.list) or _coconut.isinstance(_coconut_match_temp_141, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_141) == 2):  #988 (line in Coconut source)
                            _coconut_match_temp_142 = _coconut_match_temp_141[0]  #988 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_141[1]  #988 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_142, String):  #988 (line in Coconut source)
                                _coconut_match_temp_143 = _coconut_match_temp_142 if _coconut_type(_coconut_match_temp_142) is String and _coconut.len(_coconut_match_temp_142) == 1 else _coconut_match_data_fields(_coconut_match_temp_142, String, 'String', 1)  #988 (line in Coconut source)
                                if _coconut_match_temp_143 is not None:  #988 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_143[0]  #988 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #988 (line in Coconut source)
                                        _coconut_match_check_9 = True  #988 (line in Coconut source)
            if _coconut_match_check_9:  #988 (line in Coconut source)
                name = _coconut_match_set_name_name  #988 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #988 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_141, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_141, _coconut.str_like_types)):  #988 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TwoElemArray(), Array((String(name), contents)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #988 (line in Coconut source)

                return (name, contents)  #988 (line in Coconut source)

        if not _coconut_match_check_9:  #989 (line in Coconut source)
            if _coconut_match_args_len == 2:  #989 (line in Coconut source)
                if not _coconut_match_kwargs:  #989 (line in Coconut source)
                    _coconut_match_check_9 = True  #989 (line in Coconut source)
            if _coconut_match_check_9:  #989 (line in Coconut source)

                return None  #989 (line in Coconut source)



        if _coconut_match_check_9 is False:  #976 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _untag', _coconut_match_args, _coconut_match_kwargs)  #976 (line in Coconut source)




@_coconut_tco  #992 (line in Coconut source)
def _parse_untagged(  #992 (line in Coconut source)
    opts: Options,  #993 (line in Coconut source)
    base: T.Any,  #994 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #995 (line in Coconut source)
    variants: T.Mapping[str, T.Any],  #996 (line in Coconut source)
    v: Value  #997 (line in Coconut source)
    ) -> Either:  #998 (line in Coconut source)
    """The first variant that v can be."""  #999 (line in Coconut source)
    _coconut_where_results_1 = (  #1003 (line in Coconut source)
        _parse_data(opts, cls, args, base, v) if cls._fields  #1004 (line in Coconut source)
        else Right(cls()) if v == String(name) else Left(name)  #1005 (line in Coconut source)
        for name, cls in variants.items())  #1006 (line in Coconut source)
    _coconut_where_successes_0 = (result for result in _coconut_where_results_1 if (isinstance)(result, Right))  #1008 (line in Coconut source)


    if (__coconut_none_coalesce_3__ := next(_coconut_where_successes_0, None)) is None:  #1000 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #1000 (line in Coconut source)
            f"parsing {base.__name__} failed, no variant matched {_value_type_name(v)}")  #1001 (line in Coconut source)
    return __coconut_none_coalesce_3__  #1000 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_untagged)  #992 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #1014 (line in Coconut source)
class _Deriver(T.Protocol):  #1011 (line in Coconut source)
    """A decorator that returns the type it's given."""  #1012 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_3, /) -> _coconut_typevar_A_3:  #1014 (line in Coconut source)
        ...  #1014 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #1014 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1014 (line in Coconut source)

def deriveJSON(opts: Options) -> _Deriver:  #1017 (line in Coconut source)
    """
    deriveJSON :: Options -> Name -> Q [Dec]
    -- (from Data.Aeson.TH) a decorator for a data type, or a function to
    --  call on a union, that makes it convert to and from JSON as opts say:
    --      instance ToJSON a where toJSON = genericToJSON opts
    --      instance FromJSON a where parseJSON = genericParseJSON opts
    """  #1024 (line in Coconut source)
    return _coconut_partial(_derive_json, opts)  #1025 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveJSON)  #1017 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #1028 (line in Coconut source)

def _derive_json(opts: Options, tp: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #1028 (line in Coconut source)
    @instance(tp)  #1029 (line in Coconut source)
    class _Derived():  #1030 (line in Coconut source)
        @_coconut_tco  #1031 (line in Coconut source)
        def __toJSON__(self) -> Value:  #1031 (line in Coconut source)
            return _coconut_tail_call_of(genericToJSON)(opts, self)  #1031 (line in Coconut source)

        # (for whatever else follows from them, such as a schema)

        @staticmethod  #1034 (line in Coconut source)
        def __jsonOptions__() -> Options:  #1035 (line in Coconut source)
            return opts  #1035 (line in Coconut source)


        @classmethod  #1037 (line in Coconut source)
        @_coconut_tco  #1038 (line in Coconut source)
        def __parseJSON__(cls, v: Value, *args: T.Any) -> Either:  #1038 (line in Coconut source)
            return _coconut_tail_call_of(genericParseJSON)(opts, T.cast(T.Any, cls)[args] if args else cls, v)  #1039 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Value": lambda: Value, "Options": lambda: Options, "T": lambda: T, "Either": lambda: Either})  #1039 (line in Coconut source)

    return tp  #1041 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_json)  #1028 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #1044 (line in Coconut source)

@_coconut_tco  #1047 (line in Coconut source)
def fromJSON(tp: TypeForm[_coconut_typevar_A_5], v: Value) -> Result[_coconut_typevar_A_5]:  #1044 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #1047 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #1048 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #1044 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #1051 (line in Coconut source)

@_coconut_tco  #1055 (line in Coconut source)
def parseJSON(tp: TypeForm[_coconut_typevar_A_6], v: Value) -> Either[str, _coconut_typevar_A_6]:  #1051 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #1055 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #1056 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #1051 (line in Coconut source)


@_coconut_tco  #1059 (line in Coconut source)
def _float_or_exact(s: str) -> _coconut.typing.Union[float, Scientific]:  #1059 (line in Coconut source)
    """The number that s is, as a float if that has the same digits."""  #1060 (line in Coconut source)
    near = float(s)  #1061 (line in Coconut source)
    # (every number of up to 15 digits does)
    if len(s) <= 16 and 1e-300 < abs(near) < 1e300:  #1063 (line in Coconut source)
        return near  #1064 (line in Coconut source)
    exact = T.cast(Just[Scientific], _from_text(s)).x  #1065 (line in Coconut source)
    if near == 0 and not exact:  #1066 (line in Coconut source)
        return near  #1066 (line in Coconut source)
    return _coconut_tail_call_of(_simplest)(exact)  #1066 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_or_exact)  #1059 (line in Coconut source)


@_coconut_tco  #1069 (line in Coconut source)
def _loads(s: _coconut.typing.Union[bytes, str]) -> Either[str, Value]:  #1069 (line in Coconut source)
    """The Value for some JSON, or what's wrong with it."""  #1070 (line in Coconut source)
    try:  #1071 (line in Coconut source)
        plain = _json.loads(s, parse_constant=_no_constant, parse_float=_float_or_exact)  #1072 (line in Coconut source)
    except ValueError as err:  #1073 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #1074 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_from_plain(plain))  #1075 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loads)  #1069 (line in Coconut source)


def _no_constant(name: str) -> T.NoReturn:  #1078 (line in Coconut source)
    raise ValueError(f"{name} isn't JSON")  #1079 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_constant)  #1078 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #1082 (line in Coconut source)

@_coconut_tco  #1085 (line in Coconut source)
def eitherDecode(tp: TypeForm[_coconut_typevar_A_7], s: _coconut.typing.Union[bytes, str]) -> Either[str, _coconut_typevar_A_7]:  #1082 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #1085 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_loads(s).__bind__(_coconut_partial(_parse, tp)))  #1086 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #1082 (line in Coconut source)


@_coconut_tco  #1089 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #1089 (line in Coconut source)
    # aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #1091 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #1091 (line in Coconut source)
    return result  #1091 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #1089 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #1094 (line in Coconut source)

@_coconut_tco  #1097 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_8], s: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_A_8]:  #1094 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #1097 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #1098 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #1094 (line in Coconut source)


decodeStrict = decode  #1101 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #1102 (line in Coconut source)
decodeStrictText = decode  #1103 (line in Coconut source)
eitherDecodeStrictText = eitherDecode  #1104 (line in Coconut source)
# (the versions with a prime parse eagerly, as these always do)
decode_ = decode  #1106 (line in Coconut source)
eitherDecode_ = eitherDecode  #1107 (line in Coconut source)
decodeStrict_ = decode  #1108 (line in Coconut source)
eitherDecodeStrict_ = eitherDecode  #1109 (line in Coconut source)


class AesonException(Exception):  #1112 (line in Coconut source)
    """
    newtype AesonException = AesonException String
    -- what throwDecode throws
    """  #1116 (line in Coconut source)


@_coconut_tco  #1119 (line in Coconut source)
def throwDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> T.Any:  #1119 (line in Coconut source)
    """
    throwDecode :: (FromJSON a, MonadThrow m) => ByteString -> m a
    """  #1122 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: pure(r.x) if (isinstance)(r, Right) else throwM(AesonException(r.x)))))(eitherDecode(tp, s))  #1123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwDecode)  #1119 (line in Coconut source)


throwDecodeStrict = throwDecode  #1128 (line in Coconut source)
throwDecodeStrictText = throwDecode  #1129 (line in Coconut source)


@_coconut_tco  #1132 (line in Coconut source)
def encodeFile(path: str, x: T.Any) -> IO[Unit]:  #1132 (line in Coconut source)
    """
    encodeFile :: ToJSON a => FilePath -> a -> IO ()
    """  #1135 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, encode(x)))  #1136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #1132 (line in Coconut source)


def _write_file(path: str, contents: bytes) -> Unit:  #1139 (line in Coconut source)
    with open(path, "wb") as handle:  #1140 (line in Coconut source)
        handle.write(contents)  #1141 (line in Coconut source)
    return ()  #1142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #1139 (line in Coconut source)


def _read_file(path: str) -> bytes:  #1145 (line in Coconut source)
    with open(path, "rb") as handle:  #1146 (line in Coconut source)
        return handle.read()  #1147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #1145 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #1150 (line in Coconut source)

@_coconut_tco  #1153 (line in Coconut source)
def decodeFileStrict(tp: TypeForm[_coconut_typevar_A_9], path: str) -> IO[Maybe[_coconut_typevar_A_9]]:  #1150 (line in Coconut source)
    """
    decodeFileStrict :: FromJSON a => FilePath -> IO (Maybe a)
    """  #1153 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: decode(tp, _read_file(path)))  #1154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileStrict)  #1150 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #1157 (line in Coconut source)

@_coconut_tco  #1160 (line in Coconut source)
def eitherDecodeFileStrict(tp: TypeForm[_coconut_typevar_A_10], path: str) -> IO[Either[str, _coconut_typevar_A_10]]:  #1157 (line in Coconut source)
    """
    eitherDecodeFileStrict :: FromJSON a => FilePath -> IO (Either String a)
    """  #1160 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: eitherDecode(tp, _read_file(path)))  #1161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecodeFileStrict)  #1157 (line in Coconut source)


decodeFileStrict_ = decodeFileStrict  #1164 (line in Coconut source)
eitherDecodeFileStrict_ = eitherDecodeFileStrict  #1165 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #1171 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #1171 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #1174 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #1171 (line in Coconut source)


@_coconut_tco  #1178 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #1178 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #1181 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #1182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #1178 (line in Coconut source)


@_coconut_tco  #1185 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #1185 (line in Coconut source)
    if (isinstance)(v, kind):  #1186 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #1186 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #1186 (line in Coconut source)
        f"parsing {name} failed, expected {kind.__name__}, but encountered {_value_type_name(v)}")  #1187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #1185 (line in Coconut source)


@_coconut_tco  #1191 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #1191 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #1194 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #1195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #1191 (line in Coconut source)


@_coconut_tco  #1198 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #1198 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #1201 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #1202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #1198 (line in Coconut source)


@_coconut_tco  #1205 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #1205 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #1208 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #1209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #1205 (line in Coconut source)


@_coconut_tco  #1212 (line in Coconut source)
def withScientific(  #1212 (line in Coconut source)
    name: str,  #1213 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Union[int, float, Scientific]], Either],  #1214 (line in Coconut source)
    v: Value  #1215 (line in Coconut source)
    ) -> Either:  #1216 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #1219 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #1220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #1212 (line in Coconut source)


@_coconut_tco  #1223 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #1223 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #1226 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #1227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #1223 (line in Coconut source)


@_coconut_tco  #1230 (line in Coconut source)
def withEmbeddedJSON(name: str, func: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1230 (line in Coconut source)
    """
    withEmbeddedJSON :: String -> (Value -> Parser a) -> Value -> Parser a
    -- for a String that itself holds JSON
    """  #1234 (line in Coconut source)
    return _coconut_tail_call_of(withText)(name, lambda s: _loads(s).__bind__(func), v)  #1235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEmbeddedJSON)  #1230 (line in Coconut source)


@_coconut_tco  #1238 (line in Coconut source)
def typeMismatch(expected: str, v: Value) -> Either:  #1238 (line in Coconut source)
    """
    typeMismatch :: String -> Value -> Parser a
    -- fails, saying what kind of JSON value was expected instead of v
    """  #1242 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"expected {expected}, but encountered {_value_type_name(v)}")  #1243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeMismatch)  #1238 (line in Coconut source)


@_coconut_tco  #1246 (line in Coconut source)
def unexpected(v: Value) -> Either:  #1246 (line in Coconut source)
    """
    unexpected :: Value -> Parser a
    """  #1249 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"unexpected {_value_type_name(v)}")  #1250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #1246 (line in Coconut source)


@_coconut_tco  #1253 (line in Coconut source)
def parseFail(msg: str) -> Either:  #1253 (line in Coconut source)
    """
    parseFail :: String -> Parser a
    """  #1256 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #1257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFail)  #1253 (line in Coconut source)


@_coconut_tco  #1260 (line in Coconut source)
def modifyFailure(func: _coconut.typing.Callable[[str], str], parser: Either) -> Either:  #1260 (line in Coconut source)
    """
    modifyFailure :: (String -> String) -> Parser a -> Parser a
    -- changes the message of a failure (but not where it happened)
    """  #1264 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_msg_0 = _split_path(parser.x) if (isinstance)(parser, Left) else ("", "")  #1270 (line in Coconut source)


    if (isinstance)(parser, Left):  #1267 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_path_0 + (": " if _coconut_where_path_0 else "") + func(_coconut_where_msg_0))  #1266 (line in Coconut source)
    return parser  #1267 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyFailure)  #1260 (line in Coconut source)


def _split_path(msg: str) -> (_coconut.typing.Tuple[str, str]):  #1273 (line in Coconut source)
    """Where a failure happened, and its message."""  #1274 (line in Coconut source)
    _coconut_where_found_0 = _re.match(r"((?:\.\w+|\[\d+\]|\['.*?'\])+): (.*)", msg, _re.DOTALL)  #1276 (line in Coconut source)


    return (_coconut_where_found_0.group(1), _coconut_where_found_0.group(2)) if _coconut_where_found_0 else ("", msg)  #1275 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path)  #1273 (line in Coconut source)


@_coconut_tco  #1279 (line in Coconut source)
def prependFailure(prefix: str, parser: Either) -> Either:  #1279 (line in Coconut source)
    """
    prependFailure :: String -> Parser a -> Parser a
    """  #1282 (line in Coconut source)
    return _coconut_tail_call_of(modifyFailure)((_coconut_left_section(_coconut.operator.add, prefix)), parser)  #1283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependFailure)  #1279 (line in Coconut source)


@_coconut_tco  #1286 (line in Coconut source)
def withPath(parser: Either, elem: JSONPathElement) -> Either:  #1286 (line in Coconut source)
    """
    (<?>) :: Parser a -> JSONPathElement -> Parser a
    -- adds where in a value parser was parsing to its error message
    """  #1290 (line in Coconut source)
    return _coconut_tail_call_of(_at)(_element_path(elem), parser)  #1291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPath)  #1286 (line in Coconut source)


_coconut_op_U3c_U3f_U3e = withPath  #1295 (line in Coconut source)


@_coconut_tco  #1298 (line in Coconut source)
def explicitParseField(  #1298 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1299 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1300 (line in Coconut source)
    key: str  #1301 (line in Coconut source)
    ) -> Either:  #1302 (line in Coconut source)
    """
    explicitParseField :: (Value -> Parser a) -> Object -> Key -> Parser a
    -- the key's value, parsed with parser
    """  #1306 (line in Coconut source)
    if key in obj:  #1309 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(key), parser(obj[key]))  #1308 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'key "{key}" not found')  #1310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseField)  #1298 (line in Coconut source)


@_coconut_tco  #1314 (line in Coconut source)
def explicitParseFieldMaybe(  #1314 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1315 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1316 (line in Coconut source)
    key: str  #1317 (line in Coconut source)
    ) -> Either:  #1318 (line in Coconut source)
    """
    explicitParseFieldMaybe :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1322 (line in Coconut source)
    if (isinstance)(obj.get(key), Null):  #1325 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #1324 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(parser, obj, key)  #1326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe)  #1314 (line in Coconut source)


@_coconut_tco  #1330 (line in Coconut source)
def explicitParseFieldMaybe_(  #1330 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1331 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1332 (line in Coconut source)
    key: str  #1333 (line in Coconut source)
    ) -> Either:  #1334 (line in Coconut source)
    """
    explicitParseFieldMaybe' :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing
    """  #1338 (line in Coconut source)
    if key in obj:  #1339 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Just, explicitParseField(parser, obj, key))  #1339 (line in Coconut source)
    return _coconut_tail_call_of(Right)(nothing)  #1339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe_)  #1330 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #1342 (line in Coconut source)

@_coconut_tco  #1350 (line in Coconut source)
def field(  #1342 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1343 (line in Coconut source)
    key: str,  #1344 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11]=T.Any  #1345 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_11]:  #1346 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #1350 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseField)(_coconut_partial(_parse, tp), obj, key)  #1351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #1342 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #1354 (line in Coconut source)

@_coconut_tco  #1362 (line in Coconut source)
def fieldMaybe(  #1354 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1355 (line in Coconut source)
    key: str,  #1356 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12]=T.Any  #1357 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_12]]:  #1358 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1362 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe)(_coconut_partial(_parse, tp), obj, key)  #1363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #1354 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1366 (line in Coconut source)

@_coconut_tco  #1374 (line in Coconut source)
def fieldMaybe_(  #1366 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1367 (line in Coconut source)
    key: str,  #1368 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_13]=T.Any  #1369 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_13]]:  #1370 (line in Coconut source)
    """
    (.:!) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing (a null has to parse as a tp)
    """  #1374 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(_coconut_partial(_parse, tp), obj, key)  #1375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe_)  #1366 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1378 (line in Coconut source)

@_coconut_tco  #1386 (line in Coconut source)
def fieldOmit(  #1378 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1379 (line in Coconut source)
    key: str,  #1380 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_14]  #1381 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_14]:  #1382 (line in Coconut source)
    """
    (.:?=) :: FromJSON a => Object -> Key -> Parser a
    -- the omittedField of tp if the key is missing or null
    """  #1386 (line in Coconut source)
    _coconut_case_match_to_5 = omittedField(tp)  #1387 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1388 (line in Coconut source)
    if TYPE_CHECKING:  #1388 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1388 (line in Coconut source)
        _coconut_match_set_name_default = _coconut_sentinel  #1388 (line in Coconut source)
        default = _coconut_sentinel  #1388 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #1388 (line in Coconut source)
        _coconut_match_temp_144 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #1388 (line in Coconut source)
        if _coconut_match_temp_144 is not None:  #1388 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_144[0]  #1388 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1388 (line in Coconut source)
    if _coconut_case_match_check_5:  #1388 (line in Coconut source)
        default = _coconut_match_set_name_default  #1388 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1388 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1388 (line in Coconut source)
            lambda m: m.x if (isinstance)(m, Just) else default,  #1389 (line in Coconut source)
            fieldMaybe(obj, key, tp))  #1388 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1391 (line in Coconut source)
        if TYPE_CHECKING:  #1391 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1391 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1391 (line in Coconut source)
            _coconut_match_temp_145 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1391 (line in Coconut source)
            if _coconut_match_temp_145 is not None:  #1391 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1391 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1391 (line in Coconut source)
            return _coconut_tail_call_of(field)(obj, key, tp)  #1391 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1387 (line in Coconut source)
        if TYPE_CHECKING:  #1387 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1387 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1387 (line in Coconut source)
                _coconut.match_already_handled()  #1387 (line in Coconut source)
            else:  #1387 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1387 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1387 (line in Coconut source)

    raise _coconut_MatchError('match omittedField(tp):', _coconut_case_match_to_5)  #1387 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldOmit)  #1378 (line in Coconut source)


parseField = field  #1394 (line in Coconut source)
parseFieldMaybe = fieldMaybe  #1395 (line in Coconut source)
parseFieldMaybe_ = fieldMaybe_  #1396 (line in Coconut source)
parseFieldOmit = fieldOmit  #1397 (line in Coconut source)


@_coconut_tco  #1400 (line in Coconut source)
def parseIndexedJSON(parser: _coconut.typing.Callable[[Value], Either], i: int, v: Value) -> Either:  #1400 (line in Coconut source)
    """
    parseIndexedJSON :: (Value -> Parser a) -> Int -> Value -> Parser a
    -- parses an element of an Array, adding its index to an error
    """  #1404 (line in Coconut source)
    return _coconut_tail_call_of(_at)(f"[{i}]", parser(v))  #1405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIndexedJSON)  #1400 (line in Coconut source)


@_coconut_tco  #1408 (line in Coconut source)
def listParser(parser: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1408 (line in Coconut source)
    """
    listParser :: (Value -> Parser a) -> Value -> Parser [a]
    """  #1411 (line in Coconut source)
    return _coconut_tail_call_of(withArray)(  #1412 (line in Coconut source)
        "[]",  #1413 (line in Coconut source)
        lambda xs: _sequence((parseIndexedJSON(parser, i, x) for i, x in enumerate(xs))),  #1414 (line in Coconut source)
        v)  #1415 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(listParser)  #1408 (line in Coconut source)


@_coconut_tco  #1422 (line in Coconut source)
def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #1422 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #1426 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #1427 (line in Coconut source)


# Instances for the prelude's own types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #1422 (line in Coconut source)


@_coconut_tco  #1433 (line in Coconut source)
def _parse_text(name: str, parser: _coconut.typing.Callable[[str], Maybe[T.Any]], text: str) -> Either:  #1433 (line in Coconut source)
    _coconut_case_match_to_6 = parser(text)  #1434 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1435 (line in Coconut source)
    if TYPE_CHECKING:  #1435 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1435 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1435 (line in Coconut source)
        x = _coconut_sentinel  #1435 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Just):  #1435 (line in Coconut source)
        _coconut_match_temp_146 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #1435 (line in Coconut source)
        if _coconut_match_temp_146 is not None:  #1435 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_146[0]  #1435 (line in Coconut source)
            _coconut_case_match_check_6 = True  #1435 (line in Coconut source)
    if _coconut_case_match_check_6:  #1435 (line in Coconut source)
        x = _coconut_match_set_name_x  #1435 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1435 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #1435 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1436 (line in Coconut source)
        if TYPE_CHECKING:  #1436 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1436 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Nothing):  #1436 (line in Coconut source)
            _coconut_match_temp_147 = _coconut_match_fields(_coconut_case_match_to_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1436 (line in Coconut source)
            if _coconut_match_temp_147 is not None:  #1436 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1436 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1436 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"could not parse {name}: {text!r}")  #1436 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #1434 (line in Coconut source)
        if TYPE_CHECKING:  #1434 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1434 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1434 (line in Coconut source)
                _coconut.match_already_handled()  #1434 (line in Coconut source)
            else:  #1434 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #1434 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1434 (line in Coconut source)

    raise _coconut_MatchError('match parser(text):', _coconut_case_match_to_6)  #1434 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_text)  #1433 (line in Coconut source)


@_coconut_tco  #1439 (line in Coconut source)
def _parse_iso(tp: T.Any, text: str) -> Maybe[T.Any]:  #1439 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(iso8601ParseM(tp, text), nothing)  #1440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_iso)  #1439 (line in Coconut source)


@instance(Day, TimeOfDay, LocalTime, Month, CalendarDiffDays, CalendarDiffTime)  #1444 (line in Coconut source)
class _ISO8601JSON():  #1445 (line in Coconut source)
    """The types that are written in their ISO 8601 formats."""  #1446 (line in Coconut source)

    @_coconut_tco  #1448 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1448 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1448 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1450 (line in Coconut source)
        return String(iso8601Show(self))  #1450 (line in Coconut source)


    @classmethod  #1452 (line in Coconut source)
    @_coconut_tco  #1453 (line in Coconut source)
    def __parseJSONKey__(cls, text: str) -> Either:  #1453 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1453 (line in Coconut source)
            cls.__name__, _coconut_partial(_parse_iso, cls), text)  #1454 (line in Coconut source)


    @classmethod  #1457 (line in Coconut source)
    @_coconut_tco  #1458 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1458 (line in Coconut source)
        return _coconut_tail_call_of(withText)(  #1458 (line in Coconut source)
            cls.__name__, _coconut_partial(fromJSONKey, cls), v)  #1459 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1458 (line in Coconut source)

@_coconut_tco  #1463 (line in Coconut source)
def _parse_zoned(text: str) -> Maybe[ZonedTime]:  #1463 (line in Coconut source)
    """A time with an offset, which can be Z, and with a space for the T."""  #1464 (line in Coconut source)
    return _coconut_tail_call_of(_parse_iso)(ZonedTime, _re.sub("Z$", "+00:00", text.replace(" ", "T", 1)))  #1465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_zoned)  #1463 (line in Coconut source)


@instance(ZonedTime)  #1468 (line in Coconut source)
class _ZonedTimeJSON():  #1469 (line in Coconut source)
    @_coconut_tco  #1470 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1470 (line in Coconut source)
        return _coconut_tail_call_of((_re.sub))(r"\+00:00$", "Z", iso8601Show(self))  #1470 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1472 (line in Coconut source)
        return String(_ZonedTimeJSON.__toJSONKey__(self))  #1472 (line in Coconut source)


    @staticmethod  #1474 (line in Coconut source)
    @_coconut_tco  #1475 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1475 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1475 (line in Coconut source)
            "ZonedTime", _parse_zoned, text)  #1476 (line in Coconut source)


    @staticmethod  #1479 (line in Coconut source)
    @_coconut_tco  #1480 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1480 (line in Coconut source)
        return _coconut_tail_call_of(withText)(  #1480 (line in Coconut source)
            "ZonedTime", _coconut_partial(fromJSONKey, ZonedTime), v)  #1481 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1480 (line in Coconut source)

@instance(UTCTime)  #1485 (line in Coconut source)
class _UTCTimeJSON():  #1486 (line in Coconut source)
    @_coconut_tco  #1487 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1487 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1487 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1489 (line in Coconut source)
        return String(iso8601Show(self))  #1489 (line in Coconut source)


    @staticmethod  #1491 (line in Coconut source)
    @_coconut_tco  #1492 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1492 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("UTCTime", lambda s: (fmap)(zonedTimeToUTC, _parse_zoned(s)), text)  #1493 (line in Coconut source)


    @staticmethod  #1495 (line in Coconut source)
    @_coconut_tco  #1496 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1496 (line in Coconut source)
        return _coconut_tail_call_of(withText)("UTCTime", _coconut_partial(fromJSONKey, UTCTime), v)  #1496 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1496 (line in Coconut source)

def _number(x: _Fraction) -> Value:  #1499 (line in Coconut source)
    """The Number for x, or the nearest one to it if its digits never end."""  #1500 (line in Coconut source)
    return Number(  #1501 (line in Coconut source)
        x.numerator  #1502 (line in Coconut source)
        if x.denominator == 1  #1503 (line in Coconut source)
        else maybe(float(x), _simplest, _terminating(x)))  #1504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #1499 (line in Coconut source)


@instance(Scientific)  #1508 (line in Coconut source)
class _ScientificJSON():  #1509 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1510 (line in Coconut source)
        return str(self)  #1510 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1512 (line in Coconut source)
        return Number(_plainest(T.cast(Scientific, self)))  #1512 (line in Coconut source)


    @staticmethod  #1514 (line in Coconut source)
    @_coconut_tco  #1515 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1515 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1515 (line in Coconut source)
            "Scientific", _from_text, text)  #1516 (line in Coconut source)


    @staticmethod  #1519 (line in Coconut source)
    @_coconut_tco  #1520 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1520 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(  #1520 (line in Coconut source)
            "Scientific", _coconut_base_compose(_as_scientific, (Right, 0, False)), v)  #1521 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1520 (line in Coconut source)

@instance(DiffTime, NominalDiffTime)  #1525 (line in Coconut source)
class _DiffTimeJSON():  #1526 (line in Coconut source)
    """Lengths of time, as numbers of seconds."""  #1527 (line in Coconut source)

    @_coconut_tco  #1529 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1529 (line in Coconut source)
        return _coconut_tail_call_of(_number)(T.cast(DiffTime, self).seconds())  #1529 (line in Coconut source)


    @classmethod  #1531 (line in Coconut source)
    @_coconut_tco  #1532 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1532 (line in Coconut source)
        _coconut_where_to_diff_time_0: T.Any = (  #1534 (line in Coconut source)
            secondsToDiffTime  #1535 (line in Coconut source)
            if (issubclass)(cls, DiffTime)  #1536 (line in Coconut source)
            else secondsToNominalDiffTime)  #1537 (line in Coconut source)


        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, _coconut_where_to_diff_time_0), 0, False)), v)  #1533 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1534 (line in Coconut source)

deriveJSON(defaultOptions._replace(constructorTagModifier=((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))))(DayOfWeek)  #1541 (line in Coconut source)


@instance(Fixed)  #1544 (line in Coconut source)
class _FixedJSON():  #1545 (line in Coconut source)
    @_coconut_tco  #1546 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1546 (line in Coconut source)
        return _coconut_tail_call_of(_number)(_Fraction(T.cast(Fixed, self)))  #1546 (line in Coconut source)


    @classmethod  #1548 (line in Coconut source)
    @_coconut_tco  #1549 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1549 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(  #1549 (line in Coconut source)
            cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, cls), 0, False)), v)  #1550 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1549 (line in Coconut source)

@instance(_Fraction)  #1554 (line in Coconut source)
class _RatioJSON():  #1555 (line in Coconut source)
    @_coconut_tco  #1556 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1556 (line in Coconut source)
        return _coconut_tail_call_of(object)(  #1557 (line in Coconut source)
            numerator=T.cast(_Fraction, self).numerator,  #1558 (line in Coconut source)
            denominator=T.cast(_Fraction, self).denominator)  #1559 (line in Coconut source)


    @staticmethod  #1562 (line in Coconut source)
    @_coconut_tco  #1563 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1563 (line in Coconut source)
        return _coconut_tail_call_of(withObject("Rational", lambda o: (_both)(field(o, "numerator", int), field(o, "denominator", int)), v).__bind__)(  #1564 (line in Coconut source)
            _ratio)  #1565 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1564 (line in Coconut source)

if TYPE_CHECKING:  #1569 (line in Coconut source)
    @_coconut_tco  #1569 (line in Coconut source)
    def _ratio(parts: (_coconut.typing.Tuple[int, int])) -> Either:  #1569 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #1569 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #1569 (line in Coconut source)
                pass  #1569 (line in Coconut source)
            else:  #1569 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1569 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #1571 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2 and _coconut.bool():  #1571 (line in Coconut source)
            _coconut_case_item_29 = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #1571 (line in Coconut source)
            assert _coconut_case_item_29 == 0  #1571 (line in Coconut source)
            return Left("Ratio has zero denominator")  #1571 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #1572 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #1572 (line in Coconut source)
            n = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #1572 (line in Coconut source)
            d = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #1572 (line in Coconut source)
            return Right(_Fraction(n, d))  #1572 (line in Coconut source)


        raise _coconut.NotImplementedError  #1569 (line in Coconut source)
else:  #1569 (line in Coconut source)
    @_coconut_tco  #1569 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[int, int])', "return": 'Either'})  #1569 (line in Coconut source)
    def _ratio(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1569 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #1569 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1569 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1569 (line in Coconut source)
        if not _coconut_match_check_10:  #1571 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1571 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[0]  #1571 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list) or _coconut.isinstance(_coconut_match_temp_148, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_148) == 2) and (_coconut_match_temp_148[1] == 0):  #1571 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1571 (line in Coconut source)
                        _coconut_match_check_10 = True  #1571 (line in Coconut source)
            if _coconut_match_check_10:  #1571 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_148, _coconut.str_like_types)):  #1571 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, 0))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1571 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Ratio has zero denominator")  #1571 (line in Coconut source)

        if not _coconut_match_check_10:  #1572 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1572 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0]  #1572 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list) or _coconut.isinstance(_coconut_match_temp_149, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_149) == 2):  #1572 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_149[0]  #1572 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_149[1]  #1572 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1572 (line in Coconut source)
                        _coconut_match_check_10 = True  #1572 (line in Coconut source)
            if _coconut_match_check_10:  #1572 (line in Coconut source)
                n = _coconut_match_set_name_n  #1572 (line in Coconut source)
                d = _coconut_match_set_name_d  #1572 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_149, _coconut.str_like_types)):  #1572 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1572 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(n, d))  #1572 (line in Coconut source)



        if _coconut_match_check_10 is False:  #1569 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ratio', _coconut_match_args, _coconut_match_kwargs)  #1569 (line in Coconut source)




@instance(NonEmpty)  #1575 (line in Coconut source)
class _NonEmptyJSON():  #1576 (line in Coconut source)
    @_coconut_tco  # type: ignore  #1577 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1577 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)([self.head, *self.tail])  # type: ignore  #1577 (line in Coconut source)


    @staticmethod  #1579 (line in Coconut source)
    @_coconut_tco  #1580 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1580 (line in Coconut source)
        return _coconut_tail_call_of(_parse(  #1580 (line in Coconut source)
            T.List[tp], v  #1581 (line in Coconut source)
            ).__bind__)(_nonempty)  #1582 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1580 (line in Coconut source)

if TYPE_CHECKING:  #1585 (line in Coconut source)
    @_coconut_tco  #1585 (line in Coconut source)
    def _nonempty(xs: T.List[T.Any]) -> Either:  #1585 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #1587 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) >= 1:  #1587 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #1587 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(xs)[1:]  #1587 (line in Coconut source)
            return Right(NonEmpty(x, _coconut_case_xs_0))  #1587 (line in Coconut source)
        return Left("parsing NonEmpty failed, unexpected empty list")  #1588 (line in Coconut source)


else:  #1585 (line in Coconut source)
    @_coconut_tco  #1585 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Either'})  #1585 (line in Coconut source)
    def _nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1585 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #1585 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1585 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1585 (line in Coconut source)
        if not _coconut_match_check_11:  #1587 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1587 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[0]  #1587 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_150, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_150, _coconut.list) or _coconut.isinstance(_coconut_match_temp_150, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_150) >= 1):  #1587 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_150[0]  #1587 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut.list(_coconut_match_temp_150)[1:]  #1587 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_151  #1587 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1587 (line in Coconut source)
                        _coconut_match_check_11 = True  #1587 (line in Coconut source)
            if _coconut_match_check_11:  #1587 (line in Coconut source)
                x = _coconut_match_set_name_x  #1587 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1587 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_150, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_150, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_150, _coconut.str_like_types)):  #1587 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x] + xs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1587 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NonEmpty(x, xs))  #1587 (line in Coconut source)

        if not _coconut_match_check_11:  #1588 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1588 (line in Coconut source)
                if not _coconut_match_kwargs:  #1588 (line in Coconut source)
                    _coconut_match_check_11 = True  #1588 (line in Coconut source)
            if _coconut_match_check_11:  #1588 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing NonEmpty failed, unexpected empty list")  #1588 (line in Coconut source)



        if _coconut_match_check_11 is False:  #1585 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonempty', _coconut_match_args, _coconut_match_kwargs)  #1585 (line in Coconut source)




@instance(Seq)  #1591 (line in Coconut source)
class _SeqJSON():  #1592 (line in Coconut source)
    @_coconut_tco  #1593 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1593 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(T.cast(T.Any, self)))  #1593 (line in Coconut source)


    @staticmethod  #1595 (line in Coconut source)
    @_coconut_tco  #1596 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1596 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: Seq(*xs), _parse(T.List[tp], v))  #1597 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1596 (line in Coconut source)

@instance(Node)  #1601 (line in Coconut source)
class _TreeJSON():  #1602 (line in Coconut source)
    """A Tree, as [its label, [its subtrees]]."""  #1603 (line in Coconut source)

    @_coconut_tco  # type: ignore  #1605 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1605 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)((self.rootLabel, self.subForest))  # type: ignore  #1605 (line in Coconut source)


    @staticmethod  #1607 (line in Coconut source)
    @_coconut_tco  #1608 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1608 (line in Coconut source)
        if TYPE_CHECKING:  #1609 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1610 (line in Coconut source)
        else:  #1609 (line in Coconut source)
            @_coconut_tco  #1609 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1609 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1609 (line in Coconut source)
                if TYPE_CHECKING:  #1609 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_sentinel  #1609 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_sentinel  #1609 (line in Coconut source)
                    label = _coconut_sentinel  #1609 (line in Coconut source)
                    forest = _coconut_sentinel  #1609 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1609 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #1609 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1609 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1609 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1609 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1609 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[0]  #1609 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list) or _coconut.isinstance(_coconut_match_temp_152, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_152) == 2)):  #1609 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1609 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_152[0]  #1609 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_match_temp_152[1]  #1609 (line in Coconut source)
                if _coconut_match_kwargs:  #1609 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1609 (line in Coconut source)
                label = _coconut_match_set_name_label  #1609 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #1609 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_152, _coconut.str_like_types)):  #1609 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((label, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1609 (line in Coconut source)
                return _coconut_tail_call_of(Node)(label, forest)  #1610 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #1609 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #1610 (line in Coconut source)
            _parse(T.Tuple[tp, T.List[Node[tp]]], v))  #1609 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1609 (line in Coconut source)

@instance(These_)  #1614 (line in Coconut source)
class _TheseJSON():  #1615 (line in Coconut source)
    """{"This": x}, {"That": y}, or both."""  #1616 (line in Coconut source)

    @_coconut_tco  #1618 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1618 (line in Coconut source)
        _coconut_case_match_to_7 = T.cast(These_[T.Any, T.Any], self)  #1619 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #1620 (line in Coconut source)
        if TYPE_CHECKING:  #1620 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1620 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1620 (line in Coconut source)
            x = _coconut_sentinel  #1620 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, This):  #1620 (line in Coconut source)
            _coconut_match_temp_153 = _coconut_match_fields(_coconut_case_match_to_7, This, 'This', 1)  # type: _coconut_matched_fields  #1620 (line in Coconut source)
            if _coconut_match_temp_153 is not None:  #1620 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_153[0]  #1620 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1620 (line in Coconut source)
        if _coconut_case_match_check_7:  #1620 (line in Coconut source)
            x = _coconut_match_set_name_x  #1620 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1620 (line in Coconut source)
            return _coconut_tail_call_of(object)(This=x)  #1620 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1621 (line in Coconut source)
            if TYPE_CHECKING:  #1621 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1621 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1621 (line in Coconut source)
                y = _coconut_sentinel  #1621 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, That):  #1621 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_fields(_coconut_case_match_to_7, That, 'That', 1)  # type: _coconut_matched_fields  #1621 (line in Coconut source)
                if _coconut_match_temp_154 is not None:  #1621 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_154[0]  #1621 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1621 (line in Coconut source)
            if _coconut_case_match_check_7:  #1621 (line in Coconut source)
                y = _coconut_match_set_name_y  #1621 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1621 (line in Coconut source)
                return _coconut_tail_call_of(object)(That=y)  #1621 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1622 (line in Coconut source)
            if TYPE_CHECKING:  #1622 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1622 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1622 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1622 (line in Coconut source)
                x = _coconut_sentinel  #1622 (line in Coconut source)
                y = _coconut_sentinel  #1622 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, These):  #1622 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_fields(_coconut_case_match_to_7, These, 'These', 2)  # type: _coconut_matched_fields  #1622 (line in Coconut source)
                if _coconut_match_temp_155 is not None:  #1622 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_155[0]  #1622 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_155[1]  #1622 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1622 (line in Coconut source)
            if _coconut_case_match_check_7:  #1622 (line in Coconut source)
                x = _coconut_match_set_name_x  #1622 (line in Coconut source)
                y = _coconut_match_set_name_y  #1622 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1622 (line in Coconut source)
                return _coconut_tail_call_of(object)(This=x, That=y)  #1622 (line in Coconut source)

        if _coconut_case_match_check_7 is False:  #1619 (line in Coconut source)
            if TYPE_CHECKING:  #1619 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1619 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(These, 2)[0] or These):  #1619 (line in Coconut source)
                    _coconut.match_already_handled()  #1619 (line in Coconut source)
                else:  #1619 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_7)  #1619 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_7)  #1619 (line in Coconut source)

        raise _coconut_MatchError('match T.cast(These_[T.Any, T.Any], self):', _coconut_case_match_to_7)  #1619 (line in Coconut source)


    @staticmethod  #1624 (line in Coconut source)
    @_coconut_tco  #1625 (line in Coconut source)
    def __parseJSON__(v: Value, a: T.Any=T.Any, b: T.Any=T.Any) -> Either:  #1625 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("These", _coconut_partial(_parse_these, a, b), v)  #1626 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1626 (line in Coconut source)

@_coconut_tco  #1629 (line in Coconut source)
def _parse_these(a: T.Any, b: T.Any, obj: T.Mapping[str, Value]) -> Either:  #1629 (line in Coconut source)
    _coconut_case_match_to_8 = (set(obj), field(obj, "This", a), field(obj, "That", b))  #1630 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #1631 (line in Coconut source)
    if TYPE_CHECKING:  #1631 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1631 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1631 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1631 (line in Coconut source)
        x = _coconut_sentinel  #1631 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("This" in _coconut_case_match_to_8[0]):  #1631 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1631 (line in Coconut source)
        _coconut_case_match_check_8 = True  #1631 (line in Coconut source)
    if _coconut_case_match_check_8:  #1631 (line in Coconut source)
        x = _coconut_match_set_name_x  #1631 (line in Coconut source)
    if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1631 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", *()}, x, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1631 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #1631 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(This, x)  #1631 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1632 (line in Coconut source)
        if not TYPE_CHECKING:  #1632 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_8) if (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence)) else -1  #1632 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1632 (line in Coconut source)
            if TYPE_CHECKING:  #1632 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1632 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1632 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1632 (line in Coconut source)
                y = _coconut_sentinel  #1632 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("That" in _coconut_case_match_to_8[0]):  #1632 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1632 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1632 (line in Coconut source)
            if _coconut_case_match_check_8:  #1632 (line in Coconut source)
                y = _coconut_match_set_name_y  #1632 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1632 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"That", *()}, _, y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1632 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1632 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(That, y)  #1632 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1633 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1633 (line in Coconut source)
            if TYPE_CHECKING:  #1633 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1633 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1633 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1633 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1633 (line in Coconut source)
                x = _coconut_sentinel  #1633 (line in Coconut source)
                y = _coconut_sentinel  #1633 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 2) and ("This" in _coconut_case_match_to_8[0]) and ("That" in _coconut_case_match_to_8[0]):  #1633 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1633 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1633 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1633 (line in Coconut source)
            if _coconut_case_match_check_8:  #1633 (line in Coconut source)
                x = _coconut_match_set_name_x  #1633 (line in Coconut source)
                y = _coconut_match_set_name_y  #1633 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1633 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1633 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1633 (line in Coconut source)
            if TYPE_CHECKING:  #1633 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1634 (line in Coconut source)
            else:  #1633 (line in Coconut source)
                @_coconut_tco  #1633 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1633 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1633 (line in Coconut source)
                    if TYPE_CHECKING:  #1633 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #1633 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #1633 (line in Coconut source)
                        x = _coconut_sentinel  #1633 (line in Coconut source)
                        y = _coconut_sentinel  #1633 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1634 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1633 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #1633 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1633 (line in Coconut source)
                    _coconut_match_temp_156 = _coconut_match_args[0]  #1633 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_156, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_156, _coconut.list) or _coconut.isinstance(_coconut_match_temp_156, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_156) == 2)):  #1633 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1633 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_156[0]  #1633 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_156[1]  #1633 (line in Coconut source)
                    if _coconut_match_kwargs:  #1633 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1633 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1633 (line in Coconut source)
                    y = _coconut_match_set_name_y  #1633 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_156, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_156, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_156, _coconut.str_like_types)):  #1633 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1633 (line in Coconut source)
                    return _coconut_tail_call_of(These)(x, y)  #1634 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(  #1633 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (_both)(x, y))  #1634 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing These failed, expected 'This' or 'That' or both")  #1636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_these)  #1629 (line in Coconut source)


def _parse_version(text: str) -> Maybe[Version]:  #1639 (line in Coconut source)
    return ((nothing if  #1648 (line in Coconut source)
        (__coconut_none_coalesce_4__ := next((  #1640 (line in Coconut source)
                Just(version)  #1642 (line in Coconut source)
                for version, rest in readP_to_S(parseVersion, text)  #1643 (line in Coconut source)
                if not rest),  #1644 (line in Coconut source)
            None)) is None else __coconut_none_coalesce_4__))  #1646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_version)  #1639 (line in Coconut source)


@instance(Version)  #1652 (line in Coconut source)
class _VersionJSON():  #1653 (line in Coconut source)
    @_coconut_tco  #1654 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1654 (line in Coconut source)
        return _coconut_tail_call_of(showVersion)(T.cast(Version, self))  #1654 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1656 (line in Coconut source)
        return String(showVersion(T.cast(Version, self)))  #1656 (line in Coconut source)


    @staticmethod  #1658 (line in Coconut source)
    @_coconut_tco  #1659 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1659 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1659 (line in Coconut source)
            "Version", _parse_version, text)  #1660 (line in Coconut source)


    @staticmethod  #1663 (line in Coconut source)
    @_coconut_tco  #1664 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1664 (line in Coconut source)
        return _coconut_tail_call_of(withText)("Version", _coconut_partial(fromJSONKey, Version), v)  #1664 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1664 (line in Coconut source)

__all__ = [  #1667 (line in Coconut source)
    "Value",  #1668 (line in Coconut source)
    "Object",  #1669 (line in Coconut source)
    "Array",  #1670 (line in Coconut source)
    "String",  #1671 (line in Coconut source)
    "Number",  #1672 (line in Coconut source)
    "Bool",  #1673 (line in Coconut source)
    "Null",  #1674 (line in Coconut source)
    "object",  #1675 (line in Coconut source)
    "pair",  #1676 (line in Coconut source)
    "emptyObject",  #1677 (line in Coconut source)
    "emptyArray",  #1678 (line in Coconut source)
    "toJSON",  #1679 (line in Coconut source)
    "encode",  #1680 (line in Coconut source)
    "encodePretty",  #1681 (line in Coconut source)
    "Result",  #1682 (line in Coconut source)
    "Error",  #1683 (line in Coconut source)
    "Success",  #1684 (line in Coconut source)
    "fromJSON",  #1685 (line in Coconut source)
    "parseJSON",  #1686 (line in Coconut source)
    "eitherDecode",  #1687 (line in Coconut source)
    "eitherDecodeStrict",  #1688 (line in Coconut source)
    "decode",  #1689 (line in Coconut source)
    "decodeStrict",  #1690 (line in Coconut source)
    "parseEither",  #1691 (line in Coconut source)
    "parseMaybe",  #1692 (line in Coconut source)
    "withObject",  #1693 (line in Coconut source)
    "withArray",  #1694 (line in Coconut source)
    "withText",  #1695 (line in Coconut source)
    "withScientific",  #1696 (line in Coconut source)
    "withBool",  #1697 (line in Coconut source)
    "field",  #1698 (line in Coconut source)
    "fieldMaybe", "_coconut_op_U2e_U21_U3d",  #1699 (line in Coconut source)
    "pairOmit",  #1701 (line in Coconut source)
    "explicitToField",  #1702 (line in Coconut source)
    "isEmptyArray",  #1703 (line in Coconut source)
    "SumEncoding",  #1704 (line in Coconut source)
    "TaggedObject",  #1705 (line in Coconut source)
    "UntaggedValue",  #1706 (line in Coconut source)
    "ObjectWithSingleField",  #1707 (line in Coconut source)
    "TwoElemArray",  #1708 (line in Coconut source)
    "defaultTaggedObject",  #1709 (line in Coconut source)
    "Options",  #1710 (line in Coconut source)
    "defaultOptions",  #1711 (line in Coconut source)
    "camelTo2",  #1712 (line in Coconut source)
    "omitField",  #1713 (line in Coconut source)
    "genericToJSON",  #1714 (line in Coconut source)
    "toJSONKey",  #1715 (line in Coconut source)
    "fromJSONKey",  #1716 (line in Coconut source)
    "genericParseJSON",  #1717 (line in Coconut source)
    "omittedField",  #1718 (line in Coconut source)
    "deriveJSON",  #1719 (line in Coconut source)
    "decodeStrictText",  #1720 (line in Coconut source)
    "eitherDecodeStrictText",  #1721 (line in Coconut source)
    "decode_",  #1722 (line in Coconut source)
    "eitherDecode_",  #1723 (line in Coconut source)
    "decodeStrict_",  #1724 (line in Coconut source)
    "eitherDecodeStrict_",  #1725 (line in Coconut source)
    "AesonException",  #1726 (line in Coconut source)
    "throwDecode",  #1727 (line in Coconut source)
    "throwDecodeStrict",  #1728 (line in Coconut source)
    "throwDecodeStrictText",  #1729 (line in Coconut source)
    "encodeFile",  #1730 (line in Coconut source)
    "decodeFileStrict",  #1731 (line in Coconut source)
    "eitherDecodeFileStrict",  #1732 (line in Coconut source)
    "decodeFileStrict_",  #1733 (line in Coconut source)
    "eitherDecodeFileStrict_",  #1734 (line in Coconut source)
    "withEmbeddedJSON",  #1735 (line in Coconut source)
    "typeMismatch",  #1736 (line in Coconut source)
    "unexpected",  #1737 (line in Coconut source)
    "parseFail",  #1738 (line in Coconut source)
    "modifyFailure",  #1739 (line in Coconut source)
    "prependFailure",  #1740 (line in Coconut source)
    "withPath", "_coconut_op_U3c_U3f_U3e",  #1741 (line in Coconut source)
    "explicitParseField",  #1743 (line in Coconut source)
    "explicitParseFieldMaybe",  #1744 (line in Coconut source)
    "explicitParseFieldMaybe_",  #1745 (line in Coconut source)
    "fieldMaybe_",  #1746 (line in Coconut source)
    "fieldOmit",  #1747 (line in Coconut source)
    "parseField",  #1748 (line in Coconut source)
    "parseFieldMaybe",  #1749 (line in Coconut source)
    "parseFieldMaybe_",  #1750 (line in Coconut source)
    "parseFieldOmit",  #1751 (line in Coconut source)
    "parseIndexedJSON",  #1752 (line in Coconut source)
    "listParser"]  #1753 (line in Coconut source)
