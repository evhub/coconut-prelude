#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9046dbb9

# Compiled with Coconut version 3.4.0-post_dev125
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
    _coconut_header_info = ('3.4.0-post_dev125', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #304 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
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
        if (isinstance)(_coconut_case_x_4, float) and _math.isinf(_coconut_case_x_4):  #299 (line in Coconut source)
            return String("+inf" if _coconut_case_x_4 > 0 else "-inf")  #300 (line in Coconut source)
        _coconut_case_item_0 = x  #301 (line in Coconut source)
        if _coconut.bool():  #301 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #301 (line in Coconut source)
            return Number(_coconut_case_x_5)  #301 (line in Coconut source)
        if _coconut.isinstance(x, str):  #302 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #302 (line in Coconut source)
            return String(_coconut_case_x_6)  #302 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #303 (line in Coconut source)
            y = _coconut_sentinel  #303 (line in Coconut source)
            return toJSON(y)  #303 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #304 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #304 (line in Coconut source)
            return Null()  #304 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #305 (line in Coconut source)
            l = _coconut_sentinel  #305 (line in Coconut source)
            return Object(_coconut_frozendict({"Left": toJSON(l)}))  #305 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #306 (line in Coconut source)
            r = _coconut_sentinel  #306 (line in Coconut source)
            return Object(_coconut_frozendict({"Right": toJSON(r)}))  #306 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #307 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #307 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #307 (line in Coconut source)
            return toJSON(_coconut_case_x_7.unwrap())  #307 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #308 (line in Coconut source)
        if (hasattr)(_coconut_case_x_8, "_fields"):  #308 (line in Coconut source)
            return genericToJSON(defaultOptions, _coconut_case_x_8)  #308 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #309 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #309 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #309 (line in Coconut source)
            return _mapping_to_json(_coconut_case_x_9)  #309 (line in Coconut source)
        _coconut_case_item_1 = x  #310 (line in Coconut source)
        if _coconut.bool():  #310 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #310 (line in Coconut source)
            return Array(  #310 (line in Coconut source)
                tuple(map(toJSON, _sorted_if_possible(_coconut_case_x_10))))  #311 (line in Coconut source)
        _coconut_case_item_2 = x  #313 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #313 (line in Coconut source)
        if _coconut.bool():  #315 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #313 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_4)  #315 (line in Coconut source)
            if not (isinstance)(_coconut_case_x_11, (bytes, bytearray)):  #315 (line in Coconut source)
                return Array(tuple(map(toJSON, _coconut_case_x_11)))  #316 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  #317 (line in Coconut source)
        raise TypeError(f"no ToJSON instance for {type(_coconut_case_x_12).__name__}")  #318 (line in Coconut source)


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
                    if (isinstance)(x, float) and _math.isinf(x):  #299 (line in Coconut source)

                        return String("+inf" if x > 0 else "-inf")  #300 (line in Coconut source)
                    else:  #299 (line in Coconut source)
                        _coconut_match_check_0 = False  #297 (line in Coconut source)

            if not _coconut_match_check_0:  #301 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #301 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, (int, float)):  #301 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_0 = True  #301 (line in Coconut source)
                if _coconut_match_check_0:  #301 (line in Coconut source)
                    x = _coconut_match_set_name_x  #301 (line in Coconut source)

                    return Number(x)  #301 (line in Coconut source)

            if not _coconut_match_check_0:  #302 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #302 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #302 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, str):  #302 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_0 = True  #302 (line in Coconut source)
                if _coconut_match_check_0:  #302 (line in Coconut source)
                    x = _coconut_match_set_name_x  #302 (line in Coconut source)

                    return String(x)  #302 (line in Coconut source)

            if not _coconut_match_check_0:  #303 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #303 (line in Coconut source)
                if _coconut_match_args_len == 1:  #303 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #303 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Just):  #303 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #303 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_14[0]  #303 (line in Coconut source)
                            if not _coconut_match_kwargs:  #303 (line in Coconut source)
                                _coconut_match_check_0 = True  #303 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #303 (line in Coconut source)
                            _coconut_match_check_0 = None  #303 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_13, Just, 'Just', 1, ())  #303 (line in Coconut source)
                if _coconut_match_check_0:  #303 (line in Coconut source)
                    y = _coconut_match_set_name_y  #303 (line in Coconut source)

                    try:  #303 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #303 (line in Coconut source)
                    except _coconut.NameError:  #303 (line in Coconut source)
                        _coconut_tre_check_0 = False  #303 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #303 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #303 (line in Coconut source)
                        continue  #303 (line in Coconut source)
                    else:  #303 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(y)  #303 (line in Coconut source)


            if not _coconut_match_check_0:  #304 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #304 (line in Coconut source)
                if _coconut_match_args_len == 1:  #304 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #304 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing):  #304 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #304 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #304 (line in Coconut source)
                            if not _coconut_match_kwargs:  #304 (line in Coconut source)
                                _coconut_match_check_0 = True  #304 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #304 (line in Coconut source)
                            _coconut_match_check_0 = None  #304 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #304 (line in Coconut source)
                if _coconut_match_check_0:  #304 (line in Coconut source)

                    return Null()  #304 (line in Coconut source)

            if not _coconut_match_check_0:  #305 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #305 (line in Coconut source)
                if _coconut_match_args_len == 1:  #305 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #305 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Left):  #305 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #305 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_18[0]  #305 (line in Coconut source)
                            if not _coconut_match_kwargs:  #305 (line in Coconut source)
                                _coconut_match_check_0 = True  #305 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #305 (line in Coconut source)
                            _coconut_match_check_0 = None  #305 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_17, Left, 'Left', 1, ())  #305 (line in Coconut source)
                if _coconut_match_check_0:  #305 (line in Coconut source)
                    l = _coconut_match_set_name_l  #305 (line in Coconut source)

                    return Object(_coconut_frozendict({"Left": toJSON(l)}))  #305 (line in Coconut source)

            if not _coconut_match_check_0:  #306 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
                if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #306 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Right):  #306 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Right, 'Right', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #306 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_20[0]  #306 (line in Coconut source)
                            if not _coconut_match_kwargs:  #306 (line in Coconut source)
                                _coconut_match_check_0 = True  #306 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #306 (line in Coconut source)
                            _coconut_match_check_0 = None  #306 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_19, Right, 'Right', 1, ())  #306 (line in Coconut source)
                if _coconut_match_check_0:  #306 (line in Coconut source)
                    r = _coconut_match_set_name_r  #306 (line in Coconut source)

                    return Object(_coconut_frozendict({"Right": toJSON(r)}))  #306 (line in Coconut source)

            if not _coconut_match_check_0:  #307 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #307 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #307 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #307 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, Wrapper):  #307 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_0 = True  #307 (line in Coconut source)
                if _coconut_match_check_0:  #307 (line in Coconut source)
                    x = _coconut_match_set_name_x  #307 (line in Coconut source)

                    try:  #307 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #307 (line in Coconut source)
                    except _coconut.NameError:  #307 (line in Coconut source)
                        _coconut_tre_check_0 = False  #307 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #307 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #307 (line in Coconut source)
                        continue  #307 (line in Coconut source)
                    else:  #307 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(x.unwrap())  #307 (line in Coconut source)


            if not _coconut_match_check_0:  #308 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #308 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #308 (line in Coconut source)
                    if not _coconut_match_kwargs:  #308 (line in Coconut source)
                        _coconut_match_check_0 = True  #308 (line in Coconut source)
                if _coconut_match_check_0:  #308 (line in Coconut source)
                    x = _coconut_match_set_name_x  #308 (line in Coconut source)
                    if (hasattr)(x, "_fields"):  #308 (line in Coconut source)

                        return _coconut_tail_call_of(genericToJSON)(defaultOptions, x)  #308 (line in Coconut source)
                    else:  #308 (line in Coconut source)
                        _coconut_match_check_0 = False  #308 (line in Coconut source)

            if not _coconut_match_check_0:  #309 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #309 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, _abc.Mapping):  #309 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_0 = True  #309 (line in Coconut source)
                if _coconut_match_check_0:  #309 (line in Coconut source)
                    x = _coconut_match_set_name_x  #309 (line in Coconut source)

                    return _coconut_tail_call_of(_mapping_to_json)(x)  #309 (line in Coconut source)

            if not _coconut_match_check_0:  #310 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #310 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_24, (frozenset, set)):  #310 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_0 = True  #310 (line in Coconut source)
                if _coconut_match_check_0:  #310 (line in Coconut source)
                    x = _coconut_match_set_name_x  #310 (line in Coconut source)

                    return Array(  #310 (line in Coconut source)
                        tuple(map(toJSON, _sorted_if_possible(x))))  #311 (line in Coconut source)

            if not _coconut_match_check_0:  #313 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #313 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #313 (line in Coconut source)
                    if (isinstance)(  #313 (line in Coconut source)
                        _coconut_match_temp_25, _abc.Iterable):  #314 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_0 = True  #313 (line in Coconut source)
                if _coconut_match_check_0:  #313 (line in Coconut source)
                    x = _coconut_match_set_name_x  #313 (line in Coconut source)
                    if not (isinstance)(x, (bytes, bytearray)):  #315 (line in Coconut source)

                        return Array(tuple(map(toJSON, x)))  #316 (line in Coconut source)
                    else:  #315 (line in Coconut source)
                        _coconut_match_check_0 = False  #313 (line in Coconut source)

            if not _coconut_match_check_0:  #317 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #317 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #317 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #317 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #317 (line in Coconut source)
                    if not _coconut_match_kwargs:  #317 (line in Coconut source)
                        _coconut_match_check_0 = True  #317 (line in Coconut source)
                if _coconut_match_check_0:  #317 (line in Coconut source)
                    x = _coconut_match_set_name_x  #317 (line in Coconut source)

                    raise TypeError(f"no ToJSON instance for {type(x).__name__}")  #318 (line in Coconut source)



            if not _coconut_match_check_0:  #287 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #287 (line in Coconut source)
            return None  #287 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #287 (line in Coconut source)



def omitField(x: T.Any) -> bool:  #321 (line in Coconut source)
    """
    omitField :: ToJSON a => a -> Bool
    -- whether omitNothingFields and pairOmit leave x out
    """  #325 (line in Coconut source)
    return x is None or (isinstance)(x, Nothing)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omitField)  #321 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #329 (line in Coconut source)
    return (sorted(xs)  #330 (line in Coconut source)
        if all(((isinstance)(x, (int, float, str, Scientific)) for x in xs))  #331 (line in Coconut source)
        else list(xs))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def genericToJSON(opts: Options, x: T.Any) -> Value:  #336 (line in Coconut source)
    """
    genericToJSON :: (Generic a, GToJSON (Rep a)) => Options -> a -> Value
    -- the Value for a data type (or a variant of a union), as opts say
    """  #340 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #346 (line in Coconut source)
    _coconut_where_name_0 = opts.constructorTagModifier(type(x).__name__)  #347 (line in Coconut source)


    if _coconut_where_base_0 is not None or opts.tagSingleConstructors:  #343 (line in Coconut source)
        return _coconut_tail_call_of(_encode_variant)(opts, _coconut_where_name_0, x)  #342 (line in Coconut source)
    return _coconut_tail_call_of(_encode_fields)(opts, x)  #344 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToJSON)  #336 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def _encode_fields(opts: Options, x: T.Any) -> Value:  #350 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(x._fields) == 1 and _variant_base(type(x)) is None:  #352 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(getattr(x, x._fields[0]))  #351 (line in Coconut source)
    return Object(  #353 (line in Coconut source)
                _coconut_frozendict({opts.fieldLabelModifier(name): toJSON(getattr(x, name)) for name in x._fields  #355 (line in Coconut source)
                if not (opts.omitNothingFields and omitField(getattr(x, name)))}))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_fields)  #350 (line in Coconut source)


def _encode_variant(opts: Options, name: str, x: T.Any) -> Value:  #362 (line in Coconut source)
    if (  #363 (line in Coconut source)
        opts.allNullaryToStringTag  #364 (line in Coconut source)
        and _all_nullary((type(x) if (__coconut_none_coalesce_0__ := _variant_base(type(x))) is None else __coconut_none_coalesce_0__))  #365 (line in Coconut source)
        and not x._fields):  #366 (line in Coconut source)
        return String(name)  #368 (line in Coconut source)
    fields = _encode_fields(opts, x)  #369 (line in Coconut source)
    _coconut_case_match_to_1 = opts.sumEncoding  #370 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #371 (line in Coconut source)
    if TYPE_CHECKING:  #371 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #371 (line in Coconut source)
        _coconut_match_set_name_tag = _coconut_sentinel  #371 (line in Coconut source)
        tag = _coconut_sentinel  #371 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject):  #371 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TaggedObject and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, TaggedObject, 'TaggedObject', 2)  #371 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #371 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_match_temp_27[0]  #371 (line in Coconut source)
            _coconut_case_match_check_1 = True  #371 (line in Coconut source)
    if _coconut_case_match_check_1:  #371 (line in Coconut source)
        tag = _coconut_match_set_name_tag  #371 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #371 (line in Coconut source)
        return Object(  #371 (line in Coconut source)
            _coconut_frozendict({tag: String(name)}) | T.cast(T.Any, fields).items)  #372 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #374 (line in Coconut source)
        if TYPE_CHECKING:  #374 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #374 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue):  #374 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is UntaggedValue and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, UntaggedValue, 'UntaggedValue', 0)  #374 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #374 (line in Coconut source)
                _coconut_case_match_check_1 = True  #374 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #374 (line in Coconut source)
            return fields if x._fields else String(name)  #374 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #375 (line in Coconut source)
        if TYPE_CHECKING:  #375 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #375 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField):  #375 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ObjectWithSingleField and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #375 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #375 (line in Coconut source)
                _coconut_case_match_check_1 = True  #375 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #375 (line in Coconut source)
            return Object(  #375 (line in Coconut source)
                _coconut_frozendict({name: fields if x._fields else emptyArray}))  #376 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #378 (line in Coconut source)
        if TYPE_CHECKING:  #378 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #378 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #378 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TwoElemArray and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, TwoElemArray, 'TwoElemArray', 0)  #378 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #378 (line in Coconut source)
                _coconut_case_match_check_1 = True  #378 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #378 (line in Coconut source)
            return Array((String(name), fields if x._fields else emptyArray))  #378 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #370 (line in Coconut source)
        if TYPE_CHECKING:  #370 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #370 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject) or _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue) or _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField) or _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #370 (line in Coconut source)
                _coconut.match_already_handled()  #370 (line in Coconut source)
            else:  #370 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #370 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #370 (line in Coconut source)

    raise _coconut_MatchError('return match opts.sumEncoding:', _coconut_case_match_to_1)  #370 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_variant)  #362 (line in Coconut source)


if TYPE_CHECKING:  #381 (line in Coconut source)
    @_coconut_tco  #381 (line in Coconut source)
    def toJSONKey(x: T.Any) -> Maybe[str]:  #381 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #381 (line in Coconut source)

        _coconut_case_x_13 = x  #390 (line in Coconut source)
        if (defines)(_coconut_case_x_13, "__toJSONKey__"):  #390 (line in Coconut source)
            return Just(method(_coconut_case_x_13, "__toJSONKey__")())  #390 (line in Coconut source)
        if _coconut.isinstance(x, str):  #391 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #391 (line in Coconut source)
            return Just(_coconut_case_x_14)  #391 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #392 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #392 (line in Coconut source)
            return Just("true" if _coconut_case_x_15 else "false")  #392 (line in Coconut source)
        _coconut_case_item_3 = x  #393 (line in Coconut source)
        if _coconut.bool():  #393 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #393 (line in Coconut source)
            return Just(repr(_coconut_case_x_16))  #393 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #394 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #394 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #394 (line in Coconut source)
            return toJSONKey(_coconut_case_x_17.unwrap())  #394 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #395 (line in Coconut source)
        if _variant_base(type(_coconut_case_x_18)) is not None and _all_nullary(_variant_base(type(_coconut_case_x_18))):  #397 (line in Coconut source)
            return Just(type(_coconut_case_x_18).__name__)  #398 (line in Coconut source)
        return nothing  #399 (line in Coconut source)


else:  #381 (line in Coconut source)
    @_coconut_tco  #381 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Maybe[str]'})  #381 (line in Coconut source)
    def toJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #381 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #381 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #381 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #381 (line in Coconut source)
        while True:  #381 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #381 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #381 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #381 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #381 (line in Coconut source)
            if not _coconut_match_check_1:  #390 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #390 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #390 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #390 (line in Coconut source)
                    if not _coconut_match_kwargs:  #390 (line in Coconut source)
                        _coconut_match_check_1 = True  #390 (line in Coconut source)
                if _coconut_match_check_1:  #390 (line in Coconut source)
                    x = _coconut_match_set_name_x  #390 (line in Coconut source)
                    if (defines)(x, "__toJSONKey__"):  #390 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(method(x, "__toJSONKey__")())  #390 (line in Coconut source)
                    else:  #390 (line in Coconut source)
                        _coconut_match_check_1 = False  #390 (line in Coconut source)

            if not _coconut_match_check_1:  #391 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #391 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #391 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_32, str):  #391 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #391 (line in Coconut source)
                        if not _coconut_match_kwargs:  #391 (line in Coconut source)
                            _coconut_match_check_1 = True  #391 (line in Coconut source)
                if _coconut_match_check_1:  #391 (line in Coconut source)
                    x = _coconut_match_set_name_x  #391 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #391 (line in Coconut source)

            if not _coconut_match_check_1:  #392 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #392 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #392 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, bool):  #392 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #392 (line in Coconut source)
                        if not _coconut_match_kwargs:  #392 (line in Coconut source)
                            _coconut_match_check_1 = True  #392 (line in Coconut source)
                if _coconut_match_check_1:  #392 (line in Coconut source)
                    x = _coconut_match_set_name_x  #392 (line in Coconut source)

                    return _coconut_tail_call_of(Just)("true" if x else "false")  #392 (line in Coconut source)

            if not _coconut_match_check_1:  #393 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #393 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_34, (int, float)):  #393 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_1 = True  #393 (line in Coconut source)
                if _coconut_match_check_1:  #393 (line in Coconut source)
                    x = _coconut_match_set_name_x  #393 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(repr(x))  #393 (line in Coconut source)

            if not _coconut_match_check_1:  #394 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #394 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #394 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #394 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_35, Wrapper):  #394 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_1 = True  #394 (line in Coconut source)
                if _coconut_match_check_1:  #394 (line in Coconut source)
                    x = _coconut_match_set_name_x  #394 (line in Coconut source)

                    try:  #394 (line in Coconut source)
                        _coconut_tre_check_0 = toJSONKey is _coconut_recursive_func_1  #394 (line in Coconut source)
                    except _coconut.NameError:  #394 (line in Coconut source)
                        _coconut_tre_check_0 = False  #394 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #394 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x.unwrap())  #394 (line in Coconut source)
                        continue  #394 (line in Coconut source)
                    else:  #394 (line in Coconut source)
                        return _coconut_tail_call_of(toJSONKey)(x.unwrap())  #394 (line in Coconut source)


            if not _coconut_match_check_1:  #395 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #395 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #395 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #395 (line in Coconut source)
                    if not _coconut_match_kwargs:  #395 (line in Coconut source)
                        _coconut_match_check_1 = True  #395 (line in Coconut source)
                if _coconut_match_check_1:  #395 (line in Coconut source)
                    x = _coconut_match_set_name_x  #395 (line in Coconut source)
                    if _variant_base(type(x)) is not None and _all_nullary(_variant_base(type(x))):  #397 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(type(x).__name__)  #398 (line in Coconut source)
                    else:  #397 (line in Coconut source)
                        _coconut_match_check_1 = False  #395 (line in Coconut source)

            if not _coconut_match_check_1:  #399 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #399 (line in Coconut source)
                if _coconut_match_args_len == 1:  #399 (line in Coconut source)
                    if not _coconut_match_kwargs:  #399 (line in Coconut source)
                        _coconut_match_check_1 = True  #399 (line in Coconut source)
                if _coconut_match_check_1:  #399 (line in Coconut source)

                    return nothing  #399 (line in Coconut source)



            if _coconut_match_check_1 is False:  #381 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSONKey', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)
            return None  #381 (line in Coconut source)

    _coconut_recursive_func_1 = toJSONKey  #381 (line in Coconut source)



def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #402 (line in Coconut source)
    _coconut_where_keys_0 = (  #407 (line in Coconut source)
        (tuple)(  #410 (line in Coconut source)
        (map)(toJSONKey,  #409 (line in Coconut source)
        m.keys())))  #408 (line in Coconut source)


    return (Object(_coconut_frozendict({T.cast(T.Any, k).x: toJSON(v) for k, v in zip(_coconut_where_keys_0, m.values())}))  #403 (line in Coconut source)
        if all(((isinstance)(k, Just) for k in _coconut_where_keys_0))  #404 (line in Coconut source)
        else Array(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items()))))  #405 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #402 (line in Coconut source)


def _python_number(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float]:  #414 (line in Coconut source)
    return (float(n) if (isinstance)(n, Scientific) else n)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_number)  #414 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def _plain(v: Value, number: _coconut.typing.Callable[[T.Any], T.Any]=_python_number) -> T.Any:  #419 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #420 (line in Coconut source)
    _coconut_case_match_to_2 = v  #421 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #422 (line in Coconut source)
    if TYPE_CHECKING:  #422 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #422 (line in Coconut source)
        _coconut_match_set_name_items = _coconut_sentinel  #422 (line in Coconut source)
        items = _coconut_sentinel  #422 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Object):  #422 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Object and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Object, 'Object', 1)  #422 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #422 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_37[0]  #422 (line in Coconut source)
            _coconut_case_match_check_2 = True  #422 (line in Coconut source)
    if _coconut_case_match_check_2:  #422 (line in Coconut source)
        items = _coconut_match_set_name_items  #422 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #422 (line in Coconut source)
        return {k: _plain(item, number) for k, item in items.items()}  #423 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #424 (line in Coconut source)
        if TYPE_CHECKING:  #424 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #424 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut_sentinel  #424 (line in Coconut source)
            elems = _coconut_sentinel  #424 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Array):  #424 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Array and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Array, 'Array', 1)  #424 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #424 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_38[0]  #424 (line in Coconut source)
                _coconut_case_match_check_2 = True  #424 (line in Coconut source)
        if _coconut_case_match_check_2:  #424 (line in Coconut source)
            elems = _coconut_match_set_name_elems  #424 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #424 (line in Coconut source)
            return [_plain(e, number) for e in elems]  #425 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #426 (line in Coconut source)
        if TYPE_CHECKING:  #426 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #426 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #426 (line in Coconut source)
            text = _coconut_sentinel  #426 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, String):  #426 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is String and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, String, 'String', 1)  #426 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #426 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_39[0]  #426 (line in Coconut source)
                _coconut_case_match_check_2 = True  #426 (line in Coconut source)
        if _coconut_case_match_check_2:  #426 (line in Coconut source)
            text = _coconut_match_set_name_text  #426 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #426 (line in Coconut source)
            return text  #427 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #428 (line in Coconut source)
        if TYPE_CHECKING:  #428 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #428 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #428 (line in Coconut source)
            n = _coconut_sentinel  #428 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Number):  #428 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Number and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Number, 'Number', 1)  #428 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #428 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_40[0]  #428 (line in Coconut source)
                _coconut_case_match_check_2 = True  #428 (line in Coconut source)
        if _coconut_case_match_check_2:  #428 (line in Coconut source)
            n = _coconut_match_set_name_n  #428 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #428 (line in Coconut source)
            return _coconut_tail_call_of(number)(n)  #429 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #430 (line in Coconut source)
        if TYPE_CHECKING:  #430 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #430 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #430 (line in Coconut source)
            b = _coconut_sentinel  #430 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Bool):  #430 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is Bool and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, Bool, 'Bool', 1)  #430 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #430 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_41[0]  #430 (line in Coconut source)
                _coconut_case_match_check_2 = True  #430 (line in Coconut source)
        if _coconut_case_match_check_2:  #430 (line in Coconut source)
            b = _coconut_match_set_name_b  #430 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #430 (line in Coconut source)
            return b  #431 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #432 (line in Coconut source)
        return None  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #419 (line in Coconut source)


def _from_plain(x: T.Any) -> Value:  #436 (line in Coconut source)
    """The Value for json.loads's result."""  #437 (line in Coconut source)
    _coconut_case_match_to_3 = x  #438 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #439 (line in Coconut source)
    if TYPE_CHECKING:  #439 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #439 (line in Coconut source)
    if _coconut_case_match_to_3 is None:  #439 (line in Coconut source)
        _coconut_case_match_check_3 = True  #439 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #439 (line in Coconut source)
        return Null()  #440 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #441 (line in Coconut source)
        if TYPE_CHECKING:  #441 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #441 (line in Coconut source)
            assert x is not None  #441 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_3, bool, 'bool', 0) is not None)):  #441 (line in Coconut source)
            _coconut_case_match_check_3 = True  #441 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #441 (line in Coconut source)
            if TYPE_CHECKING:  #441 (line in Coconut source)
                assert _coconut.isinstance(x, bool)  #441 (line in Coconut source)
            return Bool(x)  #442 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #443 (line in Coconut source)
        if TYPE_CHECKING:  #443 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #443 (line in Coconut source)
            assert not _coconut.isinstance(x, bool)  #443 (line in Coconut source)
        _coconut_case_match_check_3 = True  #443 (line in Coconut source)
        if _coconut_case_match_check_3:  #443 (line in Coconut source)
            _coconut_case_match_check_3 = False  #443 (line in Coconut source)
            if not _coconut_case_match_check_3:  #443 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_3, int, 'int', 0) is not None)):  #443 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #443 (line in Coconut source)

            if not _coconut_case_match_check_3:  #443 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_3, float, 'float', 0) is not None)):  #443 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #443 (line in Coconut source)

            if not _coconut_case_match_check_3:  #443 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Scientific):  #443 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_3, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #443 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #443 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #443 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #443 (line in Coconut source)
            if TYPE_CHECKING:  #443 (line in Coconut source)
                assert _coconut.isinstance(x, (int, float, Scientific))  #443 (line in Coconut source)
            return Number(x)  #444 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #445 (line in Coconut source)
        if TYPE_CHECKING:  #445 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #445 (line in Coconut source)
            assert not _coconut.isinstance(x, (int, float, _coconut.unhandled_data_type(Scientific, 2)[0] or Scientific))  #445 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_3, str, 'str', 0) is not None)):  #445 (line in Coconut source)
            _coconut_case_match_check_3 = True  #445 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #445 (line in Coconut source)
            if TYPE_CHECKING:  #445 (line in Coconut source)
                assert _coconut.isinstance(x, str)  #445 (line in Coconut source)
            return String(x)  #446 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #447 (line in Coconut source)
        if TYPE_CHECKING:  #447 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #447 (line in Coconut source)
            assert not _coconut.isinstance(x, str)  #447 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, list)) and ((list is _coconut.list or _coconut_match_fields(_coconut_case_match_to_3, list, 'list', 0) is not None)):  #447 (line in Coconut source)
            _coconut_case_match_check_3 = True  #447 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #447 (line in Coconut source)
            if TYPE_CHECKING:  #447 (line in Coconut source)
                assert _coconut.isinstance(x, list)  #447 (line in Coconut source)
            return Array(tuple(map(_from_plain, x)))  #448 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #449 (line in Coconut source)
        if TYPE_CHECKING:  #449 (line in Coconut source)
            assert not _coconut.isinstance(x, list)  #449 (line in Coconut source)
        return Object(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #436 (line in Coconut source)


class _NeedsAllDigits(Exception):  #453 (line in Coconut source)
    """Raised for a Value with a number that json.dumps would write as a different one."""  #454 (line in Coconut source)


if TYPE_CHECKING:  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    def _plainest(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float, Scientific]:  #457 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #457 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #462 (line in Coconut source)
        if not (isinstance)(n, Scientific):  #460 (line in Coconut source)
            return n  #460 (line in Coconut source)
        # (up to the exponent that aeson writes an integer out in full for)
        if _coconut.isinstance(n, Scientific):  #462 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Scientific)(n))[1]  #462 (line in Coconut source)
            _coconut_case_n_0 = n  #462 (line in Coconut source)
            if e <= 1024 and isInteger(_coconut_case_n_0):  #462 (line in Coconut source)
                return int(_coconut_case_n_0)  #462 (line in Coconut source)
        _coconut_case_n_1 = _coconut_sentinel  #463 (line in Coconut source)
        return _simplest(_coconut_case_n_1)  #463 (line in Coconut source)


else:  #457 (line in Coconut source)
    @_coconut_tco  #457 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": '_coconut.typing.Union[int, float, Scientific]'})  #457 (line in Coconut source)
    def _plainest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #457 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #457 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #457 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #457 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #457 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #457 (line in Coconut source)
        if not _coconut_match_check_2:  #460 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #460 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #460 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #460 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_43  #460 (line in Coconut source)
                if not _coconut_match_kwargs:  #460 (line in Coconut source)
                    _coconut_match_check_2 = True  #460 (line in Coconut source)
            if _coconut_match_check_2:  #460 (line in Coconut source)
                n = _coconut_match_set_name_n  #460 (line in Coconut source)
                if not (isinstance)(n, Scientific):  #460 (line in Coconut source)

                    return n  #460 (line in Coconut source)

                else:  #460 (line in Coconut source)
                    _coconut_match_check_2 = False  #460 (line in Coconut source)

        if not _coconut_match_check_2:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #462 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #462 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #462 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Scientific):  #462 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_44  #462 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #462 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #462 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_45[1]  #462 (line in Coconut source)
                        if not _coconut_match_kwargs:  #462 (line in Coconut source)
                            _coconut_match_check_2 = True  #462 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #462 (line in Coconut source)
                        _coconut_match_check_2 = None  #462 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_44, Scientific, 'Scientific', 2, ())  #462 (line in Coconut source)
            if _coconut_match_check_2:  #462 (line in Coconut source)
                n = _coconut_match_set_name_n  #462 (line in Coconut source)
                e = _coconut_match_set_name_e  #462 (line in Coconut source)
                if e <= 1024 and isInteger(n):  #462 (line in Coconut source)

                    return int(n)  #462 (line in Coconut source)
                else:  #462 (line in Coconut source)
                    _coconut_match_check_2 = False  #462 (line in Coconut source)

        if not _coconut_match_check_2:  #463 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #463 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #463 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #463 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_46  #463 (line in Coconut source)
                if not _coconut_match_kwargs:  #463 (line in Coconut source)
                    _coconut_match_check_2 = True  #463 (line in Coconut source)
            if _coconut_match_check_2:  #463 (line in Coconut source)
                n = _coconut_match_set_name_n  #463 (line in Coconut source)

                return _coconut_tail_call_of(_simplest)(n)  #463 (line in Coconut source)



        if not _coconut_match_check_2:  #457 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plainest', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #457 (line in Coconut source)




def _dumpable(n: _coconut.typing.Union[int, float, Scientific]) -> T.Any:  #466 (line in Coconut source)
    """A number for json.dumps to write."""  #467 (line in Coconut source)
    plain = _plainest(n)  #468 (line in Coconut source)
    if (isinstance)(plain, Scientific):  #469 (line in Coconut source)
        raise _NeedsAllDigits()  #470 (line in Coconut source)
    return plain  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumpable)  #466 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def _dumps(v: Value, indent: _coconut.typing.Optional[int]) -> bytes:  #474 (line in Coconut source)
    try:  #475 (line in Coconut source)
        text = _json.dumps(_plain(v, _dumpable), **_style(indent))  #476 (line in Coconut source)
    except _NeedsAllDigits:  #477 (line in Coconut source)
        return _coconut_tail_call_of(_written(indent, "\n", v).encode)("utf-8")  #478 (line in Coconut source)
    return _coconut_tail_call_of(text.encode)("utf-8")  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumps)  #474 (line in Coconut source)


def _style(indent: _coconut.typing.Optional[int]) -> dict[str, T.Any]:  #482 (line in Coconut source)
    return {  #483 (line in Coconut source)
        "indent": indent,  #484 (line in Coconut source)
        "separators": (",", ":" if indent is None else ": "),  #485 (line in Coconut source)
        "ensure_ascii": False,  #486 (line in Coconut source)
        "allow_nan": False}  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style)  #482 (line in Coconut source)


if TYPE_CHECKING:  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    def _written(indent: _coconut.typing.Optional[int], margin: str, v: Value) -> str:  #491 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #491 (line in Coconut source)

        if _coconut.isinstance(v, Object):  #494 (line in Coconut source)
            items = v.items  #494 (line in Coconut source)
            if items:  #494 (line in Coconut source)
                colon = ":" if indent is None else ": "  #495 (line in Coconut source)
                inner = margin + " " * ((0 if indent is None else indent))  #496 (line in Coconut source)
                return _bracketed("{", "}", indent, margin, [  #497 (line in Coconut source)
                    _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item)  #498 (line in Coconut source)
                    for k, item in items.items()])  #499 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #501 (line in Coconut source)
            elems = v.elems  #501 (line in Coconut source)
            if elems:  #501 (line in Coconut source)
                return _bracketed(  #502 (line in Coconut source)
                    "[",  #503 (line in Coconut source)
                    "]",  #504 (line in Coconut source)
                    indent,  #505 (line in Coconut source)
                    margin,  #506 (line in Coconut source)
                    [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #507 (line in Coconut source)
        if _coconut.isinstance(v, Number):  #512 (line in Coconut source)
            n = v.n  #513 (line in Coconut source)
            if (isinstance)(_plainest(n), Scientific):  #513 (line in Coconut source)
                return formatScientific(Generic(), nothing, T.cast(T.Any, n))  #514 (line in Coconut source)
        return _json.dumps(_plain(v, _dumpable), **_style(indent))  #515 (line in Coconut source)


else:  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    @_coconut_match_params('0 indent, margin, v', {"indent": '_coconut.typing.Optional[int]', "margin": 'str', "v": 'Value', "return": 'str'})  #491 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #491 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #491 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #491 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #491 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #491 (line in Coconut source)
        if not _coconut_match_check_3:  #494 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #494 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #494 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #494 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #494 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Object):  #494 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Object and _coconut.len(_coconut_match_temp_47) == 1 else _coconut_match_data_fields(_coconut_match_temp_47, Object, 'Object', 1)  #494 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #494 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_48[0]  #494 (line in Coconut source)
                        if not _coconut_match_kwargs:  #494 (line in Coconut source)
                            _coconut_match_check_3 = True  #494 (line in Coconut source)
            if _coconut_match_check_3:  #494 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #494 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #494 (line in Coconut source)
                items = _coconut_match_set_name_items  #494 (line in Coconut source)
                if items:  #494 (line in Coconut source)

                    colon = ":" if indent is None else ": "  #495 (line in Coconut source)
                    inner = margin + " " * ((0 if indent is None else indent))  #496 (line in Coconut source)
                    return _coconut_tail_call_of(_bracketed)("{", "}", indent, margin, [  #497 (line in Coconut source)
                        _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item)  #498 (line in Coconut source)
                        for k, item in items.items()])  #499 (line in Coconut source)
                else:  #494 (line in Coconut source)
                    _coconut_match_check_3 = False  #494 (line in Coconut source)

        if not _coconut_match_check_3:  #501 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #501 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #501 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #501 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #501 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Array):  #501 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Array and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, Array, 'Array', 1)  #501 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #501 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_50[0]  #501 (line in Coconut source)
                        if not _coconut_match_kwargs:  #501 (line in Coconut source)
                            _coconut_match_check_3 = True  #501 (line in Coconut source)
            if _coconut_match_check_3:  #501 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #501 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #501 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #501 (line in Coconut source)
                if elems:  #501 (line in Coconut source)

                    return _coconut_tail_call_of(_bracketed)(  #502 (line in Coconut source)
                        "[",  #503 (line in Coconut source)
                        "]",  #504 (line in Coconut source)
                        indent,  #505 (line in Coconut source)
                        margin,  #506 (line in Coconut source)
                        [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #507 (line in Coconut source)
                else:  #501 (line in Coconut source)
                    _coconut_match_check_3 = False  #501 (line in Coconut source)

        if not _coconut_match_check_3:  #509 (line in Coconut source)
            if _coconut_match_args_len == 3:  #509 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #509 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Number):  #509 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Number and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, Number, 'Number', 1)  #509 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #509 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_52[0]  #509 (line in Coconut source)
                        if not _coconut_match_kwargs:  #509 (line in Coconut source)
                            _coconut_match_check_3 = True  #509 (line in Coconut source)
            if _coconut_match_check_3:  #509 (line in Coconut source)
                n = _coconut_match_set_name_n  #509 (line in Coconut source)
                if (isinstance)(_plainest(n), Scientific):  #513 (line in Coconut source)

                    return _coconut_tail_call_of(formatScientific)(Generic(), nothing, T.cast(T.Any, n))  #514 (line in Coconut source)
                else:  #513 (line in Coconut source)
                    _coconut_match_check_3 = False  #509 (line in Coconut source)

        if not _coconut_match_check_3:  #515 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("indent" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #515 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #515 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #515 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_53  #515 (line in Coconut source)
                if not _coconut_match_kwargs:  #515 (line in Coconut source)
                    _coconut_match_check_3 = True  #515 (line in Coconut source)
            if _coconut_match_check_3:  #515 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #515 (line in Coconut source)
                v = _coconut_match_set_name_v  #515 (line in Coconut source)

                return _coconut_tail_call_of(_json.dumps)(_plain(v, _dumpable), **_style(indent))  #515 (line in Coconut source)



        if _coconut_match_check_3 is False:  #491 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written', _coconut_match_args, _coconut_match_kwargs)  #491 (line in Coconut source)




def _bracketed(  #518 (line in Coconut source)
    start: str,  #519 (line in Coconut source)
    end: str,  #520 (line in Coconut source)
    indent: _coconut.typing.Optional[int],  #521 (line in Coconut source)
    margin: str,  #522 (line in Coconut source)
    items: T.List[str]  #523 (line in Coconut source)
    ) -> str:  #524 (line in Coconut source)
    _coconut_where_gap_0 = "" if indent is None else margin + " " * indent  #531 (line in Coconut source)


    return (  #525 (line in Coconut source)
        start  #526 (line in Coconut source)
        + f",{_coconut_where_gap_0}".join(["", *items])[1:]  #527 (line in Coconut source)
        + ("" if indent is None else margin)  #528 (line in Coconut source)
        + end)  #529 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #518 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #534 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #539 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), None)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #534 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #543 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), indent)  #548 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #543 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #554 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #554 (line in Coconut source)
    """
    data Result a = Error String | Success a
    """  #557 (line in Coconut source)
    __slots__ = ()  #554 (line in Coconut source)
    if TYPE_CHECKING:  #554 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #554 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #554 (line in Coconut source)
    else:  #554 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #554 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #554 (line in Coconut source)
if TYPE_CHECKING:  #558 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #558 (line in Coconut source)
        __match_args__ = ('msg',)  #558 (line in Coconut source)
        def __new__(cls, msg: 'str') -> 'Error[_coconut.typing.Any]':  #558 (line in Coconut source)
            raise _coconut.NotImplementedError()  #558 (line in Coconut source)
        @_coconut.property  #558 (line in Coconut source)
        def msg(self) -> 'str':  #558 (line in Coconut source)
            raise _coconut.NotImplementedError()  #558 (line in Coconut source)
else:  #558 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.NamedTuple("Error", [("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #558 (line in Coconut source)
        __slots__ = ()  #558 (line in Coconut source)
class Error(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Error[_coconut_typevar_A_0], _coconut.union_variant):  #558 (line in Coconut source)
    __slots__ = ()  #558 (line in Coconut source)
    _coconut_is_data = True  #558 (line in Coconut source)
    __match_args__ = ('msg',)  #558 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #558 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #558 (line in Coconut source)
    def __eq__(self, other):  #558 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #558 (line in Coconut source)
    def __hash__(self):  #558 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #558 (line in Coconut source)
    if not TYPE_CHECKING:  #558 (line in Coconut source)
        msg: str  #558 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #558 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #558 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #558 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #558 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #558 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #558 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #558 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #558 (line in Coconut source)
if TYPE_CHECKING:  #559 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #559 (line in Coconut source)
        __match_args__ = ('x',)  #559 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #559 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #559 (line in Coconut source)
        @_coconut.property  #559 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #559 (line in Coconut source)
            raise _coconut.NotImplementedError()  #559 (line in Coconut source)
else:  #559 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.NamedTuple("Success", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #559 (line in Coconut source)
        __slots__ = ()  #559 (line in Coconut source)
class Success(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_A_0], _coconut.union_variant):  #559 (line in Coconut source)
    __slots__ = ()  #559 (line in Coconut source)
    _coconut_is_data = True  #559 (line in Coconut source)
    __match_args__ = ('x',)  #559 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #559 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #559 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #559 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #559 (line in Coconut source)
    def __eq__(self, other):  #559 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #559 (line in Coconut source)
    def __hash__(self):  #559 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #559 (line in Coconut source)
    if not TYPE_CHECKING:  #559 (line in Coconut source)
        x: _coconut_typevar_A_0  #559 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #559 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #559 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #559 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #559 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #559 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #559 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #559 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #559 (line in Coconut source)


if TYPE_CHECKING:  #554 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]]  #554 (line in Coconut source)
else:  #554 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #554 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #554 (line in Coconut source)
    Result = _coconut_union_Result  #554 (line in Coconut source)

@_coconut_tco  #562 (line in Coconut source)
def _type_name(tp: T.Any) -> str:  #562 (line in Coconut source)
    if TYPE_CHECKING:  #563 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #563 (line in Coconut source)
    else:  #563 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #563 (line in Coconut source)
        if _coconut_tail_operand_0:  #563 (line in Coconut source)
            return _coconut_tail_operand_0  #563 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)("typing.", "")  #563 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #562 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #566 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #567 (line in Coconut source)
        f"parsing {tp_name} failed, expected {expected}, but encountered {_value_type_name(v)}")  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #566 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #572 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #573 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #577 (line in Coconut source)


    if (__coconut_none_coalesce_1__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None:  #574 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #574 (line in Coconut source)
            [r.x for r in _coconut_where_items_1])  #575 (line in Coconut source)
    return __coconut_none_coalesce_1__  #574 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #572 (line in Coconut source)


@_coconut_tco  #580 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #580 (line in Coconut source)
    # prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #582 (line in Coconut source)
        return _coconut_tail_call_of(Left)(path + _path_sep(result.x))  #582 (line in Coconut source)
    return result  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #580 (line in Coconut source)


def _path_sep(msg: str) -> str:  #585 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #585 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #589 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #594 (line in Coconut source)


    return (_coconut_where_origin_0 is Maybe  #590 (line in Coconut source)
        or _coconut_where_origin_0 is Just  #591 (line in Coconut source)
        or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp)))  #592 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #589 (line in Coconut source)


def _is_value_type(origin: T.Any) -> bool:  #597 (line in Coconut source)
    return origin is Value or (isinstance)(origin, type) and (issubclass)(origin, Value)  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_value_type)  #597 (line in Coconut source)


def _is_array_type(origin: T.Any) -> bool:  #601 (line in Coconut source)
    return origin is tuple or origin in _SEQUENCES or origin in _SETS  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array_type)  #601 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def _parse(tp: T.Any, v: Value) -> Either:  #605 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #606 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_0 = type_parts(tp)  #608 (line in Coconut source)


    return _coconut_tail_call_of(_parse_as)(_coconut_where_origin_1, _coconut_where_args_0, tp, v)  #607 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #605 (line in Coconut source)


if TYPE_CHECKING:  #611 (line in Coconut source)
    @_coconut_tco  #611 (line in Coconut source)
    def _parse_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, v: Value) -> Either:  #611 (line in Coconut source)
        """_parse, given tp's origin and args."""  #611 (line in Coconut source)

        _coconut_case_item_4 = origin  #614 (line in Coconut source)
        if _coconut.bool():  #615 (line in Coconut source)
            _coconut_case_origin_0 = _coconut_sentinel  #614 (line in Coconut source)
            return (Right(v)  #615 (line in Coconut source)
                if (isinstance)(v, _coconut_case_origin_0)  #616 (line in Coconut source)
                else _mismatch(_type_name(_coconut_case_origin_0), _coconut_case_origin_0.__name__, v))  #617 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #619 (line in Coconut source)
        if (defines)(_coconut_case_origin_1, "__parseJSON__"):  #624 (line in Coconut source)
            return method(_coconut_case_origin_1, "__parseJSON__")(v, *args)  #625 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #626 (line in Coconut source)
        if _coconut_case_origin_2 is T.Any or _coconut_case_origin_2 is object:  #626 (line in Coconut source)
            return Right(_plain(v))  #626 (line in Coconut source)
        if _coconut.isinstance(v, Null):  #627 (line in Coconut source)
            _coconut_case_origin_3 = _coconut_sentinel  #627 (line in Coconut source)
            _coconut_case_tp_0 = tp  #627 (line in Coconut source)
            if _coconut_case_origin_3 is type(None) or _coconut_case_tp_0 is None:  #627 (line in Coconut source)
                return Right(None)  #627 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_tp_1 = _coconut_case_v_0 = _coconut_sentinel  #628 (line in Coconut source)
        if _coconut_case_origin_4 is type(None) or _coconut_case_tp_1 is None:  #633 (line in Coconut source)
            return _mismatch("()", "Null", _coconut_case_v_0)  #634 (line in Coconut source)
        _coconut_case_item_5 = origin  #635 (line in Coconut source)
        if _coconut.isinstance(v, Bool) and _coconut.bool():  #635 (line in Coconut source)
            b = v.b  #635 (line in Coconut source)
            return Right(b)  #635 (line in Coconut source)
        _coconut_case_item_6 = origin  #636 (line in Coconut source)
        if _coconut.bool():  #636 (line in Coconut source)
            _coconut_case_v_1 = _coconut_sentinel  #636 (line in Coconut source)
            return _mismatch("Bool", "Bool", _coconut_case_v_1)  #636 (line in Coconut source)
        _coconut_case_item_7 = origin  #637 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #641 (line in Coconut source)
            _coconut_case_n_2 = v.n  #642 (line in Coconut source)
            if (isinstance)(_coconut_case_n_2, Scientific):  #642 (line in Coconut source)
                return _bounded(_coconut_case_n_2).__bind__(_parse_integral)  #643 (line in Coconut source)
        _coconut_case_item_8 = origin  #644 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #644 (line in Coconut source)
            _coconut_case_n_3 = _coconut_sentinel  #644 (line in Coconut source)
            if (isinstance)(_coconut_case_n_3, int) or _coconut_case_n_3.is_integer():  #644 (line in Coconut source)
                return Right(int(_coconut_case_n_3))  #644 (line in Coconut source)
        _coconut_case_item_9 = origin  #645 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #645 (line in Coconut source)
            m = _coconut_sentinel  #645 (line in Coconut source)
            return Left(  #645 (line in Coconut source)
                f"parsing Int failed, unexpected floating number {m}")  #646 (line in Coconut source)
        _coconut_case_item_10 = origin  #648 (line in Coconut source)
        if _coconut.bool():  #648 (line in Coconut source)
            _coconut_case_v_2 = _coconut_sentinel  #648 (line in Coconut source)
            return _mismatch("Int", "Number", _coconut_case_v_2)  #648 (line in Coconut source)
        _coconut_case_item_11 = origin  #649 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #649 (line in Coconut source)
            _coconut_case_f_0 = _coconut_sentinel  #649 (line in Coconut source)
            return Right(float(_coconut_case_f_0))  #649 (line in Coconut source)
        # (as toJSON writes the ones that JSON doesn't have)
        _coconut_case_item_12 = origin  #651 (line in Coconut source)
        if _coconut.isinstance(v, Null) and _coconut.bool():  #651 (line in Coconut source)
            return Right(float("nan"))  #651 (line in Coconut source)
        _coconut_case_item_13 = origin  #652 (line in Coconut source)
        if _coconut.isinstance(v, String) and (v.text == "+inf" or v.text == "-inf") and _coconut.bool():  #652 (line in Coconut source)
            s = _coconut_sentinel  #652 (line in Coconut source)
            return Right(float(s))  #652 (line in Coconut source)
        _coconut_case_item_14 = origin  #653 (line in Coconut source)
        if _coconut.bool():  #653 (line in Coconut source)
            _coconut_case_v_3 = _coconut_sentinel  #653 (line in Coconut source)
            return _mismatch("Double", "Number", _coconut_case_v_3)  #653 (line in Coconut source)
        _coconut_case_item_15 = origin  #654 (line in Coconut source)
        if _coconut.isinstance(v, String) and _coconut.bool():  #654 (line in Coconut source)
            text = v.text  #654 (line in Coconut source)
            return Right(text)  #654 (line in Coconut source)
        _coconut_case_item_16 = origin  #655 (line in Coconut source)
        if _coconut.bool():  #655 (line in Coconut source)
            _coconut_case_v_4 = _coconut_sentinel  #655 (line in Coconut source)
            return _mismatch("Text", "String", _coconut_case_v_4)  #655 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_v_5 = _coconut_sentinel  #656 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_5, int):  #656 (line in Coconut source)
            return _parse_int_type(_coconut_case_origin_5, _coconut_case_v_5)  #656 (line in Coconut source)
        if _coconut.bool():  #657 (line in Coconut source)
            _coconut_case_v_6 = _coconut_sentinel  #657 (line in Coconut source)
            return _parse_union(tp, args, _coconut_case_v_6)  #657 (line in Coconut source)
        if _coconut.isinstance(v, Null):  #658 (line in Coconut source)
            _coconut_case_origin_6 = _coconut_sentinel  #658 (line in Coconut source)
            if _coconut_case_origin_6 is Maybe or _coconut_case_origin_6 is Just:  #658 (line in Coconut source)
                return Right(nothing)  #658 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_v_7 = _coconut_sentinel  #659 (line in Coconut source)
        if _coconut_case_origin_7 is Maybe or _coconut_case_origin_7 is Just:  #664 (line in Coconut source)
            return (fmap)(Just, _parse(args[0] if args else T.Any, _coconut_case_v_7))  #665 (line in Coconut source)
        _coconut_case_item_17 = origin  #668 (line in Coconut source)
        if _coconut.isinstance(v, Object) and _coconut.bool():  #672 (line in Coconut source)
            _coconut_case_items_0 = v.items  #673 (line in Coconut source)
            if len(_coconut_case_items_0) == 1 and ("Left" in _coconut_case_items_0 or "Right" in _coconut_case_items_0):  #673 (line in Coconut source)
                return (_parse_either(args, _coconut_case_items_0))  #675 (line in Coconut source)
        _coconut_case_item_18 = origin  #677 (line in Coconut source)
        if _coconut.bool():  #677 (line in Coconut source)
            return Left(  #677 (line in Coconut source)
                'parsing Either failed, expected an object with a single property "Left" or "Right"')  #678 (line in Coconut source)
        _coconut_case_item_19 = origin  #680 (line in Coconut source)
        if _coconut.isinstance(v, Array) and _coconut.bool():  #684 (line in Coconut source)
            _coconut_case_origin_8 = _coconut_sentinel  #680 (line in Coconut source)
            _coconut_case_elems_0 = v.elems  #685 (line in Coconut source)
            return _parse_array(tp, _coconut_case_origin_8, args, _coconut_case_elems_0)  #685 (line in Coconut source)
        _coconut_case_item_20 = origin  #686 (line in Coconut source)
        if _coconut.bool():  #686 (line in Coconut source)
            _coconut_case_origin_9 = _coconut_case_v_8 = _coconut_sentinel  #686 (line in Coconut source)
            return _mismatch(_type_name(tp), "Array", _coconut_case_v_8)  #686 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #691 (line in Coconut source)
            _coconut_case_origin_10 = _coconut_case_items_1 = _coconut_sentinel  #687 (line in Coconut source)
            if _coconut_case_origin_10 in _MAPPINGS:  #692 (line in Coconut source)
                return _parse_mapping(args, _coconut_case_items_1)  #693 (line in Coconut source)
        # (keys that aren't text are written as an Array of pairs)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #695 (line in Coconut source)
        _coconut_case_item_21 = args  #695 (line in Coconut source)
        if _coconut.isinstance(v, Array) and _coconut.bool():  #699 (line in Coconut source)
            _coconut_case_origin_11 = _coconut_sentinel  #695 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #695 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 2  #695 (line in Coconut source)
            key_tp = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #695 (line in Coconut source)
            value_tp = _coconut_case_item_21[1]  # pyright: ignore[reportGeneralTypeIssues]  #695 (line in Coconut source)
            _coconut_case_elems_1 = v.elems  #699 (line in Coconut source)
            if _coconut_case_origin_11 in _MAPPINGS and key_tp not in (str, int):  #700 (line in Coconut source)
                return (fmap)(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(_coconut_case_elems_1)))  #702 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_case_v_9 = _coconut_sentinel  #703 (line in Coconut source)
        _coconut_case_tp_2 = tp  #703 (line in Coconut source)
        if _coconut_case_origin_12 in _MAPPINGS:  #708 (line in Coconut source)
            return _mismatch(_type_name(_coconut_case_tp_2), "Object", _coconut_case_v_9)  #709 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_case_args_0 = _coconut_case_v_10 = _coconut_sentinel  #710 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_13, Wrapper):  #715 (line in Coconut source)
            return (fmap)(_coconut_case_origin_13, _parse(_wrapped(_coconut_case_origin_13, _coconut_case_args_0), _coconut_case_v_10))  #716 (line in Coconut source)
        _coconut_case_v_11 = _coconut_sentinel  #717 (line in Coconut source)
        _coconut_case_tp_3 = tp  #717 (line in Coconut source)
        if _is_data(_coconut_case_tp_3):  #717 (line in Coconut source)
            return genericParseJSON(defaultOptions, _coconut_case_tp_3, _coconut_case_v_11)  #717 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_sentinel  #718 (line in Coconut source)
        raise TypeError("no FromJSON instance for " + _type_name(_coconut_case_tp_4))  #719 (line in Coconut source)


else:  #611 (line in Coconut source)
    @_coconut_tco  #611 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, v', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "v": 'Value', "return": 'Either'})  #611 (line in Coconut source)
    def _parse_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #611 (line in Coconut source)
        """_parse, given tp's origin and args."""  #611 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #611 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #611 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #611 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #611 (line in Coconut source)
        if not _coconut_match_check_4:  #614 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #614 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #614 (line in Coconut source)
                if (_is_value_type)(_coconut_match_args[0]):  #614 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #614 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #614 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_54  #614 (line in Coconut source)
                    if not _coconut_match_kwargs:  #614 (line in Coconut source)
                        _coconut_match_check_4 = True  #614 (line in Coconut source)
            if _coconut_match_check_4:  #614 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #614 (line in Coconut source)
                v = _coconut_match_set_name_v  #614 (line in Coconut source)

                if (isinstance)(v, origin):  #616 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(v)  #615 (line in Coconut source)
                return _coconut_tail_call_of(_mismatch)(_type_name(origin), origin.__name__, v)  #617 (line in Coconut source)

        if not _coconut_match_check_4:  #619 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #619 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #619 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #619 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #619 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #619 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_55  #619 (line in Coconut source)
                if not _coconut_match_kwargs:  #619 (line in Coconut source)
                    _coconut_match_check_4 = True  #619 (line in Coconut source)
            if _coconut_match_check_4:  #619 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #619 (line in Coconut source)
                args = _coconut_match_set_name_args  #619 (line in Coconut source)
                v = _coconut_match_set_name_v  #619 (line in Coconut source)
                if (defines)(origin, "__parseJSON__"):  #624 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseJSON__"))(v, *args)  #625 (line in Coconut source)
                else:  #624 (line in Coconut source)
                    _coconut_match_check_4 = False  #619 (line in Coconut source)

        if not _coconut_match_check_4:  #626 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #626 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #626 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #626 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #626 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_56  #626 (line in Coconut source)
                if not _coconut_match_kwargs:  #626 (line in Coconut source)
                    _coconut_match_check_4 = True  #626 (line in Coconut source)
            if _coconut_match_check_4:  #626 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #626 (line in Coconut source)
                v = _coconut_match_set_name_v  #626 (line in Coconut source)
                if origin is T.Any or origin is object:  #626 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_plain(v))  #626 (line in Coconut source)
                else:  #626 (line in Coconut source)
                    _coconut_match_check_4 = False  #626 (line in Coconut source)

        if not _coconut_match_check_4:  #627 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #627 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #627 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #627 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #627 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[3]  #627 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Null):  #627 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is Null and _coconut.len(_coconut_match_temp_57) == 0 else _coconut_match_data_fields(_coconut_match_temp_57, Null, 'Null', 0)  #627 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #627 (line in Coconut source)
                        if not _coconut_match_kwargs:  #627 (line in Coconut source)
                            _coconut_match_check_4 = True  #627 (line in Coconut source)
            if _coconut_match_check_4:  #627 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #627 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #627 (line in Coconut source)
                if origin is type(None) or tp is None:  #627 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #627 (line in Coconut source)
                else:  #627 (line in Coconut source)
                    _coconut_match_check_4 = False  #627 (line in Coconut source)

        if not _coconut_match_check_4:  #628 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #628 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #628 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #628 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #628 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #628 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_59  #628 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_60  #628 (line in Coconut source)
                if not _coconut_match_kwargs:  #628 (line in Coconut source)
                    _coconut_match_check_4 = True  #628 (line in Coconut source)
            if _coconut_match_check_4:  #628 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #628 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #628 (line in Coconut source)
                v = _coconut_match_set_name_v  #628 (line in Coconut source)
                if origin is type(None) or tp is None:  #633 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("()", "Null", v)  #634 (line in Coconut source)
                else:  #633 (line in Coconut source)
                    _coconut_match_check_4 = False  #628 (line in Coconut source)

        if not _coconut_match_check_4:  #635 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #635 (line in Coconut source)
            if _coconut_match_args_len == 4:  #635 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #635 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[3]  #635 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, Bool):  #635 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is Bool and _coconut.len(_coconut_match_temp_61) == 1 else _coconut_match_data_fields(_coconut_match_temp_61, Bool, 'Bool', 1)  #635 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #635 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_62[0]  #635 (line in Coconut source)
                            if not _coconut_match_kwargs:  #635 (line in Coconut source)
                                _coconut_match_check_4 = True  #635 (line in Coconut source)
            if _coconut_match_check_4:  #635 (line in Coconut source)
                b = _coconut_match_set_name_b  #635 (line in Coconut source)

                return _coconut_tail_call_of(Right)(b)  #635 (line in Coconut source)

        if not _coconut_match_check_4:  #636 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #636 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #636 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #636 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #636 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_63  #636 (line in Coconut source)
                    if not _coconut_match_kwargs:  #636 (line in Coconut source)
                        _coconut_match_check_4 = True  #636 (line in Coconut source)
            if _coconut_match_check_4:  #636 (line in Coconut source)
                v = _coconut_match_set_name_v  #636 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Bool", "Bool", v)  #636 (line in Coconut source)

        if not _coconut_match_check_4:  #637 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #637 (line in Coconut source)
            if _coconut_match_args_len == 4:  #637 (line in Coconut source)
                if _coconut_match_args[0] == int:  #637 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[3]  #637 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Number):  #637 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is Number and _coconut.len(_coconut_match_temp_64) == 1 else _coconut_match_data_fields(_coconut_match_temp_64, Number, 'Number', 1)  #637 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #637 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_65[0]  #637 (line in Coconut source)
                            if not _coconut_match_kwargs:  #637 (line in Coconut source)
                                _coconut_match_check_4 = True  #637 (line in Coconut source)
            if _coconut_match_check_4:  #637 (line in Coconut source)
                n = _coconut_match_set_name_n  #637 (line in Coconut source)
                if (isinstance)(n, Scientific):  #642 (line in Coconut source)

                    return _coconut_tail_call_of(_bounded(n).__bind__)(_parse_integral)  #643 (line in Coconut source)
                else:  #642 (line in Coconut source)
                    _coconut_match_check_4 = False  #637 (line in Coconut source)

        if not _coconut_match_check_4:  #644 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #644 (line in Coconut source)
            if _coconut_match_args_len == 4:  #644 (line in Coconut source)
                if _coconut_match_args[0] == int:  #644 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[3]  #644 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_66, Number):  #644 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is Number and _coconut.len(_coconut_match_temp_66) == 1 else _coconut_match_data_fields(_coconut_match_temp_66, Number, 'Number', 1)  #644 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #644 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_67[0]  #644 (line in Coconut source)
                            if not _coconut_match_kwargs:  #644 (line in Coconut source)
                                _coconut_match_check_4 = True  #644 (line in Coconut source)
            if _coconut_match_check_4:  #644 (line in Coconut source)
                n = _coconut_match_set_name_n  #644 (line in Coconut source)
                if (isinstance)(n, int) or n.is_integer():  #644 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(int(n))  #644 (line in Coconut source)
                else:  #644 (line in Coconut source)
                    _coconut_match_check_4 = False  #644 (line in Coconut source)

        if not _coconut_match_check_4:  #645 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #645 (line in Coconut source)
            if _coconut_match_args_len == 4:  #645 (line in Coconut source)
                if _coconut_match_args[0] == int:  #645 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[3]  #645 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_68, Number):  #645 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is Number and _coconut.len(_coconut_match_temp_68) == 1 else _coconut_match_data_fields(_coconut_match_temp_68, Number, 'Number', 1)  #645 (line in Coconut source)
                        if _coconut_match_temp_69 is not None:  #645 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_69[0]  #645 (line in Coconut source)
                            if not _coconut_match_kwargs:  #645 (line in Coconut source)
                                _coconut_match_check_4 = True  #645 (line in Coconut source)
            if _coconut_match_check_4:  #645 (line in Coconut source)
                m = _coconut_match_set_name_m  #645 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #645 (line in Coconut source)
                    f"parsing Int failed, unexpected floating number {m}")  #646 (line in Coconut source)

        if not _coconut_match_check_4:  #648 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #648 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #648 (line in Coconut source)
                if _coconut_match_args[0] == int:  #648 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #648 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_70  #648 (line in Coconut source)
                    if not _coconut_match_kwargs:  #648 (line in Coconut source)
                        _coconut_match_check_4 = True  #648 (line in Coconut source)
            if _coconut_match_check_4:  #648 (line in Coconut source)
                v = _coconut_match_set_name_v  #648 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Int", "Number", v)  #648 (line in Coconut source)

        if not _coconut_match_check_4:  #649 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #649 (line in Coconut source)
            if _coconut_match_args_len == 4:  #649 (line in Coconut source)
                if _coconut_match_args[0] == float:  #649 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[3]  #649 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Number):  #649 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Number and _coconut.len(_coconut_match_temp_71) == 1 else _coconut_match_data_fields(_coconut_match_temp_71, Number, 'Number', 1)  #649 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #649 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_72[0]  #649 (line in Coconut source)
                            if not _coconut_match_kwargs:  #649 (line in Coconut source)
                                _coconut_match_check_4 = True  #649 (line in Coconut source)
            if _coconut_match_check_4:  #649 (line in Coconut source)
                f = _coconut_match_set_name_f  #649 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(f))  #649 (line in Coconut source)


        if not _coconut_match_check_4:  #651 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #651 (line in Coconut source)
            if _coconut_match_args_len == 4:  #651 (line in Coconut source)
                if _coconut_match_args[0] == float:  #651 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[3]  #651 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Null):  #651 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Null and _coconut.len(_coconut_match_temp_73) == 0 else _coconut_match_data_fields(_coconut_match_temp_73, Null, 'Null', 0)  #651 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #651 (line in Coconut source)
                            if not _coconut_match_kwargs:  #651 (line in Coconut source)
                                _coconut_match_check_4 = True  #651 (line in Coconut source)
            if _coconut_match_check_4:  #651 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float("nan"))  #651 (line in Coconut source)

        if not _coconut_match_check_4:  #652 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #652 (line in Coconut source)
            if _coconut_match_args_len == 4:  #652 (line in Coconut source)
                if _coconut_match_args[0] == float:  #652 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[3]  #652 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_75, String):  #652 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is String and _coconut.len(_coconut_match_temp_75) == 1 else _coconut_match_data_fields(_coconut_match_temp_75, String, 'String', 1)  #652 (line in Coconut source)
                        if _coconut_match_temp_76 is not None:  #652 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_76[0]  #652 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut_match_temp_76[0]  #652 (line in Coconut source)
                            if not _coconut_match_kwargs:  #652 (line in Coconut source)
                                _coconut_match_check_4 = True  #652 (line in Coconut source)
            if _coconut_match_check_4:  #652 (line in Coconut source)
                _coconut_match_check_4 = False  #652 (line in Coconut source)
                if not _coconut_match_check_4:  #652 (line in Coconut source)
                    if _coconut_match_temp_77 == "+inf":  #652 (line in Coconut source)
                        _coconut_match_check_4 = True  #652 (line in Coconut source)

                if not _coconut_match_check_4:  #652 (line in Coconut source)
                    if _coconut_match_temp_77 == "-inf":  #652 (line in Coconut source)
                        _coconut_match_check_4 = True  #652 (line in Coconut source)

            if _coconut_match_check_4:  #652 (line in Coconut source)
                s = _coconut_match_set_name_s  #652 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(s))  #652 (line in Coconut source)

        if not _coconut_match_check_4:  #653 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #653 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #653 (line in Coconut source)
                if _coconut_match_args[0] == float:  #653 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #653 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_78  #653 (line in Coconut source)
                    if not _coconut_match_kwargs:  #653 (line in Coconut source)
                        _coconut_match_check_4 = True  #653 (line in Coconut source)
            if _coconut_match_check_4:  #653 (line in Coconut source)
                v = _coconut_match_set_name_v  #653 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #653 (line in Coconut source)

        if not _coconut_match_check_4:  #654 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #654 (line in Coconut source)
            if _coconut_match_args_len == 4:  #654 (line in Coconut source)
                if _coconut_match_args[0] == str:  #654 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_args[3]  #654 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_79, String):  #654 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is String and _coconut.len(_coconut_match_temp_79) == 1 else _coconut_match_data_fields(_coconut_match_temp_79, String, 'String', 1)  #654 (line in Coconut source)
                        if _coconut_match_temp_80 is not None:  #654 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_80[0]  #654 (line in Coconut source)
                            if not _coconut_match_kwargs:  #654 (line in Coconut source)
                                _coconut_match_check_4 = True  #654 (line in Coconut source)
            if _coconut_match_check_4:  #654 (line in Coconut source)
                text = _coconut_match_set_name_text  #654 (line in Coconut source)

                return _coconut_tail_call_of(Right)(text)  #654 (line in Coconut source)

        if not _coconut_match_check_4:  #655 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #655 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #655 (line in Coconut source)
                if _coconut_match_args[0] == str:  #655 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #655 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_81  #655 (line in Coconut source)
                    if not _coconut_match_kwargs:  #655 (line in Coconut source)
                        _coconut_match_check_4 = True  #655 (line in Coconut source)
            if _coconut_match_check_4:  #655 (line in Coconut source)
                v = _coconut_match_set_name_v  #655 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #655 (line in Coconut source)

        if not _coconut_match_check_4:  #656 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #656 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #656 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #656 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #656 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_82  #656 (line in Coconut source)
                if not _coconut_match_kwargs:  #656 (line in Coconut source)
                    _coconut_match_check_4 = True  #656 (line in Coconut source)
            if _coconut_match_check_4:  #656 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #656 (line in Coconut source)
                v = _coconut_match_set_name_v  #656 (line in Coconut source)
                if (_is_subclass)(origin, int):  #656 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_int_type)(origin, v)  #656 (line in Coconut source)
                else:  #656 (line in Coconut source)
                    _coconut_match_check_4 = False  #656 (line in Coconut source)

        if not _coconut_match_check_4:  #657 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #657 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #657 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #657 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #657 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #657 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #657 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_83  #657 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_84  #657 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_85  #657 (line in Coconut source)
                    if not _coconut_match_kwargs:  #657 (line in Coconut source)
                        _coconut_match_check_4 = True  #657 (line in Coconut source)
            if _coconut_match_check_4:  #657 (line in Coconut source)
                args = _coconut_match_set_name_args  #657 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #657 (line in Coconut source)
                v = _coconut_match_set_name_v  #657 (line in Coconut source)

                return _coconut_tail_call_of(_parse_union)(tp, args, v)  #657 (line in Coconut source)

        if not _coconut_match_check_4:  #658 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #658 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #658 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #658 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[3]  #658 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, Null):  #658 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_temp_86 if _coconut_type(_coconut_match_temp_86) is Null and _coconut.len(_coconut_match_temp_86) == 0 else _coconut_match_data_fields(_coconut_match_temp_86, Null, 'Null', 0)  #658 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #658 (line in Coconut source)
                        if not _coconut_match_kwargs:  #658 (line in Coconut source)
                            _coconut_match_check_4 = True  #658 (line in Coconut source)
            if _coconut_match_check_4:  #658 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #658 (line in Coconut source)
                if origin is Maybe or origin is Just:  #658 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #658 (line in Coconut source)
                else:  #658 (line in Coconut source)
                    _coconut_match_check_4 = False  #658 (line in Coconut source)

        if not _coconut_match_check_4:  #659 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #659 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #659 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #659 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #659 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #659 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_88  #659 (line in Coconut source)
                if not _coconut_match_kwargs:  #659 (line in Coconut source)
                    _coconut_match_check_4 = True  #659 (line in Coconut source)
            if _coconut_match_check_4:  #659 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #659 (line in Coconut source)
                args = _coconut_match_set_name_args  #659 (line in Coconut source)
                v = _coconut_match_set_name_v  #659 (line in Coconut source)
                if origin is Maybe or origin is Just:  #664 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Just, _parse(args[0] if args else T.Any, v))  #665 (line in Coconut source)
                else:  #664 (line in Coconut source)
                    _coconut_match_check_4 = False  #659 (line in Coconut source)

        if not _coconut_match_check_4:  #668 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #668 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #668 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #668 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #668 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_args[3]  #668 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_89, Object):  #668 (line in Coconut source)
                        _coconut_match_temp_90 = _coconut_match_temp_89 if _coconut_type(_coconut_match_temp_89) is Object and _coconut.len(_coconut_match_temp_89) == 1 else _coconut_match_data_fields(_coconut_match_temp_89, Object, 'Object', 1)  #668 (line in Coconut source)
                        if _coconut_match_temp_90 is not None:  #668 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_90[0]  #668 (line in Coconut source)
                            if not _coconut_match_kwargs:  #668 (line in Coconut source)
                                _coconut_match_check_4 = True  #668 (line in Coconut source)
            if _coconut_match_check_4:  #668 (line in Coconut source)
                args = _coconut_match_set_name_args  #668 (line in Coconut source)
                items = _coconut_match_set_name_items  #668 (line in Coconut source)
                if len(items) == 1 and ("Left" in items or "Right" in items):  #673 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_either)(args, items)  #675 (line in Coconut source)
                else:  #673 (line in Coconut source)
                    _coconut_match_check_4 = False  #668 (line in Coconut source)

        if not _coconut_match_check_4:  #677 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #677 (line in Coconut source)
            if _coconut_match_args_len == 4:  #677 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #677 (line in Coconut source)
                    if not _coconut_match_kwargs:  #677 (line in Coconut source)
                        _coconut_match_check_4 = True  #677 (line in Coconut source)
            if _coconut_match_check_4:  #677 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #677 (line in Coconut source)
                    'parsing Either failed, expected an object with a single property "Left" or "Right"')  #678 (line in Coconut source)

        if not _coconut_match_check_4:  #680 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #680 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #680 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #680 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #680 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #680 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[2]  #680 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_args[3]  #680 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_91, Array):  #680 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut_match_temp_91 if _coconut_type(_coconut_match_temp_91) is Array and _coconut.len(_coconut_match_temp_91) == 1 else _coconut_match_data_fields(_coconut_match_temp_91, Array, 'Array', 1)  #680 (line in Coconut source)
                        if _coconut_match_temp_92 is not None:  #680 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_92[0]  #680 (line in Coconut source)
                            if not _coconut_match_kwargs:  #680 (line in Coconut source)
                                _coconut_match_check_4 = True  #680 (line in Coconut source)
            if _coconut_match_check_4:  #680 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #680 (line in Coconut source)
                args = _coconut_match_set_name_args  #680 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #680 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #680 (line in Coconut source)

                return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #685 (line in Coconut source)

        if not _coconut_match_check_4:  #686 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #686 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #686 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #686 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #686 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #686 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #686 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_93  #686 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_94  #686 (line in Coconut source)
                    if not _coconut_match_kwargs:  #686 (line in Coconut source)
                        _coconut_match_check_4 = True  #686 (line in Coconut source)
            if _coconut_match_check_4:  #686 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #686 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #686 (line in Coconut source)
                v = _coconut_match_set_name_v  #686 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #686 (line in Coconut source)

        if not _coconut_match_check_4:  #687 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #687 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #687 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #687 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #687 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[3]  #687 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, Object):  #687 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_temp_95 if _coconut_type(_coconut_match_temp_95) is Object and _coconut.len(_coconut_match_temp_95) == 1 else _coconut_match_data_fields(_coconut_match_temp_95, Object, 'Object', 1)  #687 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #687 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_96[0]  #687 (line in Coconut source)
                        if not _coconut_match_kwargs:  #687 (line in Coconut source)
                            _coconut_match_check_4 = True  #687 (line in Coconut source)
            if _coconut_match_check_4:  #687 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #687 (line in Coconut source)
                args = _coconut_match_set_name_args  #687 (line in Coconut source)
                items = _coconut_match_set_name_items  #687 (line in Coconut source)
                if origin in _MAPPINGS:  #692 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #693 (line in Coconut source)

                else:  #692 (line in Coconut source)
                    _coconut_match_check_4 = False  #687 (line in Coconut source)

        if not _coconut_match_check_4:  #695 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #695 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #695 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #695 (line in Coconut source)
                _coconut_match_temp_97 = _coconut_match_args[1]  #695 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[3]  #695 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list) or _coconut.isinstance(_coconut_match_temp_97, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_97) == 2) and (  #695 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_98, Array)):  #698 (line in Coconut source)
                    _coconut_match_set_name_key_tp = _coconut_match_temp_97[0]  #695 (line in Coconut source)
                    _coconut_match_set_name_value_tp = _coconut_match_temp_97[1]  #695 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_temp_98 if _coconut_type(_coconut_match_temp_98) is Array and _coconut.len(_coconut_match_temp_98) == 1 else _coconut_match_data_fields(_coconut_match_temp_98, Array, 'Array', 1)  #695 (line in Coconut source)
                    if _coconut_match_temp_99 is not None:  #695 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_99[0]  #695 (line in Coconut source)
                        if not _coconut_match_kwargs:  #695 (line in Coconut source)
                            _coconut_match_check_4 = True  #695 (line in Coconut source)
            if _coconut_match_check_4:  #695 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #695 (line in Coconut source)
                key_tp = _coconut_match_set_name_key_tp  #695 (line in Coconut source)
                value_tp = _coconut_match_set_name_value_tp  #695 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #695 (line in Coconut source)
                if origin in _MAPPINGS and key_tp not in (str, int):  #700 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_97, _coconut.str_like_types)):  #695 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (key_tp, value_tp), _, Array(elems), if origin in _MAPPINGS and key_tp not in (str, int))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #695 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(elems)))  #702 (line in Coconut source)
                else:  #700 (line in Coconut source)
                    _coconut_match_check_4 = False  #695 (line in Coconut source)

        if not _coconut_match_check_4:  #703 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #703 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #703 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #703 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #703 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #703 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_100  #703 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_101  #703 (line in Coconut source)
                if not _coconut_match_kwargs:  #703 (line in Coconut source)
                    _coconut_match_check_4 = True  #703 (line in Coconut source)
            if _coconut_match_check_4:  #703 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #703 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #703 (line in Coconut source)
                v = _coconut_match_set_name_v  #703 (line in Coconut source)
                if origin in _MAPPINGS:  #708 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #709 (line in Coconut source)
                else:  #708 (line in Coconut source)
                    _coconut_match_check_4 = False  #703 (line in Coconut source)

        if not _coconut_match_check_4:  #710 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #710 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #710 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #710 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #710 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #710 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_102  #710 (line in Coconut source)
                if not _coconut_match_kwargs:  #710 (line in Coconut source)
                    _coconut_match_check_4 = True  #710 (line in Coconut source)
            if _coconut_match_check_4:  #710 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #710 (line in Coconut source)
                args = _coconut_match_set_name_args  #710 (line in Coconut source)
                v = _coconut_match_set_name_v  #710 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #715 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin, _parse(_wrapped(origin, args), v))  #716 (line in Coconut source)
                else:  #715 (line in Coconut source)
                    _coconut_match_check_4 = False  #710 (line in Coconut source)

        if not _coconut_match_check_4:  #717 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #717 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #717 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #717 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #717 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_103  #717 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_104  #717 (line in Coconut source)
                if not _coconut_match_kwargs:  #717 (line in Coconut source)
                    _coconut_match_check_4 = True  #717 (line in Coconut source)
            if _coconut_match_check_4:  #717 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #717 (line in Coconut source)
                v = _coconut_match_set_name_v  #717 (line in Coconut source)
                if _is_data(tp):  #717 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseJSON)(defaultOptions, tp, v)  #717 (line in Coconut source)
                else:  #717 (line in Coconut source)
                    _coconut_match_check_4 = False  #717 (line in Coconut source)

        if not _coconut_match_check_4:  #718 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #718 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #718 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #718 (line in Coconut source)
                if not _coconut_match_kwargs:  #718 (line in Coconut source)
                    _coconut_match_check_4 = True  #718 (line in Coconut source)
            if _coconut_match_check_4:  #718 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #718 (line in Coconut source)

                raise TypeError("no FromJSON instance for " + _type_name(tp))  #719 (line in Coconut source)



        if _coconut_match_check_4 is False:  #611 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as', _coconut_match_args, _coconut_match_kwargs)  #611 (line in Coconut source)




def _is_subclass(origin: T.Any, cls: type) -> bool:  #722 (line in Coconut source)
    return ((isinstance)(origin, type) and (issubclass)(origin, cls))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #722 (line in Coconut source)


def _wrapped(newtype: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #727 (line in Coconut source)
    """The type that a newtype wraps."""  #728 (line in Coconut source)
    return (  #729 (line in Coconut source)
        (next)(  #732 (line in Coconut source)
        (iter)(  #731 (line in Coconut source)
        field_types(newtype, args).values())))  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #727 (line in Coconut source)


def _is_data(tp: T.Any) -> bool:  #736 (line in Coconut source)
    """Whether tp is a data type or a union."""  #737 (line in Coconut source)
    _coconut_where_origin_2 = type_parts(tp)[0]  #741 (line in Coconut source)


    return (  #738 (line in Coconut source)
        (hasattr)(_coconut_where_origin_2, "_fields") or (isinstance)(_coconut_where_origin_2, type) and bool(_cases(_coconut_where_origin_2)))  #739 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #736 (line in Coconut source)


if TYPE_CHECKING:  #744 (line in Coconut source)
    @_coconut_tco  #744 (line in Coconut source)
    def _bounded(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _coconut.Union[int, float, Scientific]]:  #744 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #744 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #747 (line in Coconut source)
        if _coconut.isinstance(n, Scientific):  #747 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Scientific)(n))[1]  #747 (line in Coconut source)
            if abs(e) > 1024:  #747 (line in Coconut source)
                return Left(  #747 (line in Coconut source)
                    f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #748 (line in Coconut source)
        return Right(n)  #750 (line in Coconut source)


else:  #744 (line in Coconut source)
    @_coconut_tco  #744 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _coconut.Union[int, float, Scientific]]'})  #744 (line in Coconut source)
    def _bounded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #744 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #744 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #744 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #744 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #744 (line in Coconut source)
        if not _coconut_match_check_5:  #747 (line in Coconut source)
            if _coconut_match_args_len == 1:  #747 (line in Coconut source)
                _coconut_match_temp_105 = _coconut_match_args[0]  #747 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_105, Scientific):  #747 (line in Coconut source)
                    _coconut_match_temp_106 = _coconut_match_fields(_coconut_match_temp_105, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #747 (line in Coconut source)
                    if _coconut_match_temp_106 is not None:  #747 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_106[1]  #747 (line in Coconut source)
                        if not _coconut_match_kwargs:  #747 (line in Coconut source)
                            _coconut_match_check_5 = True  #747 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_106 is None:  #747 (line in Coconut source)
                        _coconut_match_check_5 = None  #747 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_105, Scientific, 'Scientific', 2, ())  #747 (line in Coconut source)
            if _coconut_match_check_5:  #747 (line in Coconut source)
                e = _coconut_match_set_name_e  #747 (line in Coconut source)
                if abs(e) > 1024:  #747 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #747 (line in Coconut source)
                        f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #748 (line in Coconut source)
                else:  #747 (line in Coconut source)
                    _coconut_match_check_5 = False  #747 (line in Coconut source)

        if not _coconut_match_check_5:  #750 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #750 (line in Coconut source)
                _coconut_match_temp_107 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #750 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_107  #750 (line in Coconut source)
                if not _coconut_match_kwargs:  #750 (line in Coconut source)
                    _coconut_match_check_5 = True  #750 (line in Coconut source)
            if _coconut_match_check_5:  #750 (line in Coconut source)
                n = _coconut_match_set_name_n  #750 (line in Coconut source)

                return _coconut_tail_call_of(Right)(n)  #750 (line in Coconut source)



        if not _coconut_match_check_5:  #744 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_2)  #744 (line in Coconut source)




@_coconut_tco  #753 (line in Coconut source)
def _parse_integral(n: T.Any) -> Either:  #753 (line in Coconut source)
    if isInteger(n):  #755 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(n))  #754 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"parsing Int failed, unexpected floating number {n}")  #756 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_integral)  #753 (line in Coconut source)


if TYPE_CHECKING:  #760 (line in Coconut source)
    @_coconut_tco  #760 (line in Coconut source)
    def _exact(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _Fraction]:  #760 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #760 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(Scientific, _coconut.typing.cast(Scientific, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #763 (line in Coconut source)
        if _coconut.is_instance(n, _coconut_case_instance_6):  #763 (line in Coconut source)
            _coconut_case_n_4 = n  #763 (line in Coconut source)
            return (fmap)(_Fraction, _bounded(_coconut_case_n_4))  #763 (line in Coconut source)
        return Right(_Fraction(str(n)))  #764 (line in Coconut source)


else:  #760 (line in Coconut source)
    @_coconut_tco  #760 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _Fraction]'})  #760 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #760 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #760 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #760 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #760 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #760 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #760 (line in Coconut source)
        if not _coconut_match_check_6:  #763 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #763 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #763 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #763 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_108, Scientific):  #763 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_108  #763 (line in Coconut source)
                    if not _coconut_match_kwargs:  #763 (line in Coconut source)
                        _coconut_match_check_6 = True  #763 (line in Coconut source)
            if _coconut_match_check_6:  #763 (line in Coconut source)
                n = _coconut_match_set_name_n  #763 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_Fraction, _bounded(n))  #763 (line in Coconut source)

        if not _coconut_match_check_6:  #764 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #764 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #764 (line in Coconut source)
                _coconut_match_temp_109 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #764 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_109  #764 (line in Coconut source)
                if not _coconut_match_kwargs:  #764 (line in Coconut source)
                    _coconut_match_check_6 = True  #764 (line in Coconut source)
            if _coconut_match_check_6:  #764 (line in Coconut source)
                n = _coconut_match_set_name_n  #764 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(str(n)))  #764 (line in Coconut source)



        if _coconut_match_check_6 is False:  #760 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact', _coconut_match_args, _coconut_match_kwargs)  #760 (line in Coconut source)




@_coconut_tco  #767 (line in Coconut source)
def _parse_int_type(tp: T.Any, v: Value) -> Either:  #767 (line in Coconut source)
    """Natural, or one of the sized integers of Data.Int and Data.Word."""  #768 (line in Coconut source)
    return _coconut_tail_call_of(_parse(int, v).__bind__)(lambda n:  #769 (line in Coconut source)
        (lambda x: (  #770 (line in Coconut source)
            Right(x) if x is not None and int(x) == n  #771 (line in Coconut source)
            else Left(f"parsing {tp.__name__} failed, value is out of range: {n}")))(  #772 (line in Coconut source)
        (safe_call(tp, n)).result_or(None)))  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_int_type)  #767 (line in Coconut source)


@_coconut_tco  #777 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #777 (line in Coconut source)
    """The first type that v can be, or else the error of the one that got the furthest into it."""  #778 (line in Coconut source)
    _coconut_where_results_0 = reiterable((_parse(a, v) for a in args))  #784 (line in Coconut source)


    if (__coconut_none_coalesce_2__ := next((r for r in _coconut_where_results_0 if (isinstance)(r, Right)), None)) is None:  #779 (line in Coconut source)
        return _coconut_tail_call_of(Left)(max(  #779 (line in Coconut source)
            (r.x for r in _coconut_where_results_0 if r.x.startswith((".", "["))),  #780 (line in Coconut source)
            key=lambda msg: len(_split_path(msg)[0]),  #781 (line in Coconut source)
            default=f"parsing {_type_name(tp)} failed, no alternative matched {_value_type_name(v)}"))  #782 (line in Coconut source)
    return __coconut_none_coalesce_2__  #779 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #777 (line in Coconut source)


@_coconut_tco  #787 (line in Coconut source)
def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #787 (line in Coconut source)
    if "Left" in items:  #789 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"])))  #788 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Right,  #792 (line in Coconut source)
        _at(  #790 (line in Coconut source)
            '.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"])))  #791 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #787 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #796 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #797 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping, frozendict)  #798 (line in Coconut source)


if TYPE_CHECKING:  #801 (line in Coconut source)
    @_coconut_tco  #801 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #801 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #801 (line in Coconut source)

        _coconut_case_item_22 = origin  #810 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #810 (line in Coconut source)
        _coconut_case_item_23 = args  #810 (line in Coconut source)
        if _coconut.bool():  #810 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, _coconut.abc.Sequence)  #810 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_23) == 2  #810 (line in Coconut source)
            _coconut_case_item_24 = _coconut_case_item_23[1]  # pyright: ignore[reportGeneralTypeIssues]  #810 (line in Coconut source)
            elem_tp = _coconut_case_item_23[0]  # pyright: ignore[reportGeneralTypeIssues]  #810 (line in Coconut source)
            return ((fmap)(tuple, _parse_elems([elem_tp,] * len(elems), elems)))  #811 (line in Coconut source)
        _coconut_case_item_25 = origin  #813 (line in Coconut source)
        if _coconut.bool():  #813 (line in Coconut source)
            if args and len(args) != len(elems):  #813 (line in Coconut source)
                return Left(  #813 (line in Coconut source)
                    f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #814 (line in Coconut source)
        _coconut_case_item_26 = origin  #816 (line in Coconut source)
        if _coconut.bool():  #817 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #816 (line in Coconut source)
            return ((fmap)(tuple, _parse_elems(list(_coconut_case_args_1) or [T.Any,] * len(elems), elems)))  #817 (line in Coconut source)
        return (fmap)(  #819 (line in Coconut source)
            origin  #825 (line in Coconut source)
            if origin in (list, frozenset, set)  #826 (line in Coconut source)
            else list  #827 (line in Coconut source)
            if origin in _SEQUENCES  #828 (line in Coconut source)
            else frozenset,  #829 (line in Coconut source)
            _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #824 (line in Coconut source)


else:  #801 (line in Coconut source)
    @_coconut_tco  #801 (line in Coconut source)
    @_coconut_match_params('1 tp, origin, args, elems', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "elems": 'T.Tuple[Value, ...]', "return": 'Either'})  #801 (line in Coconut source)
    def _parse_array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #801 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #801 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #801 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #801 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #801 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #801 (line in Coconut source)
        # a homogeneous tuple, T.Tuple[A, ...]
        if not _coconut_match_check_7:  #810 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #810 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #810 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #810 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_match_args[2]  #810 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #810 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list) or _coconut.isinstance(_coconut_match_temp_110, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_110) == 2) and (_coconut_match_temp_110[1] == Ellipsis):  #810 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_110[0]  #810 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_111  #810 (line in Coconut source)
                        if not _coconut_match_kwargs:  #810 (line in Coconut source)
                            _coconut_match_check_7 = True  #810 (line in Coconut source)
            if _coconut_match_check_7:  #810 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #810 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #810 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_110, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_110, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_110, _coconut.str_like_types)):  #810 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ==tuple, (elem_tp, ==Ellipsis), elems)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #810 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #811 (line in Coconut source)

        if not _coconut_match_check_7:  #813 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #813 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #813 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #813 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #813 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #813 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_112  #813 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_113  #813 (line in Coconut source)
                    if not _coconut_match_kwargs:  #813 (line in Coconut source)
                        _coconut_match_check_7 = True  #813 (line in Coconut source)
            if _coconut_match_check_7:  #813 (line in Coconut source)
                args = _coconut_match_set_name_args  #813 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #813 (line in Coconut source)
                if args and len(args) != len(elems):  #813 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #813 (line in Coconut source)
                        f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #814 (line in Coconut source)
                else:  #813 (line in Coconut source)
                    _coconut_match_check_7 = False  #813 (line in Coconut source)

        if not _coconut_match_check_7:  #816 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #816 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #816 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #816 (line in Coconut source)
                    _coconut_match_temp_114 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #816 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #816 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_114  #816 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_115  #816 (line in Coconut source)
                    if not _coconut_match_kwargs:  #816 (line in Coconut source)
                        _coconut_match_check_7 = True  #816 (line in Coconut source)
            if _coconut_match_check_7:  #816 (line in Coconut source)
                args = _coconut_match_set_name_args  #816 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #816 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #817 (line in Coconut source)

        if not _coconut_match_check_7:  #819 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #819 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #819 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #819 (line in Coconut source)
                _coconut_match_temp_117 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #819 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #819 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_116  #819 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_117  #819 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_118  #819 (line in Coconut source)
                if not _coconut_match_kwargs:  #819 (line in Coconut source)
                    _coconut_match_check_7 = True  #819 (line in Coconut source)
            if _coconut_match_check_7:  #819 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #819 (line in Coconut source)
                args = _coconut_match_set_name_args  #819 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #819 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #824 (line in Coconut source)
                    origin  #825 (line in Coconut source)
                    if origin in (list, frozenset, set)  #826 (line in Coconut source)
                    else list  #827 (line in Coconut source)
                    if origin in _SEQUENCES  #828 (line in Coconut source)
                    else frozenset,  #829 (line in Coconut source)
                    _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #824 (line in Coconut source)



        if _coconut_match_check_7 is False:  #801 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array', _coconut_match_args, _coconut_match_kwargs)  #801 (line in Coconut source)




@_coconut_tco  #833 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #833 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at(f"[{i}]", _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #834 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #833 (line in Coconut source)


if TYPE_CHECKING:  #837 (line in Coconut source)
    @_coconut_tco  #837 (line in Coconut source)
    def fromJSONKey(tp: T.Any, key: str) -> Either:  #837 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #837 (line in Coconut source)

        _coconut_case_tp_5 = tp  #845 (line in Coconut source)
        if (defines)(type_parts(_coconut_case_tp_5)[0], "__parseJSONKey__"):  #848 (line in Coconut source)
            return method(type_parts(_coconut_case_tp_5)[0], "__parseJSONKey__")(key)  #849 (line in Coconut source)
        _coconut_case_item_27 = tp  #850 (line in Coconut source)
        if _coconut.bool():  #850 (line in Coconut source)
            return {"true": Right(True), "false": Right(False)}.get(  #850 (line in Coconut source)
                key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #851 (line in Coconut source)
        _coconut_case_tp_6 = _coconut_sentinel  #853 (line in Coconut source)
        if (_is_subclass)(_coconut_case_tp_6, int) or _coconut_case_tp_6 is float:  #853 (line in Coconut source)
            return (((fmap)(Right,  #855 (line in Coconut source)
                safe_call(_coconut_case_tp_6, key)))  #854 (line in Coconut source)
                .result_or(  #856 (line in Coconut source)
                    Left(  #857 (line in Coconut source)
                        f"parsing {_haskell_names.get(_coconut_case_tp_6, _coconut_case_tp_6.__name__)} failed, could not parse key {key!r}")))  #858 (line in Coconut source)
        _coconut_case_tp_7 = _coconut_sentinel  #862 (line in Coconut source)
        if (_is_subclass)(type_parts(_coconut_case_tp_7)[0], Wrapper):  #862 (line in Coconut source)
            return ((fmap)(type_parts(_coconut_case_tp_7)[0], fromJSONKey(_wrapped(*type_parts(_coconut_case_tp_7)), key)))  #863 (line in Coconut source)
        _coconut_case_tp_8 = _coconut_sentinel  #865 (line in Coconut source)
        if _is_data(_coconut_case_tp_8):  #865 (line in Coconut source)
            return _parse(_coconut_case_tp_8, String(key))  #865 (line in Coconut source)
        return Right(key)  #866 (line in Coconut source)


else:  #837 (line in Coconut source)
    @_coconut_tco  #837 (line in Coconut source)
    @_coconut_match_params('0 tp, key', {"tp": 'T.Any', "key": 'str', "return": 'Either'})  #837 (line in Coconut source)
    def fromJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #837 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #837 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #837 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #837 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #837 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #837 (line in Coconut source)
        if not _coconut_match_check_8:  #845 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #845 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #845 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #845 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #845 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_119  #845 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_120  #845 (line in Coconut source)
                if not _coconut_match_kwargs:  #845 (line in Coconut source)
                    _coconut_match_check_8 = True  #845 (line in Coconut source)
            if _coconut_match_check_8:  #845 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #845 (line in Coconut source)
                key = _coconut_match_set_name_key  #845 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__parseJSONKey__"):  #848 (line in Coconut source)

                    return _coconut_tail_call_of(method(type_parts(tp)[0], "__parseJSONKey__"))(key)  #849 (line in Coconut source)
                else:  #848 (line in Coconut source)
                    _coconut_match_check_8 = False  #845 (line in Coconut source)

        if not _coconut_match_check_8:  #850 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #850 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #850 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #850 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #850 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_121  #850 (line in Coconut source)
                    if not _coconut_match_kwargs:  #850 (line in Coconut source)
                        _coconut_match_check_8 = True  #850 (line in Coconut source)
            if _coconut_match_check_8:  #850 (line in Coconut source)
                key = _coconut_match_set_name_key  #850 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(  #850 (line in Coconut source)
                    key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #851 (line in Coconut source)

        if not _coconut_match_check_8:  #853 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #853 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #853 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #853 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #853 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_122  #853 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_123  #853 (line in Coconut source)
                if not _coconut_match_kwargs:  #853 (line in Coconut source)
                    _coconut_match_check_8 = True  #853 (line in Coconut source)
            if _coconut_match_check_8:  #853 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #853 (line in Coconut source)
                key = _coconut_match_set_name_key  #853 (line in Coconut source)
                if (_is_subclass)(tp, int) or tp is float:  #853 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right,  #855 (line in Coconut source)
                        safe_call(tp, key)))  #854 (line in Coconut source)
                        .result_or)(  #856 (line in Coconut source)
                            Left(  #857 (line in Coconut source)
                                f"parsing {_haskell_names.get(tp, tp.__name__)} failed, could not parse key {key!r}"))  #858 (line in Coconut source)
                else:  #853 (line in Coconut source)
                    _coconut_match_check_8 = False  #853 (line in Coconut source)

        if not _coconut_match_check_8:  #862 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #862 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #862 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #862 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #862 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_124  #862 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_125  #862 (line in Coconut source)
                if not _coconut_match_kwargs:  #862 (line in Coconut source)
                    _coconut_match_check_8 = True  #862 (line in Coconut source)
            if _coconut_match_check_8:  #862 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #862 (line in Coconut source)
                key = _coconut_match_set_name_key  #862 (line in Coconut source)
                if (_is_subclass)(type_parts(tp)[0], Wrapper):  #862 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type_parts(tp)[0], fromJSONKey(_wrapped(*type_parts(tp)), key))  #863 (line in Coconut source)
                else:  #862 (line in Coconut source)
                    _coconut_match_check_8 = False  #862 (line in Coconut source)

        if not _coconut_match_check_8:  #865 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #865 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #865 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #865 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #865 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_126  #865 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_127  #865 (line in Coconut source)
                if not _coconut_match_kwargs:  #865 (line in Coconut source)
                    _coconut_match_check_8 = True  #865 (line in Coconut source)
            if _coconut_match_check_8:  #865 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #865 (line in Coconut source)
                key = _coconut_match_set_name_key  #865 (line in Coconut source)
                if _is_data(tp):  #865 (line in Coconut source)

                    return _coconut_tail_call_of(_parse)(tp, String(key))  #865 (line in Coconut source)
                else:  #865 (line in Coconut source)
                    _coconut_match_check_8 = False  #865 (line in Coconut source)

        if not _coconut_match_check_8:  #866 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #866 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #866 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #866 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_128  #866 (line in Coconut source)
                if not _coconut_match_kwargs:  #866 (line in Coconut source)
                    _coconut_match_check_8 = True  #866 (line in Coconut source)
            if _coconut_match_check_8:  #866 (line in Coconut source)
                key = _coconut_match_set_name_key  #866 (line in Coconut source)

                return _coconut_tail_call_of(Right)(key)  #866 (line in Coconut source)



        if _coconut_match_check_8 is False:  #837 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromJSONKey', _coconut_match_args, _coconut_match_kwargs)  #837 (line in Coconut source)




_haskell_names = {int: "Int", float: "Double"}  #869 (line in Coconut source)


@_coconut_tco  #872 (line in Coconut source)
def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #872 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #877 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #878 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(dict, _sequence(  #873 (line in Coconut source)
        (_at(_key_path(k), (_both)(fromJSONKey(_coconut_where_key_tp_0, k), _parse(_coconut_where_value_tp_0, item)))  #874 (line in Coconut source)
        for k, item in items.items())))  #875 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #872 (line in Coconut source)


@_coconut_tco  #881 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #881 (line in Coconut source)
    if (isinstance)(a, Left):  #882 (line in Coconut source)
        return a  #882 (line in Coconut source)
    if (isinstance)(b, Left):  #882 (line in Coconut source)
        return b  #882 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #881 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #885 (line in Coconut source)

@_coconut_tco  #889 (line in Coconut source)
def genericParseJSON(opts: Options, tp: TypeForm[_coconut_typevar_A_1], v: Value) -> Either[str, _coconut_typevar_A_1]:  #885 (line in Coconut source)
    """
    genericParseJSON :: (Generic a, GFromJSON (Rep a)) => Options -> Value -> Parser a
    -- parses a data type, or a union, as opts say
    """  #889 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_1 = type_parts(tp)  #895 (line in Coconut source)


    if (hasattr)(_coconut_where_origin_3, "_fields") and not opts.tagSingleConstructors:  #892 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(opts, _coconut_where_origin_3, _coconut_where_args_1, _coconut_where_origin_3, v)  #891 (line in Coconut source)
    return _coconut_tail_call_of(_parse_variant)(opts, _coconut_where_origin_3, _coconut_where_args_1, _cases(_coconut_where_origin_3) or (_coconut_where_origin_3,), v)  #893 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseJSON)  #885 (line in Coconut source)


@_coconut_tco  #898 (line in Coconut source)
def _parse_data(  #898 (line in Coconut source)
    opts: Options,  #899 (line in Coconut source)
    cls: T.Any,  #900 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #901 (line in Coconut source)
    owner: T.Any,  #902 (line in Coconut source)
    v: Value  #903 (line in Coconut source)
    ) -> Either:  #904 (line in Coconut source)
    """A data type (or a variant of the union owner) from an Object of its fields."""  #905 (line in Coconut source)
    types = field_types(cls, args, owner)  #906 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(types) == 1 and _variant_base(cls) is None:  #907 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, _parse(types[cls._fields[0]], v))  #908 (line in Coconut source)
    if not (isinstance)(v, Object):  #909 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #910 (line in Coconut source)
    unknown = v.items.keys() - {  #911 (line in Coconut source)
        *map(opts.fieldLabelModifier, types), _tag_field(opts.sumEncoding)}  #912 (line in Coconut source)
    if opts.rejectUnknownFields and unknown:  #914 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #915 (line in Coconut source)
            f"parsing {cls.__name__} failed, unknown fields: {sorted(unknown)!r}")  #916 (line in Coconut source)
    fields = (_parse_field(opts, cls, tp, v.items, name) for name, tp in types.items())  #918 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda values: cls(*values), _sequence(fields))  #919 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #898 (line in Coconut source)


def _tag_field(encoding: SumEncoding) -> _coconut.typing.Optional[str]:  #922 (line in Coconut source)
    return (encoding.tagFieldName if (isinstance)(encoding, TaggedObject) else None)  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_field)  #922 (line in Coconut source)


@_coconut_tco  #927 (line in Coconut source)
def _parse_field(  #927 (line in Coconut source)
    opts: Options,  #928 (line in Coconut source)
    cls: T.Any,  #929 (line in Coconut source)
    tp: T.Any,  #930 (line in Coconut source)
    items: T.Mapping[str, Value],  #931 (line in Coconut source)
    name: str  #932 (line in Coconut source)
    ) -> Either:  #933 (line in Coconut source)
    """The field called name (of type tp) of a cls, from the items of an Object."""  #934 (line in Coconut source)
    label = opts.fieldLabelModifier(name)  #935 (line in Coconut source)
    if label in items:  #936 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(label), _parse(tp, items[label]))  #937 (line in Coconut source)
    if name in cls._field_defaults:  #938 (line in Coconut source)
        return _coconut_tail_call_of(Right)(cls._field_defaults[name])  #939 (line in Coconut source)
    if opts.allowOmittedFields and _is_optional(tp):  #940 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(T.Any, omittedField(tp)).x)  #941 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'parsing {cls.__name__} failed, key "{label}" not found')  #942 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #927 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #945 (line in Coconut source)

@_coconut_tco  #949 (line in Coconut source)
def omittedField(tp: TypeForm[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #945 (line in Coconut source)
    """
    omittedField :: FromJSON a => Maybe a
    -- what a missing field of type tp is, if it can be missing
    """  #949 (line in Coconut source)
    if not _is_optional(tp):  #952 (line in Coconut source)
        return nothing  #952 (line in Coconut source)
    return _coconut_tail_call_of(Just)(T.cast(T.Any, nothing if type_parts(tp)[0] in (Maybe, Just) else None))  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omittedField)  #945 (line in Coconut source)


@_coconut_tco  #957 (line in Coconut source)
def _parse_variant(  #957 (line in Coconut source)
    opts: Options,  #958 (line in Coconut source)
    base: T.Any,  #959 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #960 (line in Coconut source)
    classes: T.Tuple[T.Any, ...],  #961 (line in Coconut source)
    v: Value  #962 (line in Coconut source)
    ) -> Either:  #963 (line in Coconut source)
    """A union, by the name of its variant, however opts say that's written."""  #964 (line in Coconut source)
    variants = {opts.constructorTagModifier(cls.__name__): cls for cls in classes}  #965 (line in Coconut source)
    if (  #966 (line in Coconut source)
        opts.allNullaryToStringTag  #967 (line in Coconut source)
        and _all_nullary(base)  #968 (line in Coconut source)
        and (isinstance)(v, String)  #969 (line in Coconut source)
        and v.text in variants):  #970 (line in Coconut source)
        return _coconut_tail_call_of(Right)(variants[v.text]())  #972 (line in Coconut source)
    if (isinstance)(opts.sumEncoding, UntaggedValue):  #973 (line in Coconut source)
        return _coconut_tail_call_of(_parse_untagged)(opts, base, args, variants, v)  #974 (line in Coconut source)
    _coconut_case_match_to_4 = _untag(opts.sumEncoding, v)  #975 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #976 (line in Coconut source)
    if TYPE_CHECKING:  #976 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #976 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #976 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_sentinel  #976 (line in Coconut source)
        name = _coconut_sentinel  #976 (line in Coconut source)
        contents = _coconut_sentinel  #976 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #976 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_4[0]  #976 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_case_match_to_4[1]  #976 (line in Coconut source)
        _coconut_case_match_check_4 = True  #976 (line in Coconut source)
    if _coconut_case_match_check_4:  #976 (line in Coconut source)
        name = _coconut_match_set_name_name  #976 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #976 (line in Coconut source)
    if _coconut_case_match_check_4 and not (name in variants):  #976 (line in Coconut source)
        _coconut_case_match_check_4 = False  #976 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #976 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (name, contents)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #976 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #976 (line in Coconut source)
        if TYPE_CHECKING:  #976 (line in Coconut source)
            assert name in variants  #976 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(  #977 (line in Coconut source)
            opts,  #978 (line in Coconut source)
            variants[name],  #979 (line in Coconut source)
            args,  #980 (line in Coconut source)
            base,  #981 (line in Coconut source)
            contents if variants[name]._fields else emptyObject)  #982 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #984 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #985 (line in Coconut source)
            f"parsing {base.__name__} failed, expected one of the tags {sorted(variants)!r}")  #986 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #957 (line in Coconut source)


if TYPE_CHECKING:  #990 (line in Coconut source)
    def _untag(encoding: SumEncoding, v: Value) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]:  #990 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #990 (line in Coconut source)

        if _coconut.isinstance(encoding, TaggedObject) and _coconut.isinstance(v,  #994 (line in Coconut source)
            Object):  #995 (line in Coconut source)
            tag = encoding.tagFieldName  #996 (line in Coconut source)
            _coconut_case_items_2 = v.items  #996 (line in Coconut source)
            if tag in _coconut_case_items_2 and (isinstance)(_coconut_case_items_2[tag], String):  #996 (line in Coconut source)
                return (_coconut_case_items_2[tag].text, Object(_coconut_case_items_2))  #998 (line in Coconut source)
        if _coconut.isinstance(encoding, ObjectWithSingleField) and _coconut.isinstance(v,  #1000 (line in Coconut source)
            Object):  #1001 (line in Coconut source)
            _coconut_case_items_3 = v.items  #1002 (line in Coconut source)
            if len(_coconut_case_items_3) == 1:  #1002 (line in Coconut source)
                return tuple(_coconut_case_items_3.items())[0]  #1003 (line in Coconut source)
        if _coconut.isinstance(encoding, TwoElemArray) and _coconut.isinstance(v, Array) and _coconut.isinstance(v.elems, _coconut.abc.Sequence) and not _coconut.isinstance(v.elems, (_coconut.str, _coconut.bytes)) and _coconut.len(v.elems) == 2 and _coconut.bool():  #1004 (line in Coconut source)
            _coconut_case_item_28 = v.elems[0]  # pyright: ignore[reportGeneralTypeIssues]  #1004 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, String)  #1004 (line in Coconut source)
            name = _coconut_case_item_28.text  #1004 (line in Coconut source)
            contents = v.elems[1]  # pyright: ignore[reportGeneralTypeIssues]  #1004 (line in Coconut source)
            return (name, contents)  #1004 (line in Coconut source)
        return None  #1005 (line in Coconut source)


else:  #990 (line in Coconut source)
    @_coconut_match_params('2 encoding, v', {"encoding": 'SumEncoding', "v": 'Value', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]'})  #990 (line in Coconut source)
    def _untag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #990 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #990 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #990 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #990 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #990 (line in Coconut source)
        if not _coconut_match_check_9:  #993 (line in Coconut source)
            if _coconut_match_args_len == 2:  #993 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0]  #993 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[1]  #993 (line in Coconut source)
                if (  #993 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_129, TaggedObject)) and (_coconut.isinstance(_coconut_match_temp_130, Object)):  #994 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_temp_129 if _coconut_type(_coconut_match_temp_129) is TaggedObject and _coconut.len(_coconut_match_temp_129) == 2 else _coconut_match_data_fields(_coconut_match_temp_129, TaggedObject, 'TaggedObject', 2)  #993 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_temp_130 if _coconut_type(_coconut_match_temp_130) is Object and _coconut.len(_coconut_match_temp_130) == 1 else _coconut_match_data_fields(_coconut_match_temp_130, Object, 'Object', 1)  #993 (line in Coconut source)
                    if (_coconut_match_temp_131 is not None) and (_coconut_match_temp_132 is not None):  #993 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_131[0]  #993 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_132[0]  #993 (line in Coconut source)
                        if not _coconut_match_kwargs:  #993 (line in Coconut source)
                            _coconut_match_check_9 = True  #993 (line in Coconut source)
            if _coconut_match_check_9:  #993 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #993 (line in Coconut source)
                items = _coconut_match_set_name_items  #993 (line in Coconut source)
                if tag in items and (isinstance)(items[tag], String):  #996 (line in Coconut source)

                    return (items[tag].text, Object(items))  #998 (line in Coconut source)
                else:  #996 (line in Coconut source)
                    _coconut_match_check_9 = False  #993 (line in Coconut source)

        if not _coconut_match_check_9:  #999 (line in Coconut source)
            if _coconut_match_args_len == 2:  #999 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[0]  #999 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[1]  #999 (line in Coconut source)
                if (  #999 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_133, ObjectWithSingleField)) and (_coconut.isinstance(_coconut_match_temp_134, Object)):  #1000 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_temp_133 if _coconut_type(_coconut_match_temp_133) is ObjectWithSingleField and _coconut.len(_coconut_match_temp_133) == 0 else _coconut_match_data_fields(_coconut_match_temp_133, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #999 (line in Coconut source)
                    _coconut_match_temp_136 = _coconut_match_temp_134 if _coconut_type(_coconut_match_temp_134) is Object and _coconut.len(_coconut_match_temp_134) == 1 else _coconut_match_data_fields(_coconut_match_temp_134, Object, 'Object', 1)  #999 (line in Coconut source)
                    if (_coconut_match_temp_135 is not None) and (_coconut_match_temp_136 is not None):  #999 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_136[0]  #999 (line in Coconut source)
                        if not _coconut_match_kwargs:  #999 (line in Coconut source)
                            _coconut_match_check_9 = True  #999 (line in Coconut source)
            if _coconut_match_check_9:  #999 (line in Coconut source)
                items = _coconut_match_set_name_items  #999 (line in Coconut source)
                if len(items) == 1:  #1002 (line in Coconut source)

                    return tuple(items.items())[0]  #1003 (line in Coconut source)
                else:  #1002 (line in Coconut source)
                    _coconut_match_check_9 = False  #999 (line in Coconut source)

        if not _coconut_match_check_9:  #1004 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1004 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[0]  #1004 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[1]  #1004 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_137, TwoElemArray)) and (_coconut.isinstance(_coconut_match_temp_138, Array)):  #1004 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_temp_137 if _coconut_type(_coconut_match_temp_137) is TwoElemArray and _coconut.len(_coconut_match_temp_137) == 0 else _coconut_match_data_fields(_coconut_match_temp_137, TwoElemArray, 'TwoElemArray', 0)  #1004 (line in Coconut source)
                    _coconut_match_temp_140 = _coconut_match_temp_138 if _coconut_type(_coconut_match_temp_138) is Array and _coconut.len(_coconut_match_temp_138) == 1 else _coconut_match_data_fields(_coconut_match_temp_138, Array, 'Array', 1)  #1004 (line in Coconut source)
                    if (_coconut_match_temp_139 is not None) and (_coconut_match_temp_140 is not None):  #1004 (line in Coconut source)
                        _coconut_match_temp_141 = _coconut_match_temp_140[0]  #1004 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_141, _coconut.list) or _coconut.isinstance(_coconut_match_temp_141, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_141) == 2):  #1004 (line in Coconut source)
                            _coconut_match_temp_142 = _coconut_match_temp_141[0]  #1004 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_141[1]  #1004 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_142, String):  #1004 (line in Coconut source)
                                _coconut_match_temp_143 = _coconut_match_temp_142 if _coconut_type(_coconut_match_temp_142) is String and _coconut.len(_coconut_match_temp_142) == 1 else _coconut_match_data_fields(_coconut_match_temp_142, String, 'String', 1)  #1004 (line in Coconut source)
                                if _coconut_match_temp_143 is not None:  #1004 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_143[0]  #1004 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #1004 (line in Coconut source)
                                        _coconut_match_check_9 = True  #1004 (line in Coconut source)
            if _coconut_match_check_9:  #1004 (line in Coconut source)
                name = _coconut_match_set_name_name  #1004 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #1004 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_141, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_141, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_141, _coconut.str_like_types)):  #1004 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TwoElemArray(), Array((String(name), contents)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1004 (line in Coconut source)

                return (name, contents)  #1004 (line in Coconut source)

        if not _coconut_match_check_9:  #1005 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1005 (line in Coconut source)
                if not _coconut_match_kwargs:  #1005 (line in Coconut source)
                    _coconut_match_check_9 = True  #1005 (line in Coconut source)
            if _coconut_match_check_9:  #1005 (line in Coconut source)

                return None  #1005 (line in Coconut source)



        if _coconut_match_check_9 is False:  #990 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _untag', _coconut_match_args, _coconut_match_kwargs)  #990 (line in Coconut source)




@_coconut_tco  #1008 (line in Coconut source)
def _parse_untagged(  #1008 (line in Coconut source)
    opts: Options,  #1009 (line in Coconut source)
    base: T.Any,  #1010 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #1011 (line in Coconut source)
    variants: T.Mapping[str, T.Any],  #1012 (line in Coconut source)
    v: Value  #1013 (line in Coconut source)
    ) -> Either:  #1014 (line in Coconut source)
    """The first variant that v can be."""  #1015 (line in Coconut source)
    _coconut_where_results_1 = (  #1019 (line in Coconut source)
        _parse_data(opts, cls, args, base, v) if cls._fields  #1020 (line in Coconut source)
        else Right(cls()) if v == String(name) else Left(name)  #1021 (line in Coconut source)
        for name, cls in variants.items())  #1022 (line in Coconut source)
    _coconut_where_successes_0 = (result for result in _coconut_where_results_1 if (isinstance)(result, Right))  #1024 (line in Coconut source)


    if (__coconut_none_coalesce_3__ := next(_coconut_where_successes_0, None)) is None:  #1016 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #1016 (line in Coconut source)
            f"parsing {base.__name__} failed, no variant matched {_value_type_name(v)}")  #1017 (line in Coconut source)
    return __coconut_none_coalesce_3__  #1016 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_untagged)  #1008 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #1030 (line in Coconut source)
class _Deriver(T.Protocol):  #1027 (line in Coconut source)
    """A decorator that returns the type it's given."""  #1028 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_3, /) -> _coconut_typevar_A_3:  #1030 (line in Coconut source)
        ...  #1030 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #1030 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1030 (line in Coconut source)

def deriveJSON(opts: Options) -> _Deriver:  #1033 (line in Coconut source)
    """
    deriveJSON :: Options -> Name -> Q [Dec]
    -- (from Data.Aeson.TH) a decorator for a data type, or a function to
    --  call on a union, that makes it convert to and from JSON as opts say:
    --      instance ToJSON a where toJSON = genericToJSON opts
    --      instance FromJSON a where parseJSON = genericParseJSON opts
    """  #1040 (line in Coconut source)
    return _coconut_partial(_derive_json, opts)  #1041 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveJSON)  #1033 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #1044 (line in Coconut source)

def _derive_json(opts: Options, tp: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #1044 (line in Coconut source)
    @instance(tp)  #1045 (line in Coconut source)
    class _Derived():  #1046 (line in Coconut source)
        @_coconut_tco  #1047 (line in Coconut source)
        def __toJSON__(self) -> Value:  #1047 (line in Coconut source)
            return _coconut_tail_call_of(genericToJSON)(opts, self)  #1047 (line in Coconut source)

        # (for whatever else follows from them, such as a schema)

        @staticmethod  #1050 (line in Coconut source)
        def __jsonOptions__() -> Options:  #1051 (line in Coconut source)
            return opts  #1051 (line in Coconut source)


        @classmethod  #1053 (line in Coconut source)
        @_coconut_tco  #1054 (line in Coconut source)
        def __parseJSON__(cls, v: Value, *args: T.Any) -> Either:  #1054 (line in Coconut source)
            return _coconut_tail_call_of(genericParseJSON)(opts, T.cast(T.Any, cls)[args] if args else cls, v)  #1055 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Value": lambda: Value, "Options": lambda: Options, "T": lambda: T, "Either": lambda: Either})  #1055 (line in Coconut source)

    return tp  #1057 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_json)  #1044 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #1060 (line in Coconut source)

@_coconut_tco  #1063 (line in Coconut source)
def fromJSON(tp: TypeForm[_coconut_typevar_A_5], v: Value) -> Result[_coconut_typevar_A_5]:  #1060 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #1063 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #1064 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #1060 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #1067 (line in Coconut source)

@_coconut_tco  #1071 (line in Coconut source)
def parseJSON(tp: TypeForm[_coconut_typevar_A_6], v: Value) -> Either[str, _coconut_typevar_A_6]:  #1067 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #1071 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #1072 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #1067 (line in Coconut source)


@_coconut_tco  #1075 (line in Coconut source)
def _float_or_exact(s: str) -> _coconut.typing.Union[float, Scientific]:  #1075 (line in Coconut source)
    """The number that s is, as a float if that has the same digits."""  #1076 (line in Coconut source)
    near = float(s)  #1077 (line in Coconut source)
    # (every number of up to 15 digits does)
    if len(s) <= 16 and 1e-300 < abs(near) < 1e300:  #1079 (line in Coconut source)
        return near  #1080 (line in Coconut source)
    exact = T.cast(Just[Scientific], _from_text(s)).x  #1081 (line in Coconut source)
    if near == 0 and not exact:  #1082 (line in Coconut source)
        return near  #1082 (line in Coconut source)
    return _coconut_tail_call_of(_simplest)(exact)  #1082 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_or_exact)  #1075 (line in Coconut source)


@_coconut_tco  #1085 (line in Coconut source)
def _loads(s: _coconut.typing.Union[bytes, str]) -> Either[str, Value]:  #1085 (line in Coconut source)
    """The Value for some JSON, or what's wrong with it."""  #1086 (line in Coconut source)
    try:  #1087 (line in Coconut source)
        plain = _json.loads(s, parse_constant=_no_constant, parse_float=_float_or_exact)  #1088 (line in Coconut source)
    except ValueError as err:  #1089 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #1090 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_from_plain(plain))  #1091 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loads)  #1085 (line in Coconut source)


def _no_constant(name: str) -> T.NoReturn:  #1094 (line in Coconut source)
    raise ValueError(f"{name} isn't JSON")  #1095 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_constant)  #1094 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #1098 (line in Coconut source)

@_coconut_tco  #1101 (line in Coconut source)
def eitherDecode(tp: TypeForm[_coconut_typevar_A_7], s: _coconut.typing.Union[bytes, str]) -> Either[str, _coconut_typevar_A_7]:  #1098 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #1101 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_loads(s).__bind__(_coconut_partial(_parse, tp)))  #1102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #1098 (line in Coconut source)


@_coconut_tco  #1105 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #1105 (line in Coconut source)
    # aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #1107 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #1107 (line in Coconut source)
    return result  #1107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #1105 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #1110 (line in Coconut source)

@_coconut_tco  #1113 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_8], s: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_A_8]:  #1110 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #1113 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #1114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #1110 (line in Coconut source)


decodeStrict = decode  #1117 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #1118 (line in Coconut source)
decodeStrictText = decode  #1119 (line in Coconut source)
eitherDecodeStrictText = eitherDecode  #1120 (line in Coconut source)
# (the versions with a prime parse eagerly, as these always do)
decode_ = decode  #1122 (line in Coconut source)
eitherDecode_ = eitherDecode  #1123 (line in Coconut source)
decodeStrict_ = decode  #1124 (line in Coconut source)
eitherDecodeStrict_ = eitherDecode  #1125 (line in Coconut source)


class AesonException(Exception):  #1128 (line in Coconut source)
    """
    newtype AesonException = AesonException String
    -- what throwDecode throws
    """  #1132 (line in Coconut source)


@_coconut_tco  #1135 (line in Coconut source)
def throwDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> T.Any:  #1135 (line in Coconut source)
    """
    throwDecode :: (FromJSON a, MonadThrow m) => ByteString -> m a
    """  #1138 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: pure(r.x) if (isinstance)(r, Right) else throwM(AesonException(r.x)))))(eitherDecode(tp, s))  #1139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwDecode)  #1135 (line in Coconut source)


throwDecodeStrict = throwDecode  #1144 (line in Coconut source)
throwDecodeStrictText = throwDecode  #1145 (line in Coconut source)


@_coconut_tco  #1148 (line in Coconut source)
def encodeFile(path: str, x: T.Any) -> IO[Unit]:  #1148 (line in Coconut source)
    """
    encodeFile :: ToJSON a => FilePath -> a -> IO ()
    """  #1151 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, encode(x)))  #1152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #1148 (line in Coconut source)


def _write_file(path: str, contents: bytes) -> Unit:  #1155 (line in Coconut source)
    with open(path, "wb") as handle:  #1156 (line in Coconut source)
        handle.write(contents)  #1157 (line in Coconut source)
    return ()  #1158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #1155 (line in Coconut source)


def _read_file(path: str) -> bytes:  #1161 (line in Coconut source)
    with open(path, "rb") as handle:  #1162 (line in Coconut source)
        return handle.read()  #1163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #1161 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #1166 (line in Coconut source)

@_coconut_tco  #1169 (line in Coconut source)
def decodeFileStrict(tp: TypeForm[_coconut_typevar_A_9], path: str) -> IO[Maybe[_coconut_typevar_A_9]]:  #1166 (line in Coconut source)
    """
    decodeFileStrict :: FromJSON a => FilePath -> IO (Maybe a)
    """  #1169 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: decode(tp, _read_file(path)))  #1170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileStrict)  #1166 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #1173 (line in Coconut source)

@_coconut_tco  #1176 (line in Coconut source)
def eitherDecodeFileStrict(tp: TypeForm[_coconut_typevar_A_10], path: str) -> IO[Either[str, _coconut_typevar_A_10]]:  #1173 (line in Coconut source)
    """
    eitherDecodeFileStrict :: FromJSON a => FilePath -> IO (Either String a)
    """  #1176 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: eitherDecode(tp, _read_file(path)))  #1177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecodeFileStrict)  #1173 (line in Coconut source)


decodeFileStrict_ = decodeFileStrict  #1180 (line in Coconut source)
eitherDecodeFileStrict_ = eitherDecodeFileStrict  #1181 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #1187 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #1187 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #1190 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #1187 (line in Coconut source)


@_coconut_tco  #1194 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #1194 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #1197 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #1198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #1194 (line in Coconut source)


@_coconut_tco  #1201 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #1201 (line in Coconut source)
    if (isinstance)(v, kind):  #1202 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #1202 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #1202 (line in Coconut source)
        f"parsing {name} failed, expected {kind.__name__}, but encountered {_value_type_name(v)}")  #1203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #1201 (line in Coconut source)


@_coconut_tco  #1207 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #1207 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #1210 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #1211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #1207 (line in Coconut source)


@_coconut_tco  #1214 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #1214 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #1217 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #1218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #1214 (line in Coconut source)


@_coconut_tco  #1221 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #1221 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #1224 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #1225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #1221 (line in Coconut source)


@_coconut_tco  #1228 (line in Coconut source)
def withScientific(  #1228 (line in Coconut source)
    name: str,  #1229 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.Union[int, float, Scientific]], Either],  #1230 (line in Coconut source)
    v: Value  #1231 (line in Coconut source)
    ) -> Either:  #1232 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #1235 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #1236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #1228 (line in Coconut source)


@_coconut_tco  #1239 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #1239 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #1242 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #1243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #1239 (line in Coconut source)


@_coconut_tco  #1246 (line in Coconut source)
def withEmbeddedJSON(name: str, func: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1246 (line in Coconut source)
    """
    withEmbeddedJSON :: String -> (Value -> Parser a) -> Value -> Parser a
    -- for a String that itself holds JSON
    """  #1250 (line in Coconut source)
    return _coconut_tail_call_of(withText)(name, lambda s: _loads(s).__bind__(func), v)  #1251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEmbeddedJSON)  #1246 (line in Coconut source)


@_coconut_tco  #1254 (line in Coconut source)
def typeMismatch(expected: str, v: Value) -> Either:  #1254 (line in Coconut source)
    """
    typeMismatch :: String -> Value -> Parser a
    -- fails, saying what kind of JSON value was expected instead of v
    """  #1258 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"expected {expected}, but encountered {_value_type_name(v)}")  #1259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeMismatch)  #1254 (line in Coconut source)


@_coconut_tco  #1262 (line in Coconut source)
def unexpected(v: Value) -> Either:  #1262 (line in Coconut source)
    """
    unexpected :: Value -> Parser a
    """  #1265 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"unexpected {_value_type_name(v)}")  #1266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #1262 (line in Coconut source)


@_coconut_tco  #1269 (line in Coconut source)
def parseFail(msg: str) -> Either:  #1269 (line in Coconut source)
    """
    parseFail :: String -> Parser a
    """  #1272 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #1273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFail)  #1269 (line in Coconut source)


@_coconut_tco  #1276 (line in Coconut source)
def modifyFailure(func: _coconut.typing.Callable[[str], str], parser: Either) -> Either:  #1276 (line in Coconut source)
    """
    modifyFailure :: (String -> String) -> Parser a -> Parser a
    -- changes the message of a failure (but not where it happened)
    """  #1280 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_msg_0 = _split_path(parser.x) if (isinstance)(parser, Left) else ("", "")  #1286 (line in Coconut source)


    if (isinstance)(parser, Left):  #1283 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_path_0 + (": " if _coconut_where_path_0 else "") + func(_coconut_where_msg_0))  #1282 (line in Coconut source)
    return parser  #1283 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyFailure)  #1276 (line in Coconut source)


def _split_path(msg: str) -> (_coconut.typing.Tuple[str, str]):  #1289 (line in Coconut source)
    """Where a failure happened, and its message."""  #1290 (line in Coconut source)
    _coconut_where_found_0 = _re.match(r"((?:\.\w+|\[\d+\]|\['.*?'\])+): (.*)", msg, _re.DOTALL)  #1292 (line in Coconut source)


    return (_coconut_where_found_0.group(1), _coconut_where_found_0.group(2)) if _coconut_where_found_0 else ("", msg)  #1291 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path)  #1289 (line in Coconut source)


@_coconut_tco  #1295 (line in Coconut source)
def prependFailure(prefix: str, parser: Either) -> Either:  #1295 (line in Coconut source)
    """
    prependFailure :: String -> Parser a -> Parser a
    """  #1298 (line in Coconut source)
    return _coconut_tail_call_of(modifyFailure)((_coconut_left_section(_coconut.operator.add, prefix)), parser)  #1299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependFailure)  #1295 (line in Coconut source)


@_coconut_tco  #1302 (line in Coconut source)
def withPath(parser: Either, elem: JSONPathElement) -> Either:  #1302 (line in Coconut source)
    """
    (<?>) :: Parser a -> JSONPathElement -> Parser a
    -- adds where in a value parser was parsing to its error message
    """  #1306 (line in Coconut source)
    return _coconut_tail_call_of(_at)(_element_path(elem), parser)  #1307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPath)  #1302 (line in Coconut source)


_coconut_op_U3c_U3f_U3e = withPath  #1311 (line in Coconut source)


@_coconut_tco  #1314 (line in Coconut source)
def explicitParseField(  #1314 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1315 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1316 (line in Coconut source)
    key: str  #1317 (line in Coconut source)
    ) -> Either:  #1318 (line in Coconut source)
    """
    explicitParseField :: (Value -> Parser a) -> Object -> Key -> Parser a
    -- the key's value, parsed with parser
    """  #1322 (line in Coconut source)
    if key in obj:  #1325 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(key), parser(obj[key]))  #1324 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'key "{key}" not found')  #1326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseField)  #1314 (line in Coconut source)


@_coconut_tco  #1330 (line in Coconut source)
def explicitParseFieldMaybe(  #1330 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1331 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1332 (line in Coconut source)
    key: str  #1333 (line in Coconut source)
    ) -> Either:  #1334 (line in Coconut source)
    """
    explicitParseFieldMaybe :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1338 (line in Coconut source)
    if (isinstance)(obj.get(key), Null):  #1341 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #1340 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(parser, obj, key)  #1342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe)  #1330 (line in Coconut source)


@_coconut_tco  #1346 (line in Coconut source)
def explicitParseFieldMaybe_(  #1346 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1347 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1348 (line in Coconut source)
    key: str  #1349 (line in Coconut source)
    ) -> Either:  #1350 (line in Coconut source)
    """
    explicitParseFieldMaybe' :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing
    """  #1354 (line in Coconut source)
    if key in obj:  #1355 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Just, explicitParseField(parser, obj, key))  #1355 (line in Coconut source)
    return _coconut_tail_call_of(Right)(nothing)  #1355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe_)  #1346 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #1358 (line in Coconut source)

@_coconut_tco  #1366 (line in Coconut source)
def field(  #1358 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1359 (line in Coconut source)
    key: str,  #1360 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11]=T.Any  #1361 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_11]:  #1362 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #1366 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseField)(_coconut_partial(_parse, tp), obj, key)  #1367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #1358 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #1370 (line in Coconut source)

@_coconut_tco  #1378 (line in Coconut source)
def fieldMaybe(  #1370 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1371 (line in Coconut source)
    key: str,  #1372 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12]=T.Any  #1373 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_12]]:  #1374 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1378 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe)(_coconut_partial(_parse, tp), obj, key)  #1379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #1370 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1382 (line in Coconut source)

@_coconut_tco  #1390 (line in Coconut source)
def fieldMaybe_(  #1382 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1383 (line in Coconut source)
    key: str,  #1384 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_13]=T.Any  #1385 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_13]]:  #1386 (line in Coconut source)
    """
    (.:!) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing (a null has to parse as a tp)
    """  #1390 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(_coconut_partial(_parse, tp), obj, key)  #1391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe_)  #1382 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1394 (line in Coconut source)

@_coconut_tco  #1402 (line in Coconut source)
def fieldOmit(  #1394 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1395 (line in Coconut source)
    key: str,  #1396 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_14]  #1397 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_14]:  #1398 (line in Coconut source)
    """
    (.:?=) :: FromJSON a => Object -> Key -> Parser a
    -- the omittedField of tp if the key is missing or null
    """  #1402 (line in Coconut source)
    _coconut_case_match_to_5 = omittedField(tp)  #1403 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1404 (line in Coconut source)
    if TYPE_CHECKING:  #1404 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1404 (line in Coconut source)
        _coconut_match_set_name_default = _coconut_sentinel  #1404 (line in Coconut source)
        default = _coconut_sentinel  #1404 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just):  #1404 (line in Coconut source)
        _coconut_match_temp_144 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #1404 (line in Coconut source)
        if _coconut_match_temp_144 is not None:  #1404 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_144[0]  #1404 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1404 (line in Coconut source)
    if _coconut_case_match_check_5:  #1404 (line in Coconut source)
        default = _coconut_match_set_name_default  #1404 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1404 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1404 (line in Coconut source)
            lambda m: m.x if (isinstance)(m, Just) else default,  #1405 (line in Coconut source)
            fieldMaybe(obj, key, tp))  #1404 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1407 (line in Coconut source)
        if TYPE_CHECKING:  #1407 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1407 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing):  #1407 (line in Coconut source)
            _coconut_match_temp_145 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1407 (line in Coconut source)
            if _coconut_match_temp_145 is not None:  #1407 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1407 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1407 (line in Coconut source)
            return _coconut_tail_call_of(field)(obj, key, tp)  #1407 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1403 (line in Coconut source)
        if TYPE_CHECKING:  #1403 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1403 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1403 (line in Coconut source)
                _coconut.match_already_handled()  #1403 (line in Coconut source)
            else:  #1403 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1403 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1403 (line in Coconut source)

    raise _coconut_MatchError('match omittedField(tp):', _coconut_case_match_to_5)  #1403 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldOmit)  #1394 (line in Coconut source)


parseField = field  #1410 (line in Coconut source)
parseFieldMaybe = fieldMaybe  #1411 (line in Coconut source)
parseFieldMaybe_ = fieldMaybe_  #1412 (line in Coconut source)
parseFieldOmit = fieldOmit  #1413 (line in Coconut source)


@_coconut_tco  #1416 (line in Coconut source)
def parseIndexedJSON(parser: _coconut.typing.Callable[[Value], Either], i: int, v: Value) -> Either:  #1416 (line in Coconut source)
    """
    parseIndexedJSON :: (Value -> Parser a) -> Int -> Value -> Parser a
    -- parses an element of an Array, adding its index to an error
    """  #1420 (line in Coconut source)
    return _coconut_tail_call_of(_at)(f"[{i}]", parser(v))  #1421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIndexedJSON)  #1416 (line in Coconut source)


@_coconut_tco  #1424 (line in Coconut source)
def listParser(parser: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1424 (line in Coconut source)
    """
    listParser :: (Value -> Parser a) -> Value -> Parser [a]
    """  #1427 (line in Coconut source)
    return _coconut_tail_call_of(withArray)(  #1428 (line in Coconut source)
        "[]",  #1429 (line in Coconut source)
        lambda xs: _sequence((parseIndexedJSON(parser, i, x) for i, x in enumerate(xs))),  #1430 (line in Coconut source)
        v)  #1431 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(listParser)  #1424 (line in Coconut source)


@_coconut_tco  #1438 (line in Coconut source)
def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #1438 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #1442 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #1443 (line in Coconut source)


# Instances for the prelude's own types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #1438 (line in Coconut source)


@_coconut_tco  #1449 (line in Coconut source)
def _parse_text(name: str, parser: _coconut.typing.Callable[[str], Maybe[T.Any]], text: str) -> Either:  #1449 (line in Coconut source)
    _coconut_case_match_to_6 = parser(text)  #1450 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1451 (line in Coconut source)
    if TYPE_CHECKING:  #1451 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1451 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1451 (line in Coconut source)
        x = _coconut_sentinel  #1451 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Just):  #1451 (line in Coconut source)
        _coconut_match_temp_146 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #1451 (line in Coconut source)
        if _coconut_match_temp_146 is not None:  #1451 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_146[0]  #1451 (line in Coconut source)
            _coconut_case_match_check_6 = True  #1451 (line in Coconut source)
    if _coconut_case_match_check_6:  #1451 (line in Coconut source)
        x = _coconut_match_set_name_x  #1451 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1451 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #1451 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1452 (line in Coconut source)
        if TYPE_CHECKING:  #1452 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1452 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Nothing):  #1452 (line in Coconut source)
            _coconut_match_temp_147 = _coconut_match_fields(_coconut_case_match_to_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1452 (line in Coconut source)
            if _coconut_match_temp_147 is not None:  #1452 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1452 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1452 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"could not parse {name}: {text!r}")  #1452 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #1450 (line in Coconut source)
        if TYPE_CHECKING:  #1450 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1450 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1450 (line in Coconut source)
                _coconut.match_already_handled()  #1450 (line in Coconut source)
            else:  #1450 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #1450 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1450 (line in Coconut source)

    raise _coconut_MatchError('match parser(text):', _coconut_case_match_to_6)  #1450 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_text)  #1449 (line in Coconut source)


@_coconut_tco  #1455 (line in Coconut source)
def _parse_iso(tp: T.Any, text: str) -> Maybe[T.Any]:  #1455 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(iso8601ParseM(tp, text), nothing)  #1456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_iso)  #1455 (line in Coconut source)


@instance(Day, TimeOfDay, LocalTime, Month, CalendarDiffDays, CalendarDiffTime)  #1460 (line in Coconut source)
class _ISO8601JSON():  #1461 (line in Coconut source)
    """The types that are written in their ISO 8601 formats."""  #1462 (line in Coconut source)

    @_coconut_tco  #1464 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1464 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1464 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1466 (line in Coconut source)
        return String(iso8601Show(self))  #1466 (line in Coconut source)


    @classmethod  #1468 (line in Coconut source)
    @_coconut_tco  #1469 (line in Coconut source)
    def __parseJSONKey__(cls, text: str) -> Either:  #1469 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1469 (line in Coconut source)
            cls.__name__, _coconut_partial(_parse_iso, cls), text)  #1470 (line in Coconut source)


    @classmethod  #1473 (line in Coconut source)
    @_coconut_tco  #1474 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1474 (line in Coconut source)
        return _coconut_tail_call_of(withText)(  #1474 (line in Coconut source)
            cls.__name__, _coconut_partial(fromJSONKey, cls), v)  #1475 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1474 (line in Coconut source)

@_coconut_tco  #1479 (line in Coconut source)
def _parse_zoned(text: str) -> Maybe[ZonedTime]:  #1479 (line in Coconut source)
    """A time with an offset, which can be Z, and with a space for the T."""  #1480 (line in Coconut source)
    return _coconut_tail_call_of(_parse_iso)(ZonedTime, _re.sub("Z$", "+00:00", text.replace(" ", "T", 1)))  #1481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_zoned)  #1479 (line in Coconut source)


@instance(ZonedTime)  #1484 (line in Coconut source)
class _ZonedTimeJSON():  #1485 (line in Coconut source)
    @_coconut_tco  #1486 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1486 (line in Coconut source)
        return _coconut_tail_call_of((_re.sub))(r"\+00:00$", "Z", iso8601Show(self))  #1486 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1488 (line in Coconut source)
        return String(_ZonedTimeJSON.__toJSONKey__(self))  #1488 (line in Coconut source)


    @staticmethod  #1490 (line in Coconut source)
    @_coconut_tco  #1491 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1491 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1491 (line in Coconut source)
            "ZonedTime", _parse_zoned, text)  #1492 (line in Coconut source)


    @staticmethod  #1495 (line in Coconut source)
    @_coconut_tco  #1496 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1496 (line in Coconut source)
        return _coconut_tail_call_of(withText)(  #1496 (line in Coconut source)
            "ZonedTime", _coconut_partial(fromJSONKey, ZonedTime), v)  #1497 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1496 (line in Coconut source)

@instance(UTCTime)  #1501 (line in Coconut source)
class _UTCTimeJSON():  #1502 (line in Coconut source)
    @_coconut_tco  #1503 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1503 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1503 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1505 (line in Coconut source)
        return String(iso8601Show(self))  #1505 (line in Coconut source)


    @staticmethod  #1507 (line in Coconut source)
    @_coconut_tco  #1508 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1508 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("UTCTime", lambda s: (fmap)(zonedTimeToUTC, _parse_zoned(s)), text)  #1509 (line in Coconut source)


    @staticmethod  #1511 (line in Coconut source)
    @_coconut_tco  #1512 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1512 (line in Coconut source)
        return _coconut_tail_call_of(withText)("UTCTime", _coconut_partial(fromJSONKey, UTCTime), v)  #1512 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1512 (line in Coconut source)

def _number(x: _Fraction) -> Value:  #1515 (line in Coconut source)
    """The Number for x, or the nearest one to it if its digits never end."""  #1516 (line in Coconut source)
    return Number(  #1517 (line in Coconut source)
        x.numerator  #1518 (line in Coconut source)
        if x.denominator == 1  #1519 (line in Coconut source)
        else maybe(float(x), _simplest, _terminating(x)))  #1520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #1515 (line in Coconut source)


@instance(Scientific)  #1524 (line in Coconut source)
class _ScientificJSON():  #1525 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1526 (line in Coconut source)
        return str(self)  #1526 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1528 (line in Coconut source)
        return Number(_plainest(T.cast(Scientific, self)))  #1528 (line in Coconut source)


    @staticmethod  #1530 (line in Coconut source)
    @_coconut_tco  #1531 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1531 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1531 (line in Coconut source)
            "Scientific", _from_text, text)  #1532 (line in Coconut source)


    @staticmethod  #1535 (line in Coconut source)
    @_coconut_tco  #1536 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1536 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(  #1536 (line in Coconut source)
            "Scientific", _coconut_base_compose(_as_scientific, (Right, 0, False)), v)  #1537 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1536 (line in Coconut source)

@instance(DiffTime, NominalDiffTime)  #1541 (line in Coconut source)
class _DiffTimeJSON():  #1542 (line in Coconut source)
    """Lengths of time, as numbers of seconds."""  #1543 (line in Coconut source)

    @_coconut_tco  #1545 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1545 (line in Coconut source)
        return _coconut_tail_call_of(_number)(T.cast(DiffTime, self).seconds())  #1545 (line in Coconut source)


    @classmethod  #1547 (line in Coconut source)
    @_coconut_tco  #1548 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1548 (line in Coconut source)
        _coconut_where_to_diff_time_0: T.Any = (  #1550 (line in Coconut source)
            secondsToDiffTime  #1551 (line in Coconut source)
            if (issubclass)(cls, DiffTime)  #1552 (line in Coconut source)
            else secondsToNominalDiffTime)  #1553 (line in Coconut source)


        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, _coconut_where_to_diff_time_0), 0, False)), v)  #1549 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1550 (line in Coconut source)

deriveJSON(defaultOptions._replace(constructorTagModifier=((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))))(DayOfWeek)  #1557 (line in Coconut source)


@instance(Fixed)  #1560 (line in Coconut source)
class _FixedJSON():  #1561 (line in Coconut source)
    @_coconut_tco  #1562 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1562 (line in Coconut source)
        return _coconut_tail_call_of(_number)(_Fraction(T.cast(Fixed, self)))  #1562 (line in Coconut source)


    @classmethod  #1564 (line in Coconut source)
    @_coconut_tco  #1565 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1565 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(  #1565 (line in Coconut source)
            cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, cls), 0, False)), v)  #1566 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1565 (line in Coconut source)

@instance(_Fraction)  #1570 (line in Coconut source)
class _RatioJSON():  #1571 (line in Coconut source)
    @_coconut_tco  #1572 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1572 (line in Coconut source)
        return _coconut_tail_call_of(object)(  #1573 (line in Coconut source)
            numerator=T.cast(_Fraction, self).numerator,  #1574 (line in Coconut source)
            denominator=T.cast(_Fraction, self).denominator)  #1575 (line in Coconut source)


    @staticmethod  #1578 (line in Coconut source)
    @_coconut_tco  #1579 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1579 (line in Coconut source)
        return _coconut_tail_call_of(withObject("Rational", lambda o: (_both)(field(o, "numerator", int), field(o, "denominator", int)), v).__bind__)(  #1580 (line in Coconut source)
            _ratio)  #1581 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1580 (line in Coconut source)

if TYPE_CHECKING:  #1585 (line in Coconut source)
    @_coconut_tco  #1585 (line in Coconut source)
    def _ratio(parts: (_coconut.typing.Tuple[int, int])) -> Either:  #1585 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #1585 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #1585 (line in Coconut source)
                pass  #1585 (line in Coconut source)
            else:  #1585 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1585 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #1587 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2 and _coconut.bool():  #1587 (line in Coconut source)
            _coconut_case_item_29 = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #1587 (line in Coconut source)
            assert _coconut_case_item_29 == 0  #1587 (line in Coconut source)
            return Left("Ratio has zero denominator")  #1587 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #1588 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #1588 (line in Coconut source)
            n = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #1588 (line in Coconut source)
            d = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #1588 (line in Coconut source)
            return Right(_Fraction(n, d))  #1588 (line in Coconut source)


        raise _coconut.NotImplementedError  #1585 (line in Coconut source)
else:  #1585 (line in Coconut source)
    @_coconut_tco  #1585 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[int, int])', "return": 'Either'})  #1585 (line in Coconut source)
    def _ratio(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1585 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #1585 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1585 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1585 (line in Coconut source)
        if not _coconut_match_check_10:  #1587 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1587 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[0]  #1587 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list) or _coconut.isinstance(_coconut_match_temp_148, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_148) == 2) and (_coconut_match_temp_148[1] == 0):  #1587 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1587 (line in Coconut source)
                        _coconut_match_check_10 = True  #1587 (line in Coconut source)
            if _coconut_match_check_10:  #1587 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_148, _coconut.str_like_types)):  #1587 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, 0))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1587 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Ratio has zero denominator")  #1587 (line in Coconut source)

        if not _coconut_match_check_10:  #1588 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1588 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[0]  #1588 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list) or _coconut.isinstance(_coconut_match_temp_149, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_149) == 2):  #1588 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_149[0]  #1588 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_149[1]  #1588 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1588 (line in Coconut source)
                        _coconut_match_check_10 = True  #1588 (line in Coconut source)
            if _coconut_match_check_10:  #1588 (line in Coconut source)
                n = _coconut_match_set_name_n  #1588 (line in Coconut source)
                d = _coconut_match_set_name_d  #1588 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_149, _coconut.str_like_types)):  #1588 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1588 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(n, d))  #1588 (line in Coconut source)



        if _coconut_match_check_10 is False:  #1585 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ratio', _coconut_match_args, _coconut_match_kwargs)  #1585 (line in Coconut source)




@instance(NonEmpty)  #1591 (line in Coconut source)
class _NonEmptyJSON():  #1592 (line in Coconut source)
    @_coconut_tco  # type: ignore  #1593 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1593 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)([self.head, *self.tail])  # type: ignore  #1593 (line in Coconut source)


    @staticmethod  #1595 (line in Coconut source)
    @_coconut_tco  #1596 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1596 (line in Coconut source)
        return _coconut_tail_call_of(_parse(  #1596 (line in Coconut source)
            T.List[tp], v  #1597 (line in Coconut source)
            ).__bind__)(_nonempty)  #1598 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1596 (line in Coconut source)

if TYPE_CHECKING:  #1601 (line in Coconut source)
    @_coconut_tco  #1601 (line in Coconut source)
    def _nonempty(xs: T.List[T.Any]) -> Either:  #1601 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #1603 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) >= 1:  #1603 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #1603 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(xs)[1:]  #1603 (line in Coconut source)
            return Right(NonEmpty(x, _coconut_case_xs_0))  #1603 (line in Coconut source)
        return Left("parsing NonEmpty failed, unexpected empty list")  #1604 (line in Coconut source)


else:  #1601 (line in Coconut source)
    @_coconut_tco  #1601 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Either'})  #1601 (line in Coconut source)
    def _nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1601 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #1601 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1601 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1601 (line in Coconut source)
        if not _coconut_match_check_11:  #1603 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1603 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[0]  #1603 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_150, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_150, _coconut.list) or _coconut.isinstance(_coconut_match_temp_150, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_150) >= 1):  #1603 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_150[0]  #1603 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut.list(_coconut_match_temp_150)[1:]  #1603 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_151  #1603 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1603 (line in Coconut source)
                        _coconut_match_check_11 = True  #1603 (line in Coconut source)
            if _coconut_match_check_11:  #1603 (line in Coconut source)
                x = _coconut_match_set_name_x  #1603 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1603 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_150, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_150, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_150, _coconut.str_like_types)):  #1603 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x] + xs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1603 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NonEmpty(x, xs))  #1603 (line in Coconut source)

        if not _coconut_match_check_11:  #1604 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1604 (line in Coconut source)
                if not _coconut_match_kwargs:  #1604 (line in Coconut source)
                    _coconut_match_check_11 = True  #1604 (line in Coconut source)
            if _coconut_match_check_11:  #1604 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing NonEmpty failed, unexpected empty list")  #1604 (line in Coconut source)



        if _coconut_match_check_11 is False:  #1601 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonempty', _coconut_match_args, _coconut_match_kwargs)  #1601 (line in Coconut source)




@instance(Seq)  #1607 (line in Coconut source)
class _SeqJSON():  #1608 (line in Coconut source)
    @_coconut_tco  #1609 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1609 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(T.cast(T.Any, self)))  #1609 (line in Coconut source)


    @staticmethod  #1611 (line in Coconut source)
    @_coconut_tco  #1612 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1612 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: Seq(*xs), _parse(T.List[tp], v))  #1613 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1612 (line in Coconut source)

@instance(Node)  #1617 (line in Coconut source)
class _TreeJSON():  #1618 (line in Coconut source)
    """A Tree, as [its label, [its subtrees]]."""  #1619 (line in Coconut source)

    @_coconut_tco  # type: ignore  #1621 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1621 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)((self.rootLabel, self.subForest))  # type: ignore  #1621 (line in Coconut source)


    @staticmethod  #1623 (line in Coconut source)
    @_coconut_tco  #1624 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1624 (line in Coconut source)
        if TYPE_CHECKING:  #1625 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1626 (line in Coconut source)
        else:  #1625 (line in Coconut source)
            @_coconut_tco  #1625 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1625 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1625 (line in Coconut source)
                if TYPE_CHECKING:  #1625 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut_sentinel  #1625 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut_sentinel  #1625 (line in Coconut source)
                    label = _coconut_sentinel  #1625 (line in Coconut source)
                    forest = _coconut_sentinel  #1625 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1625 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #1625 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1625 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1625 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1625 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1625 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[0]  #1625 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list) or _coconut.isinstance(_coconut_match_temp_152, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_152) == 2)):  #1625 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1625 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_152[0]  #1625 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_match_temp_152[1]  #1625 (line in Coconut source)
                if _coconut_match_kwargs:  #1625 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1625 (line in Coconut source)
                label = _coconut_match_set_name_label  #1625 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #1625 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_152, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_152, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_152, _coconut.str_like_types)):  #1625 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((label, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1625 (line in Coconut source)
                return _coconut_tail_call_of(Node)(label, forest)  #1626 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #1625 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #1626 (line in Coconut source)
            _parse(T.Tuple[tp, T.List[Node[tp]]], v))  #1625 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1625 (line in Coconut source)

@instance(These_)  #1630 (line in Coconut source)
class _TheseJSON():  #1631 (line in Coconut source)
    """{"This": x}, {"That": y}, or both."""  #1632 (line in Coconut source)

    @_coconut_tco  #1634 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1634 (line in Coconut source)
        _coconut_case_match_to_7 = T.cast(These_[T.Any, T.Any], self)  #1635 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #1636 (line in Coconut source)
        if TYPE_CHECKING:  #1636 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1636 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #1636 (line in Coconut source)
            x = _coconut_sentinel  #1636 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, This):  #1636 (line in Coconut source)
            _coconut_match_temp_153 = _coconut_match_fields(_coconut_case_match_to_7, This, 'This', 1)  # type: _coconut_matched_fields  #1636 (line in Coconut source)
            if _coconut_match_temp_153 is not None:  #1636 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_153[0]  #1636 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1636 (line in Coconut source)
        if _coconut_case_match_check_7:  #1636 (line in Coconut source)
            x = _coconut_match_set_name_x  #1636 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1636 (line in Coconut source)
            return _coconut_tail_call_of(object)(This=x)  #1636 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1637 (line in Coconut source)
            if TYPE_CHECKING:  #1637 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1637 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1637 (line in Coconut source)
                y = _coconut_sentinel  #1637 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, That):  #1637 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_fields(_coconut_case_match_to_7, That, 'That', 1)  # type: _coconut_matched_fields  #1637 (line in Coconut source)
                if _coconut_match_temp_154 is not None:  #1637 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_154[0]  #1637 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1637 (line in Coconut source)
            if _coconut_case_match_check_7:  #1637 (line in Coconut source)
                y = _coconut_match_set_name_y  #1637 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1637 (line in Coconut source)
                return _coconut_tail_call_of(object)(That=y)  #1637 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1638 (line in Coconut source)
            if TYPE_CHECKING:  #1638 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1638 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1638 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1638 (line in Coconut source)
                x = _coconut_sentinel  #1638 (line in Coconut source)
                y = _coconut_sentinel  #1638 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, These):  #1638 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_fields(_coconut_case_match_to_7, These, 'These', 2)  # type: _coconut_matched_fields  #1638 (line in Coconut source)
                if _coconut_match_temp_155 is not None:  #1638 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_155[0]  #1638 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_155[1]  #1638 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1638 (line in Coconut source)
            if _coconut_case_match_check_7:  #1638 (line in Coconut source)
                x = _coconut_match_set_name_x  #1638 (line in Coconut source)
                y = _coconut_match_set_name_y  #1638 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1638 (line in Coconut source)
                return _coconut_tail_call_of(object)(This=x, That=y)  #1638 (line in Coconut source)

        if _coconut_case_match_check_7 is False:  #1635 (line in Coconut source)
            if TYPE_CHECKING:  #1635 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1635 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(These, 2)[0] or These):  #1635 (line in Coconut source)
                    _coconut.match_already_handled()  #1635 (line in Coconut source)
                else:  #1635 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_7)  #1635 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_7)  #1635 (line in Coconut source)

        raise _coconut_MatchError('match T.cast(These_[T.Any, T.Any], self):', _coconut_case_match_to_7)  #1635 (line in Coconut source)


    @staticmethod  #1640 (line in Coconut source)
    @_coconut_tco  #1641 (line in Coconut source)
    def __parseJSON__(v: Value, a: T.Any=T.Any, b: T.Any=T.Any) -> Either:  #1641 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("These", _coconut_partial(_parse_these, a, b), v)  #1642 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1642 (line in Coconut source)

@_coconut_tco  #1645 (line in Coconut source)
def _parse_these(a: T.Any, b: T.Any, obj: T.Mapping[str, Value]) -> Either:  #1645 (line in Coconut source)
    _coconut_case_match_to_8 = (set(obj), field(obj, "This", a), field(obj, "That", b))  #1646 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #1647 (line in Coconut source)
    if TYPE_CHECKING:  #1647 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1647 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1647 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #1647 (line in Coconut source)
        x = _coconut_sentinel  #1647 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("This" in _coconut_case_match_to_8[0]):  #1647 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1647 (line in Coconut source)
        _coconut_case_match_check_8 = True  #1647 (line in Coconut source)
    if _coconut_case_match_check_8:  #1647 (line in Coconut source)
        x = _coconut_match_set_name_x  #1647 (line in Coconut source)
    if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1647 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", *()}, x, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1647 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #1647 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(This, x)  #1647 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1648 (line in Coconut source)
        if not TYPE_CHECKING:  #1648 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_8) if (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence)) else -1  #1648 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1648 (line in Coconut source)
            if TYPE_CHECKING:  #1648 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1648 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1648 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1648 (line in Coconut source)
                y = _coconut_sentinel  #1648 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("That" in _coconut_case_match_to_8[0]):  #1648 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1648 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1648 (line in Coconut source)
            if _coconut_case_match_check_8:  #1648 (line in Coconut source)
                y = _coconut_match_set_name_y  #1648 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1648 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"That", *()}, _, y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1648 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1648 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(That, y)  #1648 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1649 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #1649 (line in Coconut source)
            if TYPE_CHECKING:  #1649 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1649 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1649 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #1649 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #1649 (line in Coconut source)
                x = _coconut_sentinel  #1649 (line in Coconut source)
                y = _coconut_sentinel  #1649 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 2) and ("This" in _coconut_case_match_to_8[0]) and ("That" in _coconut_case_match_to_8[0]):  #1649 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1649 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1649 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1649 (line in Coconut source)
            if _coconut_case_match_check_8:  #1649 (line in Coconut source)
                x = _coconut_match_set_name_x  #1649 (line in Coconut source)
                y = _coconut_match_set_name_y  #1649 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1649 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1649 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1649 (line in Coconut source)
            if TYPE_CHECKING:  #1649 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1650 (line in Coconut source)
            else:  #1649 (line in Coconut source)
                @_coconut_tco  #1649 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1649 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1649 (line in Coconut source)
                    if TYPE_CHECKING:  #1649 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #1649 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #1649 (line in Coconut source)
                        x = _coconut_sentinel  #1649 (line in Coconut source)
                        y = _coconut_sentinel  #1649 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1650 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1649 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #1649 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1649 (line in Coconut source)
                    _coconut_match_temp_156 = _coconut_match_args[0]  #1649 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_156, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_156, _coconut.list) or _coconut.isinstance(_coconut_match_temp_156, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_156) == 2)):  #1649 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1649 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_156[0]  #1649 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_156[1]  #1649 (line in Coconut source)
                    if _coconut_match_kwargs:  #1649 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1649 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1649 (line in Coconut source)
                    y = _coconut_match_set_name_y  #1649 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_156, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_156, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_156, _coconut.str_like_types)):  #1649 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1649 (line in Coconut source)
                    return _coconut_tail_call_of(These)(x, y)  #1650 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(  #1649 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (_both)(x, y))  #1650 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing These failed, expected 'This' or 'That' or both")  #1652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_these)  #1645 (line in Coconut source)


def _parse_version(text: str) -> Maybe[Version]:  #1655 (line in Coconut source)
    return ((nothing if  #1664 (line in Coconut source)
        (__coconut_none_coalesce_4__ := next((  #1656 (line in Coconut source)
                Just(version)  #1658 (line in Coconut source)
                for version, rest in readP_to_S(parseVersion, text)  #1659 (line in Coconut source)
                if not rest),  #1660 (line in Coconut source)
            None)) is None else __coconut_none_coalesce_4__))  #1662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_version)  #1655 (line in Coconut source)


@instance(Version)  #1668 (line in Coconut source)
class _VersionJSON():  #1669 (line in Coconut source)
    @_coconut_tco  #1670 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1670 (line in Coconut source)
        return _coconut_tail_call_of(showVersion)(T.cast(Version, self))  #1670 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1672 (line in Coconut source)
        return String(showVersion(T.cast(Version, self)))  #1672 (line in Coconut source)


    @staticmethod  #1674 (line in Coconut source)
    @_coconut_tco  #1675 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1675 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1675 (line in Coconut source)
            "Version", _parse_version, text)  #1676 (line in Coconut source)


    @staticmethod  #1679 (line in Coconut source)
    @_coconut_tco  #1680 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1680 (line in Coconut source)
        return _coconut_tail_call_of(withText)("Version", _coconut_partial(fromJSONKey, Version), v)  #1680 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1680 (line in Coconut source)

__all__ = [  #1683 (line in Coconut source)
    "Value",  #1684 (line in Coconut source)
    "Object",  #1685 (line in Coconut source)
    "Array",  #1686 (line in Coconut source)
    "String",  #1687 (line in Coconut source)
    "Number",  #1688 (line in Coconut source)
    "Bool",  #1689 (line in Coconut source)
    "Null",  #1690 (line in Coconut source)
    "object",  #1691 (line in Coconut source)
    "pair",  #1692 (line in Coconut source)
    "emptyObject",  #1693 (line in Coconut source)
    "emptyArray",  #1694 (line in Coconut source)
    "toJSON",  #1695 (line in Coconut source)
    "encode",  #1696 (line in Coconut source)
    "encodePretty",  #1697 (line in Coconut source)
    "Result",  #1698 (line in Coconut source)
    "Error",  #1699 (line in Coconut source)
    "Success",  #1700 (line in Coconut source)
    "fromJSON",  #1701 (line in Coconut source)
    "parseJSON",  #1702 (line in Coconut source)
    "eitherDecode",  #1703 (line in Coconut source)
    "eitherDecodeStrict",  #1704 (line in Coconut source)
    "decode",  #1705 (line in Coconut source)
    "decodeStrict",  #1706 (line in Coconut source)
    "parseEither",  #1707 (line in Coconut source)
    "parseMaybe",  #1708 (line in Coconut source)
    "withObject",  #1709 (line in Coconut source)
    "withArray",  #1710 (line in Coconut source)
    "withText",  #1711 (line in Coconut source)
    "withScientific",  #1712 (line in Coconut source)
    "withBool",  #1713 (line in Coconut source)
    "field",  #1714 (line in Coconut source)
    "fieldMaybe", "_coconut_op_U2e_U21_U3d",  #1715 (line in Coconut source)
    "pairOmit",  #1717 (line in Coconut source)
    "explicitToField",  #1718 (line in Coconut source)
    "isEmptyArray",  #1719 (line in Coconut source)
    "SumEncoding",  #1720 (line in Coconut source)
    "TaggedObject",  #1721 (line in Coconut source)
    "UntaggedValue",  #1722 (line in Coconut source)
    "ObjectWithSingleField",  #1723 (line in Coconut source)
    "TwoElemArray",  #1724 (line in Coconut source)
    "defaultTaggedObject",  #1725 (line in Coconut source)
    "Options",  #1726 (line in Coconut source)
    "defaultOptions",  #1727 (line in Coconut source)
    "camelTo2",  #1728 (line in Coconut source)
    "omitField",  #1729 (line in Coconut source)
    "genericToJSON",  #1730 (line in Coconut source)
    "toJSONKey",  #1731 (line in Coconut source)
    "fromJSONKey",  #1732 (line in Coconut source)
    "genericParseJSON",  #1733 (line in Coconut source)
    "omittedField",  #1734 (line in Coconut source)
    "deriveJSON",  #1735 (line in Coconut source)
    "decodeStrictText",  #1736 (line in Coconut source)
    "eitherDecodeStrictText",  #1737 (line in Coconut source)
    "decode_",  #1738 (line in Coconut source)
    "eitherDecode_",  #1739 (line in Coconut source)
    "decodeStrict_",  #1740 (line in Coconut source)
    "eitherDecodeStrict_",  #1741 (line in Coconut source)
    "AesonException",  #1742 (line in Coconut source)
    "throwDecode",  #1743 (line in Coconut source)
    "throwDecodeStrict",  #1744 (line in Coconut source)
    "throwDecodeStrictText",  #1745 (line in Coconut source)
    "encodeFile",  #1746 (line in Coconut source)
    "decodeFileStrict",  #1747 (line in Coconut source)
    "eitherDecodeFileStrict",  #1748 (line in Coconut source)
    "decodeFileStrict_",  #1749 (line in Coconut source)
    "eitherDecodeFileStrict_",  #1750 (line in Coconut source)
    "withEmbeddedJSON",  #1751 (line in Coconut source)
    "typeMismatch",  #1752 (line in Coconut source)
    "unexpected",  #1753 (line in Coconut source)
    "parseFail",  #1754 (line in Coconut source)
    "modifyFailure",  #1755 (line in Coconut source)
    "prependFailure",  #1756 (line in Coconut source)
    "withPath", "_coconut_op_U3c_U3f_U3e",  #1757 (line in Coconut source)
    "explicitParseField",  #1759 (line in Coconut source)
    "explicitParseFieldMaybe",  #1760 (line in Coconut source)
    "explicitParseFieldMaybe_",  #1761 (line in Coconut source)
    "fieldMaybe_",  #1762 (line in Coconut source)
    "fieldOmit",  #1763 (line in Coconut source)
    "parseField",  #1764 (line in Coconut source)
    "parseFieldMaybe",  #1765 (line in Coconut source)
    "parseFieldMaybe_",  #1766 (line in Coconut source)
    "parseFieldOmit",  #1767 (line in Coconut source)
    "parseIndexedJSON",  #1768 (line in Coconut source)
    "listParser"]  #1769 (line in Coconut source)
