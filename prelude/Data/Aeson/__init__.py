#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc3cf2184

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.base.classes import Monadic  #54 (line in Coconut source)
from prelude.base.classes import pure  #54 (line in Coconut source)
from prelude.base.deriving import deriving  #55 (line in Coconut source)
from prelude.base.deriving import Read  #55 (line in Coconut source)
from prelude.base.show import showParen  #56 (line in Coconut source)
from prelude.base.show import showString  #56 (line in Coconut source)
from prelude.base.show import showsPrec  #56 (line in Coconut source)
from prelude.base.instances import defines  #57 (line in Coconut source)
from prelude.base.instances import method  #57 (line in Coconut source)
from prelude.base.instances import instance  #57 (line in Coconut source)
from prelude.base.io import IO  #58 (line in Coconut source)
from prelude.base.newtype import Wrapper  #59 (line in Coconut source)
from prelude.base.types import Maybe  #60 (line in Coconut source)
from prelude.base.types import Just  #60 (line in Coconut source)
from prelude.base.types import Nothing  #60 (line in Coconut source)
from prelude.base.types import nothing  #60 (line in Coconut source)
from prelude.base.types import Either  #60 (line in Coconut source)
from prelude.base.types import Left  #60 (line in Coconut source)
from prelude.base.types import Right  #60 (line in Coconut source)
from prelude.base.types import Unit  #60 (line in Coconut source)
from prelude.base.types import maybe  #60 (line in Coconut source)
from prelude.typevars import TypeForm  #71 (line in Coconut source)
from prelude.util import field_defaults  #72 (line in Coconut source)
from prelude.util import _union_of as _variant_base  #72 (line in Coconut source)
from prelude.util import _union_variants as _cases  #72 (line in Coconut source)
from prelude.util import type_parts  #72 (line in Coconut source)
from prelude.util import field_types  #72 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #79 (line in Coconut source)
from prelude.Data.Aeson.Path import JSONPathElement  #80 (line in Coconut source)
from prelude.Data.Aeson.Path import _element_path  #80 (line in Coconut source)
from prelude.Data.Aeson.Path import _key_path  #80 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #81 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #82 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #83 (line in Coconut source)
from prelude.Data.Scientific import Generic  #83 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #83 (line in Coconut source)
from prelude.Data.Scientific import isInteger  #83 (line in Coconut source)
from prelude.Data.Scientific import _as_scientific  #83 (line in Coconut source)
from prelude.Data.Scientific import _from_text  #83 (line in Coconut source)
from prelude.Data.Scientific import _simplest  #83 (line in Coconut source)
from prelude.Data.Scientific import _terminating  #83 (line in Coconut source)
from prelude.Data.Sequence import Seq  #93 (line in Coconut source)
from prelude.Data.These import These_  #94 (line in Coconut source)
from prelude.Data.These import This  #94 (line in Coconut source)
from prelude.Data.These import That  #94 (line in Coconut source)
from prelude.Data.These import These  #94 (line in Coconut source)
from prelude.Data.Time import Day  #95 (line in Coconut source)
from prelude.Data.Time import DayOfWeek  #95 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #95 (line in Coconut source)
from prelude.Data.Time import LocalTime  #95 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #95 (line in Coconut source)
from prelude.Data.Time import UTCTime  #95 (line in Coconut source)
from prelude.Data.Time import DiffTime  #95 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #95 (line in Coconut source)
from prelude.Data.Time import CalendarDiffDays  #95 (line in Coconut source)
from prelude.Data.Time import CalendarDiffTime  #95 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #95 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #95 (line in Coconut source)
from prelude.Data.Time import secondsToNominalDiffTime  #95 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #110 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #111 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #111 (line in Coconut source)
from prelude.Data.Tree import Node  #112 (line in Coconut source)
from prelude.Data.Version import Version  #113 (line in Coconut source)
from prelude.Data.Version import showVersion  #113 (line in Coconut source)
from prelude.Data.Version import parseVersion  #113 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #114 (line in Coconut source)


# Values:


@deriving(Read)  #120 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Value'))  #121 (line in Coconut source)
class _coconut_union_Value(_coconut.union_base):  #121 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int, a
    --  float, or (if a float would change or lose any of its digits) a Scientific
    """  #126 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    if TYPE_CHECKING:  #121 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Object], _coconut.typing.Type[Array], _coconut.typing.Type[String], _coconut.typing.Type[Number], _coconut.typing.Type[Bool], _coconut.typing.Type[Null]], ...]]'  #121 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #121 (line in Coconut source)
    else:  #121 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'String', 'Number', 'Bool', 'Null')  #121 (line in Coconut source)

    @staticmethod  #139 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def __arbitrary__() -> T.Any:  #140 (line in Coconut source)
        """Any JSON value, whose parts share out its size."""  #141 (line in Coconut source)
        from prelude.Test.QuickCheck import sized  #142 (line in Coconut source)
        return _coconut_tail_call_of(sized)(_arbitrary_value)  #143 (line in Coconut source)


    def __shrink__(self: Value) -> _coconut.typing.Iterable[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #145 (line in Coconut source)
        from prelude.Test.QuickCheck import shrink  #146 (line in Coconut source)
        _coconut_case_match_to_0 = self  #147 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #148 (line in Coconut source)
        if TYPE_CHECKING:  #148 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #148 (line in Coconut source)
            _coconut_match_set_name_items = _coconut.unmatched  #148 (line in Coconut source)
            items = _coconut.unmatched  #148 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Object):  #148 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Object, 'Object', 1)  #148 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #148 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_0[0]  #148 (line in Coconut source)
                _coconut_case_match_check_0 = True  #148 (line in Coconut source)
        if _coconut_case_match_check_0:  #148 (line in Coconut source)
            items = _coconut_match_set_name_items  #148 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #148 (line in Coconut source)
            return (map)(  #148 (line in Coconut source)
                lambda xs: Object(frozendict(xs)),  #149 (line in Coconut source)
                shrink(T.Dict[str, Value], items))  #148 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut.unmatched  #151 (line in Coconut source)
                elems = _coconut.unmatched  #151 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Array):  #151 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Array, 'Array', 1)  #151 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #151 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_1[0]  #151 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_case_match_check_0:  #151 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #151 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
                return (map)(_coconut_base_compose(tuple, (Array, 0, False)), shrink(T.List[Value], elems))  #151 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #152 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  #152 (line in Coconut source)
                text = _coconut.unmatched  #152 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, String):  #152 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, String, 'String', 1)  #152 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #152 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_2[0]  #152 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_case_match_check_0:  #152 (line in Coconut source)
                text = _coconut_match_set_name_text  #152 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
                return (map)(String, shrink(str, text))  #152 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #153 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #153 (line in Coconut source)
                n = _coconut.unmatched  #153 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Number):  #153 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, Number, 'Number', 1)  #153 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #153 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3[0]  #153 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_case_match_check_0:  #153 (line in Coconut source)
                n = _coconut_match_set_name_n  #153 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
                return (map)(Number, shrink(type(n), n))  #153 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #154 (line in Coconut source)
                b = _coconut.unmatched  #154 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Bool):  #154 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, Bool, 'Bool', 1)  #154 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #154 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_4[0]  #154 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_case_match_check_0:  #154 (line in Coconut source)
                b = _coconut_match_set_name_b  #154 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
                return (map)(Bool, shrink(bool, b))  #154 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #155 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Null):  #155 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, Null, 'Null', 0)  #155 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #155 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #155 (line in Coconut source)
                return ()  #155 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Object) or _coconut.isinstance(_coconut_case_match_to_0, Array) or _coconut.isinstance(_coconut_case_match_to_0, String) or _coconut.isinstance(_coconut_case_match_to_0, Number) or _coconut.isinstance(_coconut_case_match_to_0, Bool) or _coconut.isinstance(_coconut_case_match_to_0, Null):  #147 (line in Coconut source)
                    _coconut.match_already_handled()  #147 (line in Coconut source)
                else:  #147 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #147 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #147 (line in Coconut source)

        raise _coconut_MatchError('match self:', _coconut_case_match_to_0)  #147 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #121 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.NamedTuple("Object", [("items", 'T.Mapping[str, Value]')]), _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('items',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        items: T.Mapping[str, Value]  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #127 (line in Coconut source)

class Array(_coconut_union_Value, _coconut.NamedTuple("Array", [("elems", 'T.Tuple[Value, ...]')]), _coconut.union_variant):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('elems',)  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        elems: T.Tuple[Value, ...]  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)

    @_coconut_tco  #130 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #130 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_forward_compose(showsPrec(11, list(self.elems)), showString("Array ")))  #131 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elems',))  #131 (line in Coconut source)

class String(_coconut_union_Value, _coconut.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('text',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        text: str  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #133 (line in Coconut source)
class Number(_coconut_union_Value, _coconut.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float, Scientific]')]), _coconut.union_variant):  #134 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('n',)  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        n: _coconut.typing.Union[int, float, Scientific]  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #134 (line in Coconut source)
class Bool(_coconut_union_Value, _coconut.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('b',)  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        b: bool  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b,) = _coconut.data_field_getters(1)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b',))  #135 (line in Coconut source)
class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #136 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ()  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    Value: _coconut.typing.TypeAlias = Object | Array | String | Number | Bool | Null  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, String, Number, Bool, Null)  #121 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #121 (line in Coconut source)
    Value = _coconut_union_Value  #121 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def _arbitrary_value(size: int) -> T.Any:  #158 (line in Coconut source)
    from prelude.Test.QuickCheck import arbitrary  #159 (line in Coconut source)
    from prelude.Test.QuickCheck import elements  #159 (line in Coconut source)
    from prelude.Test.QuickCheck import listOf  #159 (line in Coconut source)
    from prelude.Test.QuickCheck import oneof  #159 (line in Coconut source)
    from prelude.Test.QuickCheck import resize  #159 (line in Coconut source)
    texts = arbitrary(str)  #160 (line in Coconut source)
    parts = resize(size // 4, arbitrary(Value))  #161 (line in Coconut source)
    leaves = [  #162 (line in Coconut source)
        elements([Null(), Bool(True), Bool(False)]),  #163 (line in Coconut source)
        (fmap)(String, texts),  #164 (line in Coconut source)
        (fmap)(Number, arbitrary(int)),  #165 (line in Coconut source)
        (fmap)(_coconut_base_compose(_plainest, (Number, 0, False)), arbitrary(Scientific))]  #166 (line in Coconut source)
    return _coconut_tail_call_of(oneof)(leaves if size < 2 else leaves + [  #168 (line in Coconut source)
        (fmap)(_coconut_base_compose(tuple, (Array, 0, False)), listOf(parts)),  #169 (line in Coconut source)
        (fmap)(_coconut_base_compose(frozendict, (Object, 0, False)), listOf(liftA2((_coconut_comma_op), texts, parts)))])  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_value)  #158 (line in Coconut source)


def _value_type_name(v: T.Any) -> str:  #174 (line in Coconut source)
    return (type(v).__name__ if (isinstance)(v, Value) else "a non-Value")  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #174 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #179 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #184 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(  #186 (line in Coconut source)
        kwargs.items())  #187 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #179 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #191 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #194 (line in Coconut source)
    return (key, toJSON(value))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #191 (line in Coconut source)


def pairOmit(key: str, value: T.Any) -> T.List[(_coconut.typing.Tuple[str, Value])]:  #198 (line in Coconut source)
    """
    (.?=) :: ToJSON v => Key -> v -> [Pair]
    -- no pairs at all if value is Nothing (or None), otherwise one:
    --  object([pair("a", 1), *pairOmit("b", b)])
    """  #203 (line in Coconut source)
    return [] if omitField(value) else [pair(key, value),]  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairOmit)  #198 (line in Coconut source)


def explicitToField(encoder: _coconut.typing.Callable[[T.Any], Value], key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #207 (line in Coconut source)
    """
    explicitToField :: (v -> Value) -> Key -> v -> Pair
    """  #210 (line in Coconut source)
    return (key, encoder(value))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitToField)  #207 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)
emptyArray: Value = Array(())  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)


def isEmptyArray(v: Value) -> bool:  #218 (line in Coconut source)
    """
    isEmptyArray :: Value -> Bool
    """  #221 (line in Coconut source)
    return v == emptyArray  #222 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyArray)  #218 (line in Coconut source)


class _coconut_union_SumEncoding(_coconut.union_base):  #228 (line in Coconut source)
    """
    data SumEncoding
        = TaggedObject {tagFieldName :: String, contentsFieldName :: String}
        | UntaggedValue | ObjectWithSingleField | TwoElemArray
    -- how to write which variant of a union a value is: in a field beside
    --  the variant's own, not at all, as {name: fields}, or as [name, fields]
    --  (the fields of a data type always have names, so contentsFieldName
    --  goes unused)
    """  #237 (line in Coconut source)
    __slots__ = ()  #228 (line in Coconut source)
    if TYPE_CHECKING:  #228 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TaggedObject], _coconut.typing.Type[UntaggedValue], _coconut.typing.Type[ObjectWithSingleField], _coconut.typing.Type[TwoElemArray]], ...]]'  #228 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SumEncoding]]'  #228 (line in Coconut source)
    else:  #228 (line in Coconut source)
        _coconut_union_variants = ('TaggedObject', 'UntaggedValue', 'ObjectWithSingleField', 'TwoElemArray')  #228 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SumEncoding = _coconut.class_named(_coconut_py_str('SumEncoding'))(_coconut_union_SumEncoding)  #228 (line in Coconut source)
class TaggedObject(_coconut_union_SumEncoding, _coconut.NamedTuple("TaggedObject", [("tagFieldName", 'str'), ("contentsFieldName", 'str')]), _coconut.union_variant):  #238 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ('tagFieldName', 'contentsFieldName')  #238 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        tagFieldName: str  #238 (line in Coconut source)
        contentsFieldName: str  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tagFieldName, contentsFieldName,) = _coconut.data_field_getters(2)  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)
    def __new__(cls, tagFieldName: str="tag", contentsFieldName: str="contents"):  #238 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tagFieldName, contentsFieldName))  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #238 (line in Coconut source)
        _field_defaults = {"tagFieldName": __new__.__defaults__[0], "contentsFieldName": __new__.__defaults__[1]}  #238 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tagFieldName', 'contentsFieldName'))  #238 (line in Coconut source)
class UntaggedValue(_coconut_union_SumEncoding, _coconut.collections.namedtuple("UntaggedValue", ()), _coconut.union_variant):  #239 (line in Coconut source)
    __slots__ = ()  #239 (line in Coconut source)
    _coconut_is_data = True  #239 (line in Coconut source)
    __match_args__ = ()  #239 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #239 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #239 (line in Coconut source)
    def __eq__(self, other):  #239 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #239 (line in Coconut source)
    def __hash__(self):  #239 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #239 (line in Coconut source)
    if not TYPE_CHECKING:  #239 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #239 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #239 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #239 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #239 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #239 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #239 (line in Coconut source)

class ObjectWithSingleField(_coconut_union_SumEncoding, _coconut.collections.namedtuple("ObjectWithSingleField", ()), _coconut.union_variant):  #240 (line in Coconut source)
    __slots__ = ()  #240 (line in Coconut source)
    _coconut_is_data = True  #240 (line in Coconut source)
    __match_args__ = ()  #240 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #240 (line in Coconut source)
    def __eq__(self, other):  #240 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #240 (line in Coconut source)
    def __hash__(self):  #240 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #240 (line in Coconut source)
    if not TYPE_CHECKING:  #240 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #240 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #240 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #240 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #240 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #240 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #240 (line in Coconut source)

class TwoElemArray(_coconut_union_SumEncoding, _coconut.collections.namedtuple("TwoElemArray", ()), _coconut.union_variant):  #241 (line in Coconut source)
    __slots__ = ()  #241 (line in Coconut source)
    _coconut_is_data = True  #241 (line in Coconut source)
    __match_args__ = ()  #241 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #241 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #241 (line in Coconut source)
    def __eq__(self, other):  #241 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #241 (line in Coconut source)
    def __hash__(self):  #241 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #241 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #241 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #241 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #241 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #241 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #241 (line in Coconut source)



#: defaultTaggedObject :: SumEncoding
if TYPE_CHECKING:  #228 (line in Coconut source)
    SumEncoding: _coconut.typing.TypeAlias = TaggedObject | UntaggedValue | ObjectWithSingleField | TwoElemArray  #228 (line in Coconut source)
else:  #228 (line in Coconut source)
    _coconut_union_SumEncoding.__union_variants__ = (TaggedObject, UntaggedValue, ObjectWithSingleField, TwoElemArray)  #228 (line in Coconut source)
    _coconut_union_SumEncoding.__union__ = _coconut_union_SumEncoding  #228 (line in Coconut source)
    SumEncoding = _coconut_union_SumEncoding  #228 (line in Coconut source)

defaultTaggedObject: SumEncoding = TaggedObject("tag", "contents")  #245 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)


class Options(_coconut.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]'), ("constructorTagModifier", '_coconut.typing.Callable[[str], str]'), ("allNullaryToStringTag", 'bool'), ("omitNothingFields", 'bool'), ("allowOmittedFields", 'bool'), ("sumEncoding", 'SumEncoding'), ("unwrapUnaryRecords", 'bool'), ("tagSingleConstructors", 'bool'), ("rejectUnknownFields", 'bool')])):  #248 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String, ...}
    -- how a data type converts to and from JSON, with aeson's fields:
    --  change defaultOptions with _replace
    """  #263 (line in Coconut source)


    #: defaultOptions :: Options
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields')  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #248 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]  #248 (line in Coconut source)
        allNullaryToStringTag: bool  #248 (line in Coconut source)
        omitNothingFields: bool  #248 (line in Coconut source)
        allowOmittedFields: bool  #248 (line in Coconut source)
        sumEncoding: SumEncoding  #248 (line in Coconut source)
        unwrapUnaryRecords: bool  #248 (line in Coconut source)
        tagSingleConstructors: bool  #248 (line in Coconut source)
        rejectUnknownFields: bool  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields,) = _coconut.data_field_getters(9)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)
    def __new__(cls,  #248 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident,  #249 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]=ident,  #250 (line in Coconut source)
        allNullaryToStringTag: bool=True,  #251 (line in Coconut source)
        omitNothingFields: bool=False,  #252 (line in Coconut source)
        allowOmittedFields: bool=True,  #253 (line in Coconut source)
        sumEncoding: SumEncoding=defaultTaggedObject,  #254 (line in Coconut source)
        unwrapUnaryRecords: bool=False,  #255 (line in Coconut source)
        tagSingleConstructors: bool=False,  #256 (line in Coconut source)
        rejectUnknownFields: bool=False):  #257 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #248 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0], "constructorTagModifier": __new__.__defaults__[1], "allNullaryToStringTag": __new__.__defaults__[2], "omitNothingFields": __new__.__defaults__[3], "allowOmittedFields": __new__.__defaults__[4], "sumEncoding": __new__.__defaults__[5], "unwrapUnaryRecords": __new__.__defaults__[6], "tagSingleConstructors": __new__.__defaults__[7], "rejectUnknownFields": __new__.__defaults__[8]}  #248 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields'))  #248 (line in Coconut source)

defaultOptions = Options()  #267 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def camelTo2(sep: str, name: str) -> str:  #270 (line in Coconut source)
    """
    camelTo2 :: Char -> String -> String
    -- camelTo2("_", "CamelAPICase") == "camel_api_case"
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(((_re.sub)(r"([a-z0-9])([A-Z])", fr"\1{sep}\2",  #275 (line in Coconut source)
        (_re.sub)(r"([^\W_])([A-Z][a-z])", fr"\1{sep}\2", name)))  #277 (line in Coconut source)
        .lower)()  #279 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(camelTo2)  #270 (line in Coconut source)


def _all_nullary(base: T.Any) -> bool:  #286 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #286 (line in Coconut source)


if TYPE_CHECKING:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def toJSON(x: T.Any) -> Value:  #290 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #290 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #309 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #295 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #295 (line in Coconut source)
            _coconut_case_x_0 = x  #295 (line in Coconut source)
            return _coconut_case_x_0  #295 (line in Coconut source)
        _coconut_case_x_1 = x  #296 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toJSON__"):  #296 (line in Coconut source)
            return toJSON(method(_coconut_case_x_1, "__toJSON__")())  #296 (line in Coconut source)
        if x is None:  #297 (line in Coconut source)
            return Null()  #297 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #298 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #298 (line in Coconut source)
            return Bool(_coconut_case_x_2)  #298 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #299 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_3, float) and _math.isnan(_coconut_case_x_3):  #299 (line in Coconut source)
            return Null()  #299 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #300 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_4, float) and _math.isinf(_coconut_case_x_4):  #302 (line in Coconut source)
            return String("+inf" if _coconut_case_x_4 > 0 else "-inf")  #303 (line in Coconut source)
        _coconut_case_item_0 = x  #304 (line in Coconut source)
        if _coconut.bool():  #304 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #304 (line in Coconut source)
            return Number(_coconut_case_x_5)  #304 (line in Coconut source)
        if _coconut.isinstance(x, str):  #305 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #305 (line in Coconut source)
            return String(_coconut_case_x_6)  #305 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #306 (line in Coconut source)
            y = _coconut_sentinel  #306 (line in Coconut source)
            return toJSON(y)  #306 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #307 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #307 (line in Coconut source)
            return Null()  #307 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #308 (line in Coconut source)
            l = _coconut_sentinel  #308 (line in Coconut source)
            return Object(_coconut_frozendict({"Left": toJSON(l)}))  #308 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #309 (line in Coconut source)
            r = _coconut_sentinel  #309 (line in Coconut source)
            return Object(_coconut_frozendict({"Right": toJSON(r)}))  #309 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #310 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #310 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #310 (line in Coconut source)
            return toJSON(_coconut_case_x_7.unwrap())  #310 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #311 (line in Coconut source)
        if (hasattr)(_coconut_case_x_8, "_fields"):  #311 (line in Coconut source)
            return genericToJSON(defaultOptions, _coconut_case_x_8)  #311 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #312 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #312 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #312 (line in Coconut source)
            return _mapping_to_json(_coconut_case_x_9)  #312 (line in Coconut source)
        _coconut_case_item_1 = x  #313 (line in Coconut source)
        if _coconut.bool():  #313 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #313 (line in Coconut source)
            return Array(  #313 (line in Coconut source)
                tuple(map(toJSON, _sorted_if_possible(_coconut_case_x_10))))  #314 (line in Coconut source)
        _coconut_case_item_2 = x  #316 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #316 (line in Coconut source)
        if _coconut.bool():  #318 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #316 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_4)  #318 (line in Coconut source)
            if not (_coconut.isinstance)(_coconut_case_x_11, (bytes, bytearray)):  #318 (line in Coconut source)
                return Array(tuple(map(toJSON, _coconut_case_x_11)))  #319 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  #320 (line in Coconut source)
        raise TypeError(f"no ToJSON instance for {type(_coconut_case_x_12).__name__}")  #321 (line in Coconut source)


else:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #290 (line in Coconut source)
    def toJSON(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #290 (line in Coconut source)
        while True:  #290 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #290 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #290 (line in Coconut source)
            if not _coconut_match_check_0:  #295 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #295 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #295 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Value):  #295 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #295 (line in Coconut source)
                        if not _coconut_match_kwargs:  #295 (line in Coconut source)
                            _coconut_match_check_0 = True  #295 (line in Coconut source)
                if _coconut_match_check_0:  #295 (line in Coconut source)
                    x = _coconut_match_set_name_x  #295 (line in Coconut source)

                    return x  #295 (line in Coconut source)

            if not _coconut_match_check_0:  #296 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #296 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #296 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #296 (line in Coconut source)
                    if not _coconut_match_kwargs:  #296 (line in Coconut source)
                        _coconut_match_check_0 = True  #296 (line in Coconut source)
                if _coconut_match_check_0:  #296 (line in Coconut source)
                    x = _coconut_match_set_name_x  #296 (line in Coconut source)
                    if (defines)(x, "__toJSON__"):  #296 (line in Coconut source)

                        try:  #296 (line in Coconut source)
                            _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #296 (line in Coconut source)
                        except _coconut.NameError:  #296 (line in Coconut source)
                            _coconut_tre_check_0 = False  #296 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #296 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (method(x, "__toJSON__")(),), {}  #296 (line in Coconut source)
                            continue  #296 (line in Coconut source)
                        else:  #296 (line in Coconut source)
                            return _coconut_tail_call_of(toJSON)(method(x, "__toJSON__")())  #296 (line in Coconut source)

                    else:  #296 (line in Coconut source)
                        _coconut_match_check_0 = False  #296 (line in Coconut source)

            if not _coconut_match_check_0:  #297 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #297 (line in Coconut source)
                if _coconut_match_args_len == 1:  #297 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_0 = True  #297 (line in Coconut source)
                if _coconut_match_check_0:  #297 (line in Coconut source)

                    return Null()  #297 (line in Coconut source)

            if not _coconut_match_check_0:  #298 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #298 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_8, bool):  #298 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_0 = True  #298 (line in Coconut source)
                if _coconut_match_check_0:  #298 (line in Coconut source)
                    x = _coconut_match_set_name_x  #298 (line in Coconut source)

                    return Bool(x)  #298 (line in Coconut source)

            if not _coconut_match_check_0:  #299 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #299 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #299 (line in Coconut source)
                    if not _coconut_match_kwargs:  #299 (line in Coconut source)
                        _coconut_match_check_0 = True  #299 (line in Coconut source)
                if _coconut_match_check_0:  #299 (line in Coconut source)
                    x = _coconut_match_set_name_x  #299 (line in Coconut source)
                    if (_coconut.isinstance)(x, float) and _math.isnan(x):  #299 (line in Coconut source)

                        return Null()  #299 (line in Coconut source)
                    else:  #299 (line in Coconut source)
                        _coconut_match_check_0 = False  #299 (line in Coconut source)

            if not _coconut_match_check_0:  #300 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #300 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #300 (line in Coconut source)
                    if not _coconut_match_kwargs:  #300 (line in Coconut source)
                        _coconut_match_check_0 = True  #300 (line in Coconut source)
                if _coconut_match_check_0:  #300 (line in Coconut source)
                    x = _coconut_match_set_name_x  #300 (line in Coconut source)
                    if (_coconut.isinstance)(x, float) and _math.isinf(x):  #302 (line in Coconut source)

                        return String("+inf" if x > 0 else "-inf")  #303 (line in Coconut source)
                    else:  #302 (line in Coconut source)
                        _coconut_match_check_0 = False  #300 (line in Coconut source)

            if not _coconut_match_check_0:  #304 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #304 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_11, (int, float)):  #304 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #304 (line in Coconut source)
                            _coconut_match_check_0 = True  #304 (line in Coconut source)
                if _coconut_match_check_0:  #304 (line in Coconut source)
                    x = _coconut_match_set_name_x  #304 (line in Coconut source)

                    return Number(x)  #304 (line in Coconut source)

            if not _coconut_match_check_0:  #305 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #305 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #305 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #305 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_12, str):  #305 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_0 = True  #305 (line in Coconut source)
                if _coconut_match_check_0:  #305 (line in Coconut source)
                    x = _coconut_match_set_name_x  #305 (line in Coconut source)

                    return String(x)  #305 (line in Coconut source)

            if not _coconut_match_check_0:  #306 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
                if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #306 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #306 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #306 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_14[0]  #306 (line in Coconut source)
                            if not _coconut_match_kwargs:  #306 (line in Coconut source)
                                _coconut_match_check_0 = True  #306 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #306 (line in Coconut source)
                            _coconut_match_check_0 = None  #306 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_13, Just, 'Just', 1, ())  #306 (line in Coconut source)
                if _coconut_match_check_0:  #306 (line in Coconut source)
                    y = _coconut_match_set_name_y  #306 (line in Coconut source)

                    try:  #306 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #306 (line in Coconut source)
                    except _coconut.NameError:  #306 (line in Coconut source)
                        _coconut_tre_check_0 = False  #306 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #306 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (y,), {}  #306 (line in Coconut source)
                        continue  #306 (line in Coconut source)
                    else:  #306 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(y)  #306 (line in Coconut source)


            if not _coconut_match_check_0:  #307 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #307 (line in Coconut source)
                if _coconut_match_args_len == 1:  #307 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #307 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #307 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #307 (line in Coconut source)
                            if not _coconut_match_kwargs:  #307 (line in Coconut source)
                                _coconut_match_check_0 = True  #307 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #307 (line in Coconut source)
                            _coconut_match_check_0 = None  #307 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #307 (line in Coconut source)
                if _coconut_match_check_0:  #307 (line in Coconut source)

                    return Null()  #307 (line in Coconut source)

            if not _coconut_match_check_0:  #308 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #308 (line in Coconut source)
                if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #308 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #308 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #308 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_18[0]  #308 (line in Coconut source)
                            if not _coconut_match_kwargs:  #308 (line in Coconut source)
                                _coconut_match_check_0 = True  #308 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #308 (line in Coconut source)
                            _coconut_match_check_0 = None  #308 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_17, Left, 'Left', 1, ())  #308 (line in Coconut source)
                if _coconut_match_check_0:  #308 (line in Coconut source)
                    l = _coconut_match_set_name_l  #308 (line in Coconut source)

                    return Object(_coconut_frozendict({"Left": toJSON(l)}))  #308 (line in Coconut source)

            if not _coconut_match_check_0:  #309 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #309 (line in Coconut source)
                if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #309 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #309 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Right, 'Right', 1)  # type: _coconut_matched_fields  #309 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #309 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_20[0]  #309 (line in Coconut source)
                            if not _coconut_match_kwargs:  #309 (line in Coconut source)
                                _coconut_match_check_0 = True  #309 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #309 (line in Coconut source)
                            _coconut_match_check_0 = None  #309 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_19, Right, 'Right', 1, ())  #309 (line in Coconut source)
                if _coconut_match_check_0:  #309 (line in Coconut source)
                    r = _coconut_match_set_name_r  #309 (line in Coconut source)

                    return Object(_coconut_frozendict({"Right": toJSON(r)}))  #309 (line in Coconut source)

            if not _coconut_match_check_0:  #310 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #310 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, Wrapper):  #310 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_0 = True  #310 (line in Coconut source)
                if _coconut_match_check_0:  #310 (line in Coconut source)
                    x = _coconut_match_set_name_x  #310 (line in Coconut source)

                    try:  #310 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #310 (line in Coconut source)
                    except _coconut.NameError:  #310 (line in Coconut source)
                        _coconut_tre_check_0 = False  #310 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #310 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x.unwrap(),), {}  #310 (line in Coconut source)
                        continue  #310 (line in Coconut source)
                    else:  #310 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(x.unwrap())  #310 (line in Coconut source)


            if not _coconut_match_check_0:  #311 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #311 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #311 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #311 (line in Coconut source)
                    if not _coconut_match_kwargs:  #311 (line in Coconut source)
                        _coconut_match_check_0 = True  #311 (line in Coconut source)
                if _coconut_match_check_0:  #311 (line in Coconut source)
                    x = _coconut_match_set_name_x  #311 (line in Coconut source)
                    if (hasattr)(x, "_fields"):  #311 (line in Coconut source)

                        return _coconut_tail_call_of(genericToJSON)(defaultOptions, x)  #311 (line in Coconut source)
                    else:  #311 (line in Coconut source)
                        _coconut_match_check_0 = False  #311 (line in Coconut source)

            if not _coconut_match_check_0:  #312 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #312 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #312 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #312 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, _abc.Mapping):  #312 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_0 = True  #312 (line in Coconut source)
                if _coconut_match_check_0:  #312 (line in Coconut source)
                    x = _coconut_match_set_name_x  #312 (line in Coconut source)

                    return _coconut_tail_call_of(_mapping_to_json)(x)  #312 (line in Coconut source)

            if not _coconut_match_check_0:  #313 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #313 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #313 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #313 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_24, (frozenset, set)):  #313 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_0 = True  #313 (line in Coconut source)
                if _coconut_match_check_0:  #313 (line in Coconut source)
                    x = _coconut_match_set_name_x  #313 (line in Coconut source)

                    return Array(  #313 (line in Coconut source)
                        tuple(map(toJSON, _sorted_if_possible(x))))  #314 (line in Coconut source)

            if not _coconut_match_check_0:  #316 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #316 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #316 (line in Coconut source)
                    if (isinstance)(  #316 (line in Coconut source)
                        _coconut_match_temp_25, _abc.Iterable):  #317 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_0 = True  #316 (line in Coconut source)
                if _coconut_match_check_0:  #316 (line in Coconut source)
                    x = _coconut_match_set_name_x  #316 (line in Coconut source)
                    if not (_coconut.isinstance)(x, (bytes, bytearray)):  #318 (line in Coconut source)

                        return Array(tuple(map(toJSON, x)))  #319 (line in Coconut source)
                    else:  #318 (line in Coconut source)
                        _coconut_match_check_0 = False  #316 (line in Coconut source)

            if not _coconut_match_check_0:  #320 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #320 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #320 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #320 (line in Coconut source)
                    if not _coconut_match_kwargs:  #320 (line in Coconut source)
                        _coconut_match_check_0 = True  #320 (line in Coconut source)
                if _coconut_match_check_0:  #320 (line in Coconut source)
                    x = _coconut_match_set_name_x  #320 (line in Coconut source)

                    raise TypeError(f"no ToJSON instance for {type(x).__name__}")  #321 (line in Coconut source)



            if not _coconut_match_check_0:  #290 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #290 (line in Coconut source)
            return None  #290 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #290 (line in Coconut source)



def omitField(x: T.Any) -> bool:  #324 (line in Coconut source)
    """
    omitField :: ToJSON a => a -> Bool
    -- whether omitNothingFields and pairOmit leave x out
    """  #328 (line in Coconut source)
    return x is None or (isinstance)(x, Nothing)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omitField)  #324 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #332 (line in Coconut source)
    return (sorted(xs)  #333 (line in Coconut source)
        if all(((isinstance)(x, (int, float, str, Scientific)) for x in xs))  #334 (line in Coconut source)
        else list(xs))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #332 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def genericToJSON(opts: Options, x: T.Any) -> Value:  #339 (line in Coconut source)
    """
    genericToJSON :: (Generic a, GToJSON (Rep a)) => Options -> a -> Value
    -- the Value for a data type (or a variant of a union), as opts say
    """  #343 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #349 (line in Coconut source)
    _coconut_where_name_0 = opts.constructorTagModifier(type(x).__name__)  #350 (line in Coconut source)


    if _coconut_where_base_0 is not None or opts.tagSingleConstructors:  #346 (line in Coconut source)
        return _coconut_tail_call_of(_encode_variant)(opts, _coconut_where_name_0, x)  #345 (line in Coconut source)
    return _coconut_tail_call_of(_encode_fields)(opts, x)  #347 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToJSON)  #339 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def _encode_fields(opts: Options, x: T.Any) -> Value:  #353 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(x._fields) == 1 and _variant_base(type(x)) is None:  #355 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(getattr(x, x._fields[0]))  #354 (line in Coconut source)
    return Object(  #356 (line in Coconut source)
                _coconut_frozendict({opts.fieldLabelModifier(name): toJSON(getattr(x, name)) for name in x._fields  #358 (line in Coconut source)
                if not (opts.omitNothingFields and omitField(getattr(x, name)))}))  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_fields)  #353 (line in Coconut source)


def _encode_variant(opts: Options, name: str, x: T.Any) -> Value:  #365 (line in Coconut source)
    if (  #366 (line in Coconut source)
        opts.allNullaryToStringTag  #367 (line in Coconut source)
        and _all_nullary((type(x) if (__coconut_none_coalesce_0__ := _variant_base(type(x))) is None else __coconut_none_coalesce_0__))  #368 (line in Coconut source)
        and not x._fields):  #369 (line in Coconut source)
        return String(name)  #371 (line in Coconut source)
    fields = _encode_fields(opts, x)  #372 (line in Coconut source)
    _coconut_case_match_to_1 = opts.sumEncoding  #373 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #374 (line in Coconut source)
    if TYPE_CHECKING:  #374 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #374 (line in Coconut source)
        _coconut_match_set_name_tag = _coconut.unmatched  #374 (line in Coconut source)
        tag = _coconut.unmatched  #374 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject):  #374 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TaggedObject and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, TaggedObject, 'TaggedObject', 2)  #374 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #374 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_match_temp_27[0]  #374 (line in Coconut source)
            _coconut_case_match_check_1 = True  #374 (line in Coconut source)
    if _coconut_case_match_check_1:  #374 (line in Coconut source)
        tag = _coconut_match_set_name_tag  #374 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #374 (line in Coconut source)
        return Object(  #374 (line in Coconut source)
            _coconut_frozendict({tag: String(name)}) | T.cast(T.Any, fields).items)  #375 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #377 (line in Coconut source)
        if TYPE_CHECKING:  #377 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #377 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue):  #377 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is UntaggedValue and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, UntaggedValue, 'UntaggedValue', 0)  #377 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #377 (line in Coconut source)
                _coconut_case_match_check_1 = True  #377 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #377 (line in Coconut source)
            return fields if x._fields else String(name)  #377 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #378 (line in Coconut source)
        if TYPE_CHECKING:  #378 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #378 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField):  #378 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ObjectWithSingleField and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #378 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #378 (line in Coconut source)
                _coconut_case_match_check_1 = True  #378 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #378 (line in Coconut source)
            return Object(  #378 (line in Coconut source)
                _coconut_frozendict({name: fields if x._fields else emptyArray}))  #379 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #381 (line in Coconut source)
        if TYPE_CHECKING:  #381 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #381 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #381 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TwoElemArray and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, TwoElemArray, 'TwoElemArray', 0)  #381 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #381 (line in Coconut source)
                _coconut_case_match_check_1 = True  #381 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #381 (line in Coconut source)
            return Array((String(name), fields if x._fields else emptyArray))  #381 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #373 (line in Coconut source)
        if TYPE_CHECKING:  #373 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #373 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject) or _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue) or _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField) or _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #373 (line in Coconut source)
                _coconut.match_already_handled()  #373 (line in Coconut source)
            else:  #373 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #373 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #373 (line in Coconut source)

    raise _coconut_MatchError('return match opts.sumEncoding:', _coconut_case_match_to_1)  #373 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_variant)  #365 (line in Coconut source)


if TYPE_CHECKING:  #384 (line in Coconut source)
    @_coconut_tco  #384 (line in Coconut source)
    def toJSONKey(x: T.Any) -> Maybe[str]:  #384 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #384 (line in Coconut source)

        _coconut_case_x_13 = x  #393 (line in Coconut source)
        if (defines)(_coconut_case_x_13, "__toJSONKey__"):  #393 (line in Coconut source)
            return Just(method(_coconut_case_x_13, "__toJSONKey__")())  #393 (line in Coconut source)
        if _coconut.isinstance(x, str):  #394 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #394 (line in Coconut source)
            return Just(_coconut_case_x_14)  #394 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #395 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #395 (line in Coconut source)
            return Just("true" if _coconut_case_x_15 else "false")  #395 (line in Coconut source)
        _coconut_case_item_3 = x  #396 (line in Coconut source)
        if _coconut.bool():  #396 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #396 (line in Coconut source)
            return Just(repr(_coconut_case_x_16))  #396 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #397 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #397 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #397 (line in Coconut source)
            return toJSONKey(_coconut_case_x_17.unwrap())  #397 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #398 (line in Coconut source)
        if _variant_base(type(_coconut_case_x_18)) is not None and _all_nullary(_variant_base(type(_coconut_case_x_18))):  #400 (line in Coconut source)
            return Just(type(_coconut_case_x_18).__name__)  #401 (line in Coconut source)
        return nothing  #402 (line in Coconut source)


else:  #384 (line in Coconut source)
    @_coconut_tco  #384 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Maybe[str]'})  #384 (line in Coconut source)
    def toJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #384 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #384 (line in Coconut source)
        while True:  #384 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #384 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #384 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #384 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #384 (line in Coconut source)
            if not _coconut_match_check_1:  #393 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #393 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #393 (line in Coconut source)
                    if not _coconut_match_kwargs:  #393 (line in Coconut source)
                        _coconut_match_check_1 = True  #393 (line in Coconut source)
                if _coconut_match_check_1:  #393 (line in Coconut source)
                    x = _coconut_match_set_name_x  #393 (line in Coconut source)
                    if (defines)(x, "__toJSONKey__"):  #393 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(method(x, "__toJSONKey__")())  #393 (line in Coconut source)
                    else:  #393 (line in Coconut source)
                        _coconut_match_check_1 = False  #393 (line in Coconut source)

            if not _coconut_match_check_1:  #394 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #394 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #394 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #394 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_32, str):  #394 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_1 = True  #394 (line in Coconut source)
                if _coconut_match_check_1:  #394 (line in Coconut source)
                    x = _coconut_match_set_name_x  #394 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #394 (line in Coconut source)

            if not _coconut_match_check_1:  #395 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #395 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #395 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_33, bool):  #395 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_1 = True  #395 (line in Coconut source)
                if _coconut_match_check_1:  #395 (line in Coconut source)
                    x = _coconut_match_set_name_x  #395 (line in Coconut source)

                    return _coconut_tail_call_of(Just)("true" if x else "false")  #395 (line in Coconut source)

            if not _coconut_match_check_1:  #396 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #396 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #396 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_34, (int, float)):  #396 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_1 = True  #396 (line in Coconut source)
                if _coconut_match_check_1:  #396 (line in Coconut source)
                    x = _coconut_match_set_name_x  #396 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(repr(x))  #396 (line in Coconut source)

            if not _coconut_match_check_1:  #397 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #397 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #397 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #397 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_35, Wrapper):  #397 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35  #397 (line in Coconut source)
                        if not _coconut_match_kwargs:  #397 (line in Coconut source)
                            _coconut_match_check_1 = True  #397 (line in Coconut source)
                if _coconut_match_check_1:  #397 (line in Coconut source)
                    x = _coconut_match_set_name_x  #397 (line in Coconut source)

                    try:  #397 (line in Coconut source)
                        _coconut_tre_check_0 = toJSONKey is _coconut_recursive_func_1  #397 (line in Coconut source)
                    except _coconut.NameError:  #397 (line in Coconut source)
                        _coconut_tre_check_0 = False  #397 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #397 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x.unwrap(),), {}  #397 (line in Coconut source)
                        continue  #397 (line in Coconut source)
                    else:  #397 (line in Coconut source)
                        return _coconut_tail_call_of(toJSONKey)(x.unwrap())  #397 (line in Coconut source)


            if not _coconut_match_check_1:  #398 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #398 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #398 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #398 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #398 (line in Coconut source)
                    if not _coconut_match_kwargs:  #398 (line in Coconut source)
                        _coconut_match_check_1 = True  #398 (line in Coconut source)
                if _coconut_match_check_1:  #398 (line in Coconut source)
                    x = _coconut_match_set_name_x  #398 (line in Coconut source)
                    if _variant_base(type(x)) is not None and _all_nullary(_variant_base(type(x))):  #400 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(type(x).__name__)  #401 (line in Coconut source)
                    else:  #400 (line in Coconut source)
                        _coconut_match_check_1 = False  #398 (line in Coconut source)

            if not _coconut_match_check_1:  #402 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #402 (line in Coconut source)
                if _coconut_match_args_len == 1:  #402 (line in Coconut source)
                    if not _coconut_match_kwargs:  #402 (line in Coconut source)
                        _coconut_match_check_1 = True  #402 (line in Coconut source)
                if _coconut_match_check_1:  #402 (line in Coconut source)

                    return nothing  #402 (line in Coconut source)



            if _coconut_match_check_1 is False:  #384 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSONKey', _coconut_match_args, _coconut_match_kwargs)  #384 (line in Coconut source)
            return None  #384 (line in Coconut source)

    _coconut_recursive_func_1 = toJSONKey  #384 (line in Coconut source)



def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #405 (line in Coconut source)
    _coconut_where_keys_0 = (  #410 (line in Coconut source)
        (tuple)(  #413 (line in Coconut source)
        (map)(toJSONKey,  #412 (line in Coconut source)
        m.keys())))  #411 (line in Coconut source)


    return (Object(_coconut_frozendict({T.cast(T.Any, k).x: toJSON(v) for k, v in zip(_coconut_where_keys_0, m.values())}))  #406 (line in Coconut source)
        if all(((isinstance)(k, Just) for k in _coconut_where_keys_0))  #407 (line in Coconut source)
        else Array(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items()))))  #408 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #405 (line in Coconut source)


def _python_number(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float]:  #417 (line in Coconut source)
    return (float(n) if (isinstance)(n, Scientific) else n)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_number)  #417 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def _plain(v: Value, number: _coconut.typing.Callable[[T.Any], T.Any]=_python_number) -> T.Any:  #422 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #423 (line in Coconut source)
    _coconut_case_match_to_2 = v  #424 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #425 (line in Coconut source)
    if TYPE_CHECKING:  #425 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #425 (line in Coconut source)
        _coconut_match_set_name_items = _coconut.unmatched  #425 (line in Coconut source)
        items = _coconut.unmatched  #425 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Object):  #425 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_case_match_to_2, Object, 'Object', 1)  #425 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #425 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_37[0]  #425 (line in Coconut source)
            _coconut_case_match_check_2 = True  #425 (line in Coconut source)
    if _coconut_case_match_check_2:  #425 (line in Coconut source)
        items = _coconut_match_set_name_items  #425 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #425 (line in Coconut source)
        return {k: _plain(item, number) for k, item in items.items()}  #426 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #427 (line in Coconut source)
        if TYPE_CHECKING:  #427 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #427 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut.unmatched  #427 (line in Coconut source)
            elems = _coconut.unmatched  #427 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Array):  #427 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_case_match_to_2, Array, 'Array', 1)  #427 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #427 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_38[0]  #427 (line in Coconut source)
                _coconut_case_match_check_2 = True  #427 (line in Coconut source)
        if _coconut_case_match_check_2:  #427 (line in Coconut source)
            elems = _coconut_match_set_name_elems  #427 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #427 (line in Coconut source)
            return [_plain(e, number) for e in elems]  #428 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #429 (line in Coconut source)
        if TYPE_CHECKING:  #429 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #429 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #429 (line in Coconut source)
            text = _coconut.unmatched  #429 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, String):  #429 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_case_match_to_2, String, 'String', 1)  #429 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #429 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_39[0]  #429 (line in Coconut source)
                _coconut_case_match_check_2 = True  #429 (line in Coconut source)
        if _coconut_case_match_check_2:  #429 (line in Coconut source)
            text = _coconut_match_set_name_text  #429 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #429 (line in Coconut source)
            return text  #430 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #431 (line in Coconut source)
        if TYPE_CHECKING:  #431 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #431 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #431 (line in Coconut source)
            n = _coconut.unmatched  #431 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Number):  #431 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_case_match_to_2, Number, 'Number', 1)  #431 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #431 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_40[0]  #431 (line in Coconut source)
                _coconut_case_match_check_2 = True  #431 (line in Coconut source)
        if _coconut_case_match_check_2:  #431 (line in Coconut source)
            n = _coconut_match_set_name_n  #431 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #431 (line in Coconut source)
            return _coconut_tail_call_of(number)(n)  #432 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #433 (line in Coconut source)
        if TYPE_CHECKING:  #433 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #433 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #433 (line in Coconut source)
            b = _coconut.unmatched  #433 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Bool):  #433 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_case_match_to_2, Bool, 'Bool', 1)  #433 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #433 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_41[0]  #433 (line in Coconut source)
                _coconut_case_match_check_2 = True  #433 (line in Coconut source)
        if _coconut_case_match_check_2:  #433 (line in Coconut source)
            b = _coconut_match_set_name_b  #433 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #433 (line in Coconut source)
            return b  #434 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #435 (line in Coconut source)
        return None  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #422 (line in Coconut source)


def _from_plain(x: T.Any) -> Value:  #439 (line in Coconut source)
    """The Value for json.loads's result."""  #440 (line in Coconut source)
    _coconut_case_match_to_3 = x  #441 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #442 (line in Coconut source)
    if TYPE_CHECKING:  #442 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #442 (line in Coconut source)
    if _coconut_case_match_to_3 is None:  #442 (line in Coconut source)
        _coconut_case_match_check_3 = True  #442 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #442 (line in Coconut source)
        return Null()  #443 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #444 (line in Coconut source)
        if TYPE_CHECKING:  #444 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #444 (line in Coconut source)
            assert x is not None  #444 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_3, bool, 'bool', 0) is not None)):  #444 (line in Coconut source)
            _coconut_case_match_check_3 = True  #444 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #444 (line in Coconut source)
            if TYPE_CHECKING:  #444 (line in Coconut source)
                assert _coconut.isinstance(x, bool)  #444 (line in Coconut source)
            return Bool(x)  #445 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #446 (line in Coconut source)
        if TYPE_CHECKING:  #446 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #446 (line in Coconut source)
            assert not _coconut.isinstance(x, bool)  #446 (line in Coconut source)
        _coconut_case_match_check_3 = True  #446 (line in Coconut source)
        if _coconut_case_match_check_3:  #446 (line in Coconut source)
            _coconut_case_match_check_3 = False  #446 (line in Coconut source)
            if not _coconut_case_match_check_3:  #446 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_3, int, 'int', 0) is not None)):  #446 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #446 (line in Coconut source)

            if not _coconut_case_match_check_3:  #446 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_3, float, 'float', 0) is not None)):  #446 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #446 (line in Coconut source)

            if not _coconut_case_match_check_3:  #446 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Scientific if TYPE_CHECKING or _coconut_type(Scientific) is _coconut_type else _coconut_checkable(Scientific)):  #446 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_3, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #446 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #446 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #446 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #446 (line in Coconut source)
            if TYPE_CHECKING:  #446 (line in Coconut source)
                assert _coconut.isinstance(x, (int, float, Scientific))  #446 (line in Coconut source)
            return Number(x)  #447 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #448 (line in Coconut source)
        if TYPE_CHECKING:  #448 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #448 (line in Coconut source)
            assert not _coconut.isinstance(x, (int, float, _coconut.unhandled_data_type(Scientific, 2)[0] or Scientific))  #448 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_3, str, 'str', 0) is not None)):  #448 (line in Coconut source)
            _coconut_case_match_check_3 = True  #448 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #448 (line in Coconut source)
            if TYPE_CHECKING:  #448 (line in Coconut source)
                assert _coconut.isinstance(x, str)  #448 (line in Coconut source)
            return String(x)  #449 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #450 (line in Coconut source)
        if TYPE_CHECKING:  #450 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #450 (line in Coconut source)
            assert not _coconut.isinstance(x, str)  #450 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, list)) and ((list is _coconut.list or _coconut_match_fields(_coconut_case_match_to_3, list, 'list', 0) is not None)):  #450 (line in Coconut source)
            _coconut_case_match_check_3 = True  #450 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #450 (line in Coconut source)
            if TYPE_CHECKING:  #450 (line in Coconut source)
                assert _coconut.isinstance(x, list)  #450 (line in Coconut source)
            return Array(tuple(map(_from_plain, x)))  #451 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #452 (line in Coconut source)
        if TYPE_CHECKING:  #452 (line in Coconut source)
            assert not _coconut.isinstance(x, list)  #452 (line in Coconut source)
        return Object(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #439 (line in Coconut source)


class _NeedsAllDigits(Exception):  #456 (line in Coconut source)
    """Raised for a Value with a number that json.dumps would write as a different one."""  #457 (line in Coconut source)


if TYPE_CHECKING:  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def _plainest(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float, Scientific]:  #460 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #460 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #465 (line in Coconut source)
        if not (isinstance)(n, Scientific):  #463 (line in Coconut source)
            return n  #463 (line in Coconut source)
        # (up to the exponent that aeson writes an integer out in full for)
        if _coconut.isinstance(n, Scientific):  #465 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Scientific)(n))[1]  #465 (line in Coconut source)
            _coconut_case_n_0 = n  #465 (line in Coconut source)
            if e <= 1024 and isInteger(_coconut_case_n_0):  #465 (line in Coconut source)
                return int(_coconut_case_n_0)  #465 (line in Coconut source)
        _coconut_case_n_1 = _coconut_sentinel  #466 (line in Coconut source)
        return _simplest(_coconut_case_n_1)  #466 (line in Coconut source)


else:  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": '_coconut.typing.Union[int, float, Scientific]'})  #460 (line in Coconut source)
    def _plainest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #460 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #460 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #460 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #460 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #460 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #460 (line in Coconut source)
        if not _coconut_match_check_2:  #463 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #463 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #463 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #463 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_43  #463 (line in Coconut source)
                if not _coconut_match_kwargs:  #463 (line in Coconut source)
                    _coconut_match_check_2 = True  #463 (line in Coconut source)
            if _coconut_match_check_2:  #463 (line in Coconut source)
                n = _coconut_match_set_name_n  #463 (line in Coconut source)
                if not (isinstance)(n, Scientific):  #463 (line in Coconut source)

                    return n  #463 (line in Coconut source)

                else:  #463 (line in Coconut source)
                    _coconut_match_check_2 = False  #463 (line in Coconut source)

        if not _coconut_match_check_2:  #465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #465 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #465 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #465 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Scientific if TYPE_CHECKING or _coconut_type(Scientific) is _coconut_type else _coconut_checkable(Scientific)):  #465 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_44  #465 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #465 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #465 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_45[1]  #465 (line in Coconut source)
                        if not _coconut_match_kwargs:  #465 (line in Coconut source)
                            _coconut_match_check_2 = True  #465 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #465 (line in Coconut source)
                        _coconut_match_check_2 = None  #465 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_44, Scientific, 'Scientific', 2, ())  #465 (line in Coconut source)
            if _coconut_match_check_2:  #465 (line in Coconut source)
                n = _coconut_match_set_name_n  #465 (line in Coconut source)
                e = _coconut_match_set_name_e  #465 (line in Coconut source)
                if e <= 1024 and isInteger(n):  #465 (line in Coconut source)

                    return int(n)  #465 (line in Coconut source)
                else:  #465 (line in Coconut source)
                    _coconut_match_check_2 = False  #465 (line in Coconut source)

        if not _coconut_match_check_2:  #466 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #466 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #466 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #466 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_46  #466 (line in Coconut source)
                if not _coconut_match_kwargs:  #466 (line in Coconut source)
                    _coconut_match_check_2 = True  #466 (line in Coconut source)
            if _coconut_match_check_2:  #466 (line in Coconut source)
                n = _coconut_match_set_name_n  #466 (line in Coconut source)

                return _coconut_tail_call_of(_simplest)(n)  #466 (line in Coconut source)



        if not _coconut_match_check_2:  #460 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plainest', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #460 (line in Coconut source)




def _dumpable(n: _coconut.typing.Union[int, float, Scientific]) -> T.Any:  #469 (line in Coconut source)
    """A number for json.dumps to write."""  #470 (line in Coconut source)
    plain = _plainest(n)  #471 (line in Coconut source)
    if (isinstance)(plain, Scientific):  #472 (line in Coconut source)
        raise _NeedsAllDigits()  #473 (line in Coconut source)
    return plain  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumpable)  #469 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def _dumps(v: Value, indent: _coconut.typing.Optional[int]) -> bytes:  #477 (line in Coconut source)
    try:  #478 (line in Coconut source)
        text = _json.dumps(_plain(v, _dumpable), **_style(indent))  #479 (line in Coconut source)
    except _NeedsAllDigits:  #480 (line in Coconut source)
        return _coconut_tail_call_of(_written(indent, "\n", v).encode)("utf-8")  #481 (line in Coconut source)
    return _coconut_tail_call_of(text.encode)("utf-8")  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumps)  #477 (line in Coconut source)


def _style(indent: _coconut.typing.Optional[int]) -> dict[str, T.Any]:  #485 (line in Coconut source)
    return {  #486 (line in Coconut source)
        "indent": indent,  #487 (line in Coconut source)
        "separators": (",", ":" if indent is None else ": "),  #488 (line in Coconut source)
        "ensure_ascii": False,  #489 (line in Coconut source)
        "allow_nan": False}  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style)  #485 (line in Coconut source)


if TYPE_CHECKING:  #494 (line in Coconut source)
    @_coconut_tco  #494 (line in Coconut source)
    def _written(indent: _coconut.typing.Optional[int], margin: str, v: Value) -> str:  #494 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #494 (line in Coconut source)

        if _coconut.isinstance(v, Object):  #497 (line in Coconut source)
            items = v.items  #497 (line in Coconut source)
            if items:  #497 (line in Coconut source)
                colon = ":" if indent is None else ": "  #498 (line in Coconut source)
                inner = margin + " " * ((0 if indent is None else indent))  #499 (line in Coconut source)
                return _bracketed("{", "}", indent, margin, [  #500 (line in Coconut source)
                    _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item)  #501 (line in Coconut source)
                    for k, item in items.items()])  #502 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #504 (line in Coconut source)
            elems = v.elems  #504 (line in Coconut source)
            if elems:  #504 (line in Coconut source)
                return _bracketed(  #505 (line in Coconut source)
                    "[",  #506 (line in Coconut source)
                    "]",  #507 (line in Coconut source)
                    indent,  #508 (line in Coconut source)
                    margin,  #509 (line in Coconut source)
                    [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #510 (line in Coconut source)
        if _coconut.isinstance(v, Number):  #515 (line in Coconut source)
            n = v.n  #516 (line in Coconut source)
            if (isinstance)(_plainest(n), Scientific):  #516 (line in Coconut source)
                return formatScientific(Generic(), nothing, T.cast(T.Any, n))  #517 (line in Coconut source)
        return _json.dumps(_plain(v, _dumpable), **_style(indent))  #518 (line in Coconut source)


else:  #494 (line in Coconut source)
    @_coconut_tco  #494 (line in Coconut source)
    @_coconut_match_params('0 indent, margin, v', {"indent": '_coconut.typing.Optional[int]', "margin": 'str', "v": 'Value', "return": 'str'})  #494 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #494 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #494 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #494 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #494 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #494 (line in Coconut source)
        if not _coconut_match_check_3:  #497 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #497 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #497 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #497 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #497 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Object):  #497 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_match_temp_47, Object, 'Object', 1)  #497 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #497 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_48[0]  #497 (line in Coconut source)
                        if not _coconut_match_kwargs:  #497 (line in Coconut source)
                            _coconut_match_check_3 = True  #497 (line in Coconut source)
            if _coconut_match_check_3:  #497 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #497 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #497 (line in Coconut source)
                items = _coconut_match_set_name_items  #497 (line in Coconut source)
                if items:  #497 (line in Coconut source)

                    colon = ":" if indent is None else ": "  #498 (line in Coconut source)
                    inner = margin + " " * ((0 if indent is None else indent))  #499 (line in Coconut source)
                    return _coconut_tail_call_of(_bracketed)("{", "}", indent, margin, [  #500 (line in Coconut source)
                        _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item)  #501 (line in Coconut source)
                        for k, item in items.items()])  #502 (line in Coconut source)
                else:  #497 (line in Coconut source)
                    _coconut_match_check_3 = False  #497 (line in Coconut source)

        if not _coconut_match_check_3:  #504 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #504 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #504 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #504 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #504 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Array):  #504 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_49, Array, 'Array', 1)  #504 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #504 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_50[0]  #504 (line in Coconut source)
                        if not _coconut_match_kwargs:  #504 (line in Coconut source)
                            _coconut_match_check_3 = True  #504 (line in Coconut source)
            if _coconut_match_check_3:  #504 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #504 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #504 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #504 (line in Coconut source)
                if elems:  #504 (line in Coconut source)

                    return _coconut_tail_call_of(_bracketed)(  #505 (line in Coconut source)
                        "[",  #506 (line in Coconut source)
                        "]",  #507 (line in Coconut source)
                        indent,  #508 (line in Coconut source)
                        margin,  #509 (line in Coconut source)
                        [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #510 (line in Coconut source)
                else:  #504 (line in Coconut source)
                    _coconut_match_check_3 = False  #504 (line in Coconut source)

        if not _coconut_match_check_3:  #512 (line in Coconut source)
            if _coconut_match_args_len == 3:  #512 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #512 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Number):  #512 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_data_fields(_coconut_match_temp_51, Number, 'Number', 1)  #512 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #512 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_52[0]  #512 (line in Coconut source)
                        if not _coconut_match_kwargs:  #512 (line in Coconut source)
                            _coconut_match_check_3 = True  #512 (line in Coconut source)
            if _coconut_match_check_3:  #512 (line in Coconut source)
                n = _coconut_match_set_name_n  #512 (line in Coconut source)
                if (isinstance)(_plainest(n), Scientific):  #516 (line in Coconut source)

                    return _coconut_tail_call_of(formatScientific)(Generic(), nothing, T.cast(T.Any, n))  #517 (line in Coconut source)
                else:  #516 (line in Coconut source)
                    _coconut_match_check_3 = False  #512 (line in Coconut source)

        if not _coconut_match_check_3:  #518 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("indent" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #518 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #518 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #518 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_53  #518 (line in Coconut source)
                if not _coconut_match_kwargs:  #518 (line in Coconut source)
                    _coconut_match_check_3 = True  #518 (line in Coconut source)
            if _coconut_match_check_3:  #518 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #518 (line in Coconut source)
                v = _coconut_match_set_name_v  #518 (line in Coconut source)

                return _coconut_tail_call_of(_json.dumps)(_plain(v, _dumpable), **_style(indent))  #518 (line in Coconut source)



        if _coconut_match_check_3 is False:  #494 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written', _coconut_match_args, _coconut_match_kwargs)  #494 (line in Coconut source)




def _bracketed(  #521 (line in Coconut source)
    start: str,  #522 (line in Coconut source)
    end: str,  #523 (line in Coconut source)
    indent: _coconut.typing.Optional[int],  #524 (line in Coconut source)
    margin: str,  #525 (line in Coconut source)
    items: T.List[str]  #526 (line in Coconut source)
    ) -> str:  #527 (line in Coconut source)
    _coconut_where_gap_0 = "" if indent is None else margin + " " * indent  #534 (line in Coconut source)


    return (  #528 (line in Coconut source)
        start  #529 (line in Coconut source)
        + f",{_coconut_where_gap_0}".join(["", *items])[1:]  #530 (line in Coconut source)
        + ("" if indent is None else margin)  #531 (line in Coconut source)
        + end)  #532 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #521 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #537 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), None)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #537 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #546 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), indent)  #551 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #546 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #557 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #575 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #580 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Result: 'Result[_coconut.typing.Any]'  #557 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #557 (line in Coconut source)
    """
    data Result a = Error String | Success a
    -- a monad, in which the first Error is the result
    """  #561 (line in Coconut source)
    __slots__ = ()  #557 (line in Coconut source)
    if TYPE_CHECKING:  #557 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #557 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #557 (line in Coconut source)
    else:  #557 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #557 (line in Coconut source)

    @staticmethod  #566 (line in Coconut source)
    def __pure__(x: T.Any) -> Result[T.Any]:  #567 (line in Coconut source)
        return Success(x)  #567 (line in Coconut source)


    @staticmethod  #569 (line in Coconut source)
    def __fail__(msg: str) -> Result[T.Any]:  #570 (line in Coconut source)
        return Error(msg)  #570 (line in Coconut source)


    @staticmethod  #572 (line in Coconut source)
    def __empty__() -> Result[T.Any]:  #573 (line in Coconut source)
        return Error("mzero")  #573 (line in Coconut source)


    if TYPE_CHECKING:  #575 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Result[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #575 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #575 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Error):  #575 (line in Coconut source)
                    pass  #575 (line in Coconut source)
                else:  #575 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #575 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #577 (line in Coconut source)
                x = self.x  #577 (line in Coconut source)
                return Success(func(x))  #577 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #578 (line in Coconut source)
                msg = self.msg  #578 (line in Coconut source)
                return Error(msg)  #578 (line in Coconut source)

            raise _coconut.NotImplementedError  #575 (line in Coconut source)
    else:  #575 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #575 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #575 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #575 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #575 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #575 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #575 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #575 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #575 (line in Coconut source)
            if not _coconut_match_check_4:  #577 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #577 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #577 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #577 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #577 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, Success):  #577 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_54, Success, 'Success', 1)  #577 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_55  #577 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #577 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_56[0]  #577 (line in Coconut source)
                            if not _coconut_match_kwargs:  #577 (line in Coconut source)
                                _coconut_match_check_4 = True  #577 (line in Coconut source)
                if _coconut_match_check_4:  #577 (line in Coconut source)
                    x = _coconut_match_set_name_x  #577 (line in Coconut source)
                    func = _coconut_match_set_name_func  #577 (line in Coconut source)

                    return Success(func(x))  #577 (line in Coconut source)

            if not _coconut_match_check_4:  #578 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #578 (line in Coconut source)
                if _coconut_match_args_len == 2:  #578 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #578 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, Error):  #578 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_57, Error, 'Error', 1)  #578 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #578 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_58[0]  #578 (line in Coconut source)
                            if not _coconut_match_kwargs:  #578 (line in Coconut source)
                                _coconut_match_check_4 = True  #578 (line in Coconut source)
                if _coconut_match_check_4:  #578 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #578 (line in Coconut source)

                    return Error(msg)  #578 (line in Coconut source)


            if _coconut_match_check_4 is False:  #575 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #575 (line in Coconut source)




    if TYPE_CHECKING:  #580 (line in Coconut source)
        @_coconut_tco  #580 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Result[_coconut_typevar_B_1]]) -> Result[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #580 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #580 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Error):  #580 (line in Coconut source)
                    pass  #580 (line in Coconut source)
                else:  #580 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #580 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #582 (line in Coconut source)
                x = self.x  #582 (line in Coconut source)
                return func(x)  #582 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #583 (line in Coconut source)
                msg = self.msg  #583 (line in Coconut source)
                return Error(msg)  #583 (line in Coconut source)

            raise _coconut.NotImplementedError  #580 (line in Coconut source)
    else:  #580 (line in Coconut source)
        @_coconut_tco  #580 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #580 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #580 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #580 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #580 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #580 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #580 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #580 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #580 (line in Coconut source)
            if not _coconut_match_check_5:  #582 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #582 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #582 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0]  #582 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #582 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, Success):  #582 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_59, Success, 'Success', 1)  #582 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_60  #582 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #582 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_61[0]  #582 (line in Coconut source)
                            if not _coconut_match_kwargs:  #582 (line in Coconut source)
                                _coconut_match_check_5 = True  #582 (line in Coconut source)
                if _coconut_match_check_5:  #582 (line in Coconut source)
                    x = _coconut_match_set_name_x  #582 (line in Coconut source)
                    func = _coconut_match_set_name_func  #582 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #582 (line in Coconut source)

            if not _coconut_match_check_5:  #583 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #583 (line in Coconut source)
                if _coconut_match_args_len == 2:  #583 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #583 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Error):  #583 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, Error, 'Error', 1)  #583 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #583 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_63[0]  #583 (line in Coconut source)
                            if not _coconut_match_kwargs:  #583 (line in Coconut source)
                                _coconut_match_check_5 = True  #583 (line in Coconut source)
                if _coconut_match_check_5:  #583 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #583 (line in Coconut source)

                    return Error(msg)  #583 (line in Coconut source)


            if _coconut_match_check_5 is False:  #580 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #580 (line in Coconut source)




    if TYPE_CHECKING:  #585 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]], other: T.Any) -> Result[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #585 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #585 (line in Coconut source)
                if _coconut.isinstance(self, Error) or _coconut.isinstance(self, Success):  #585 (line in Coconut source)
                    pass  #585 (line in Coconut source)
                else:  #585 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #585 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #587 (line in Coconut source)
                return other  #587 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #588 (line in Coconut source)
                x = self  #588 (line in Coconut source)
                return x  #588 (line in Coconut source)

            raise _coconut.NotImplementedError  #585 (line in Coconut source)
    else:  #585 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'Result[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #585 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #585 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #585 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #585 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #585 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #585 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #585 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #585 (line in Coconut source)
            if not _coconut_match_check_6:  #587 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #587 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #587 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #587 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #587 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Error):  #587 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_64, Error, 'Error', 1)  #587 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_65  #587 (line in Coconut source)
                        if _coconut_match_temp_66 is not None:  #587 (line in Coconut source)
                            if not _coconut_match_kwargs:  #587 (line in Coconut source)
                                _coconut_match_check_6 = True  #587 (line in Coconut source)
                if _coconut_match_check_6:  #587 (line in Coconut source)
                    other = _coconut_match_set_name_other  #587 (line in Coconut source)

                    return other  #587 (line in Coconut source)

            if not _coconut_match_check_6:  #588 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #588 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #588 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #588 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #588 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, Success):  #588 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_data_fields(_coconut_match_temp_67, Success, 'Success', 1)  #588 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #588 (line in Coconut source)
                            if not _coconut_match_kwargs:  #588 (line in Coconut source)
                                _coconut_match_check_6 = True  #588 (line in Coconut source)
                if _coconut_match_check_6:  #588 (line in Coconut source)
                    x = _coconut_match_set_name_x  #588 (line in Coconut source)

                    return x  #588 (line in Coconut source)


            if _coconut_match_check_6 is False:  #585 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #585 (line in Coconut source)




    @_coconut_tco  #590 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]], other: T.Any) -> Result[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #590 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #590 (line in Coconut source)


    if TYPE_CHECKING:  #592 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #592 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #592 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Error):  #592 (line in Coconut source)
                    pass  #592 (line in Coconut source)
                else:  #592 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #592 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #594 (line in Coconut source)
                x = self.x  #594 (line in Coconut source)
                return [x,]  #594 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #595 (line in Coconut source)
                return []  #595 (line in Coconut source)

            raise _coconut.NotImplementedError  #592 (line in Coconut source)
    else:  #592 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #592 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #592 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #592 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #592 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #592 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #592 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #592 (line in Coconut source)
            if not _coconut_match_check_7:  #594 (line in Coconut source)
                if _coconut_match_args_len == 1:  #594 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #594 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, Success):  #594 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_data_fields(_coconut_match_temp_69, Success, 'Success', 1)  #594 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #594 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_70[0]  #594 (line in Coconut source)
                            if not _coconut_match_kwargs:  #594 (line in Coconut source)
                                _coconut_match_check_7 = True  #594 (line in Coconut source)
                if _coconut_match_check_7:  #594 (line in Coconut source)
                    x = _coconut_match_set_name_x  #594 (line in Coconut source)

                    return [x,]  #594 (line in Coconut source)

            if not _coconut_match_check_7:  #595 (line in Coconut source)
                if _coconut_match_args_len == 1:  #595 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[0]  #595 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Error):  #595 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_data_fields(_coconut_match_temp_71, Error, 'Error', 1)  #595 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #595 (line in Coconut source)
                            if not _coconut_match_kwargs:  #595 (line in Coconut source)
                                _coconut_match_check_7 = True  #595 (line in Coconut source)
                if _coconut_match_check_7:  #595 (line in Coconut source)

                    return []  #595 (line in Coconut source)


            if _coconut_match_check_7 is False:  #592 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__', _coconut_match_args, _coconut_match_kwargs)  #592 (line in Coconut source)




    if TYPE_CHECKING:  #597 (line in Coconut source)
        @_coconut_tco  #597 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #597 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #597 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Error):  #597 (line in Coconut source)
                    pass  #597 (line in Coconut source)
                else:  #597 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #597 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #599 (line in Coconut source)
                x = self.x  #599 (line in Coconut source)
                return fmap(Success, func(x))  #599 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #600 (line in Coconut source)
                e = self  #600 (line in Coconut source)
                return pure(e)  #600 (line in Coconut source)


            raise _coconut.NotImplementedError  #597 (line in Coconut source)
    else:  #597 (line in Coconut source)
        @_coconut_tco  #597 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #597 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #597 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #597 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #597 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #597 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #597 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #597 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #597 (line in Coconut source)
            if not _coconut_match_check_8:  #599 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #599 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #599 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[0]  #599 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #599 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Success):  #599 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_data_fields(_coconut_match_temp_73, Success, 'Success', 1)  #599 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_74  #599 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #599 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_75[0]  #599 (line in Coconut source)
                            if not _coconut_match_kwargs:  #599 (line in Coconut source)
                                _coconut_match_check_8 = True  #599 (line in Coconut source)
                if _coconut_match_check_8:  #599 (line in Coconut source)
                    x = _coconut_match_set_name_x  #599 (line in Coconut source)
                    func = _coconut_match_set_name_func  #599 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Success, func(x))  #599 (line in Coconut source)

            if not _coconut_match_check_8:  #600 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #600 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #600 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #600 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[0]  #600 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_76, Error):  #600 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_data_fields(_coconut_match_temp_76, Error, 'Error', 1)  #600 (line in Coconut source)
                        if _coconut_match_temp_77 is not None:  #600 (line in Coconut source)
                            if not _coconut_match_kwargs:  #600 (line in Coconut source)
                                _coconut_match_check_8 = True  #600 (line in Coconut source)
                if _coconut_match_check_8:  #600 (line in Coconut source)
                    e = _coconut_match_set_name_e  #600 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(e)  #600 (line in Coconut source)



            if _coconut_match_check_8 is False:  #597 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #597 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #557 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #557 (line in Coconut source)
if TYPE_CHECKING:  #562 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #562 (line in Coconut source)
        __match_args__ = ('msg',)  #562 (line in Coconut source)
        def __new__(cls, msg: 'str') -> 'Error[_coconut.typing.Any]':  #562 (line in Coconut source)
            raise _coconut.NotImplementedError()  #562 (line in Coconut source)
        @_coconut.property  #562 (line in Coconut source)
        def msg(self) -> 'str':  #562 (line in Coconut source)
            raise _coconut.NotImplementedError()  #562 (line in Coconut source)
else:  #562 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.NamedTuple("Error", [("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #562 (line in Coconut source)
        __slots__ = ()  #562 (line in Coconut source)
class Error(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Error[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #562 (line in Coconut source)
    __slots__ = ()  #562 (line in Coconut source)
    _coconut_is_data = True  #562 (line in Coconut source)
    __match_args__ = ('msg',)  #562 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #562 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #562 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #562 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #562 (line in Coconut source)
    def __eq__(self, other):  #562 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #562 (line in Coconut source)
    def __hash__(self):  #562 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #562 (line in Coconut source)
    if not TYPE_CHECKING:  #562 (line in Coconut source)
        msg: str  #562 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #562 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #562 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #562 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #562 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #562 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #562 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #562 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #562 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #562 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #562 (line in Coconut source)
        __iter_getitem__ = None  #562 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #562 (line in Coconut source)
if TYPE_CHECKING:  #563 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #563 (line in Coconut source)
        __match_args__ = ('x',)  #563 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #563 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #563 (line in Coconut source)
        @_coconut.property  #563 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #563 (line in Coconut source)
            raise _coconut.NotImplementedError()  #563 (line in Coconut source)
else:  #563 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.NamedTuple("Success", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #563 (line in Coconut source)
        __slots__ = ()  #563 (line in Coconut source)
class Success(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #563 (line in Coconut source)
    __slots__ = ()  #563 (line in Coconut source)
    _coconut_is_data = True  #563 (line in Coconut source)
    __match_args__ = ('x',)  #563 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #563 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #563 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #563 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #563 (line in Coconut source)
    def __eq__(self, other):  #563 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #563 (line in Coconut source)
    def __hash__(self):  #563 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #563 (line in Coconut source)
    if not TYPE_CHECKING:  #563 (line in Coconut source)
        x: _coconut_typevar_A_0  #563 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #563 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #563 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #563 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #563 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #563 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #563 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #563 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #563 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #563 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #563 (line in Coconut source)
        __iter_getitem__ = None  #563 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #563 (line in Coconut source)

if TYPE_CHECKING:  #557 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]]  #557 (line in Coconut source)
else:  #557 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #557 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #557 (line in Coconut source)
    Result = _coconut_union_Result  #557 (line in Coconut source)

@_coconut_tco  #603 (line in Coconut source)
def _type_name(tp: T.Any) -> str:  #603 (line in Coconut source)
    if TYPE_CHECKING:  #604 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #604 (line in Coconut source)
    else:  #604 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #604 (line in Coconut source)
        if _coconut_tail_operand_0:  #604 (line in Coconut source)
            return _coconut_tail_operand_0  #604 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)("typing.", "")  #604 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #603 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #607 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #608 (line in Coconut source)
        f"parsing {tp_name} failed, expected {expected}, but encountered {_value_type_name(v)}")  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #607 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #613 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #614 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #618 (line in Coconut source)


    if (__coconut_none_coalesce_1__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None:  #615 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #615 (line in Coconut source)
            [r.x for r in _coconut_where_items_1])  #616 (line in Coconut source)
    return __coconut_none_coalesce_1__  #615 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #613 (line in Coconut source)


@_coconut_tco  #621 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #621 (line in Coconut source)
    # prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #623 (line in Coconut source)
        return _coconut_tail_call_of(Left)(path + _path_sep(result.x))  #623 (line in Coconut source)
    return result  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #621 (line in Coconut source)


def _path_sep(msg: str) -> str:  #626 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #626 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #630 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #635 (line in Coconut source)


    return (_coconut_where_origin_0 is Maybe  #631 (line in Coconut source)
        or _coconut_where_origin_0 is Just  #632 (line in Coconut source)
        or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp)))  #633 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #630 (line in Coconut source)


def _is_value_type(origin: T.Any) -> bool:  #638 (line in Coconut source)
    return origin is Value or (_coconut.isinstance)(origin, type) and (issubclass)(origin, Value)  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_value_type)  #638 (line in Coconut source)


def _is_array_type(origin: T.Any) -> bool:  #642 (line in Coconut source)
    return origin is tuple or origin in _SEQUENCES or origin in _SETS  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array_type)  #642 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def _parse(tp: T.Any, v: Value) -> Either:  #646 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #647 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_0 = type_parts(tp)  #649 (line in Coconut source)


    return _coconut_tail_call_of(_parse_as)(_coconut_where_origin_1, _coconut_where_args_0, tp, v)  #648 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #646 (line in Coconut source)


if TYPE_CHECKING:  #652 (line in Coconut source)
    @_coconut_tco  #652 (line in Coconut source)
    def _parse_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, v: Value) -> Either:  #652 (line in Coconut source)
        """_parse, given tp's origin and args."""  #652 (line in Coconut source)

        _coconut_case_item_4 = origin  #655 (line in Coconut source)
        if _coconut.bool():  #656 (line in Coconut source)
            _coconut_case_origin_0 = _coconut_sentinel  #655 (line in Coconut source)
            return (Right(v)  #656 (line in Coconut source)
                if (isinstance)(v, _coconut_case_origin_0)  #657 (line in Coconut source)
                else _mismatch(_type_name(_coconut_case_origin_0), _coconut_case_origin_0.__name__, v))  #658 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #660 (line in Coconut source)
        if (defines)(_coconut_case_origin_1, "__parseJSON__"):  #665 (line in Coconut source)
            return method(_coconut_case_origin_1, "__parseJSON__")(v, *args)  #666 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #667 (line in Coconut source)
        if _coconut_case_origin_2 is T.Any or _coconut_case_origin_2 is object:  #667 (line in Coconut source)
            return Right(_plain(v))  #667 (line in Coconut source)
        if _coconut.isinstance(v, Null):  #668 (line in Coconut source)
            _coconut_case_origin_3 = _coconut_sentinel  #668 (line in Coconut source)
            _coconut_case_tp_0 = tp  #668 (line in Coconut source)
            if _coconut_case_origin_3 is type(None) or _coconut_case_tp_0 is None:  #668 (line in Coconut source)
                return Right(None)  #668 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_tp_1 = _coconut_case_v_0 = _coconut_sentinel  #669 (line in Coconut source)
        if _coconut_case_origin_4 is type(None) or _coconut_case_tp_1 is None:  #674 (line in Coconut source)
            return _mismatch("()", "Null", _coconut_case_v_0)  #675 (line in Coconut source)
        _coconut_case_item_5 = origin  #676 (line in Coconut source)
        if _coconut.isinstance(v, Bool) and _coconut.bool():  #676 (line in Coconut source)
            b = v.b  #676 (line in Coconut source)
            return Right(b)  #676 (line in Coconut source)
        _coconut_case_item_6 = origin  #677 (line in Coconut source)
        if _coconut.bool():  #677 (line in Coconut source)
            _coconut_case_v_1 = _coconut_sentinel  #677 (line in Coconut source)
            return _mismatch("Bool", "Bool", _coconut_case_v_1)  #677 (line in Coconut source)
        _coconut_case_item_7 = origin  #678 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #682 (line in Coconut source)
            _coconut_case_n_2 = v.n  #683 (line in Coconut source)
            if (isinstance)(_coconut_case_n_2, Scientific):  #683 (line in Coconut source)
                return _bounded(_coconut_case_n_2).__bind__(_parse_integral)  #684 (line in Coconut source)
        _coconut_case_item_8 = origin  #685 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #685 (line in Coconut source)
            _coconut_case_n_3 = _coconut_sentinel  #685 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_n_3, int) or _coconut_case_n_3.is_integer():  #685 (line in Coconut source)
                return Right(int(_coconut_case_n_3))  #685 (line in Coconut source)
        _coconut_case_item_9 = origin  #686 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #686 (line in Coconut source)
            m = _coconut_sentinel  #686 (line in Coconut source)
            return Left(  #686 (line in Coconut source)
                f"parsing Int failed, unexpected floating number {m}")  #687 (line in Coconut source)
        _coconut_case_item_10 = origin  #689 (line in Coconut source)
        if _coconut.bool():  #689 (line in Coconut source)
            _coconut_case_v_2 = _coconut_sentinel  #689 (line in Coconut source)
            return _mismatch("Int", "Number", _coconut_case_v_2)  #689 (line in Coconut source)
        _coconut_case_item_11 = origin  #690 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #690 (line in Coconut source)
            _coconut_case_f_0 = _coconut_sentinel  #690 (line in Coconut source)
            return Right(float(_coconut_case_f_0))  #690 (line in Coconut source)
        # (as toJSON writes the ones that JSON doesn't have)
        _coconut_case_item_12 = origin  #692 (line in Coconut source)
        if _coconut.isinstance(v, Null) and _coconut.bool():  #692 (line in Coconut source)
            return Right(float("nan"))  #692 (line in Coconut source)
        _coconut_case_item_13 = origin  #693 (line in Coconut source)
        if _coconut.isinstance(v, String) and (v.text == "+inf" or v.text == "-inf") and _coconut.bool():  #693 (line in Coconut source)
            s = _coconut_sentinel  #693 (line in Coconut source)
            return Right(float(s))  #693 (line in Coconut source)
        _coconut_case_item_14 = origin  #694 (line in Coconut source)
        if _coconut.bool():  #694 (line in Coconut source)
            _coconut_case_v_3 = _coconut_sentinel  #694 (line in Coconut source)
            return _mismatch("Double", "Number", _coconut_case_v_3)  #694 (line in Coconut source)
        _coconut_case_item_15 = origin  #695 (line in Coconut source)
        if _coconut.isinstance(v, String) and _coconut.bool():  #695 (line in Coconut source)
            text = v.text  #695 (line in Coconut source)
            return Right(text)  #695 (line in Coconut source)
        _coconut_case_item_16 = origin  #696 (line in Coconut source)
        if _coconut.bool():  #696 (line in Coconut source)
            _coconut_case_v_4 = _coconut_sentinel  #696 (line in Coconut source)
            return _mismatch("Text", "String", _coconut_case_v_4)  #696 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_v_5 = _coconut_sentinel  #697 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_5, int):  #697 (line in Coconut source)
            return _parse_int_type(_coconut_case_origin_5, _coconut_case_v_5)  #697 (line in Coconut source)
        if _coconut.bool():  #698 (line in Coconut source)
            _coconut_case_v_6 = _coconut_sentinel  #698 (line in Coconut source)
            return _parse_union(tp, args, _coconut_case_v_6)  #698 (line in Coconut source)
        if _coconut.isinstance(v, Null):  #699 (line in Coconut source)
            _coconut_case_origin_6 = _coconut_sentinel  #699 (line in Coconut source)
            if _coconut_case_origin_6 is Maybe or _coconut_case_origin_6 is Just:  #699 (line in Coconut source)
                return Right(nothing)  #699 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_v_7 = _coconut_sentinel  #700 (line in Coconut source)
        if _coconut_case_origin_7 is Maybe or _coconut_case_origin_7 is Just:  #705 (line in Coconut source)
            return (fmap)(Just, _parse(args[0] if args else T.Any, _coconut_case_v_7))  #706 (line in Coconut source)
        _coconut_case_item_17 = origin  #709 (line in Coconut source)
        if _coconut.isinstance(v, Object) and _coconut.bool():  #713 (line in Coconut source)
            _coconut_case_items_0 = v.items  #714 (line in Coconut source)
            if len(_coconut_case_items_0) == 1 and ("Left" in _coconut_case_items_0 or "Right" in _coconut_case_items_0):  #714 (line in Coconut source)
                return (_parse_either(args, _coconut_case_items_0))  #716 (line in Coconut source)
        _coconut_case_item_18 = origin  #718 (line in Coconut source)
        if _coconut.bool():  #718 (line in Coconut source)
            return Left(  #718 (line in Coconut source)
                'parsing Either failed, expected an object with a single property "Left" or "Right"')  #719 (line in Coconut source)
        _coconut_case_item_19 = origin  #721 (line in Coconut source)
        if _coconut.isinstance(v, Array) and _coconut.bool():  #725 (line in Coconut source)
            _coconut_case_origin_8 = _coconut_sentinel  #721 (line in Coconut source)
            _coconut_case_elems_0 = v.elems  #726 (line in Coconut source)
            return _parse_array(tp, _coconut_case_origin_8, args, _coconut_case_elems_0)  #726 (line in Coconut source)
        _coconut_case_item_20 = origin  #727 (line in Coconut source)
        if _coconut.bool():  #727 (line in Coconut source)
            _coconut_case_origin_9 = _coconut_case_v_8 = _coconut_sentinel  #727 (line in Coconut source)
            return _mismatch(_type_name(tp), "Array", _coconut_case_v_8)  #727 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #732 (line in Coconut source)
            _coconut_case_origin_10 = _coconut_case_items_1 = _coconut_sentinel  #728 (line in Coconut source)
            if _coconut_case_origin_10 in _MAPPINGS:  #733 (line in Coconut source)
                return _parse_mapping(args, _coconut_case_items_1)  #734 (line in Coconut source)
        # (keys that aren't text are written as an Array of pairs)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #736 (line in Coconut source)
        _coconut_case_item_21 = args  #736 (line in Coconut source)
        if _coconut.isinstance(v, Array) and _coconut.bool():  #740 (line in Coconut source)
            _coconut_case_origin_11 = _coconut_sentinel  #736 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #736 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 2  #736 (line in Coconut source)
            key_tp = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #736 (line in Coconut source)
            value_tp = _coconut_case_item_21[1]  # pyright: ignore[reportGeneralTypeIssues]  #736 (line in Coconut source)
            _coconut_case_elems_1 = v.elems  #740 (line in Coconut source)
            if _coconut_case_origin_11 in _MAPPINGS and key_tp not in (str, int):  #741 (line in Coconut source)
                return (fmap)(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(_coconut_case_elems_1)))  #743 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_case_v_9 = _coconut_sentinel  #744 (line in Coconut source)
        _coconut_case_tp_2 = tp  #744 (line in Coconut source)
        if _coconut_case_origin_12 in _MAPPINGS:  #749 (line in Coconut source)
            return _mismatch(_type_name(_coconut_case_tp_2), "Object", _coconut_case_v_9)  #750 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_case_args_0 = _coconut_case_v_10 = _coconut_sentinel  #751 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_13, Wrapper):  #756 (line in Coconut source)
            return (fmap)(_coconut_case_origin_13, _parse(_wrapped(_coconut_case_origin_13, _coconut_case_args_0), _coconut_case_v_10))  #757 (line in Coconut source)
        _coconut_case_v_11 = _coconut_sentinel  #758 (line in Coconut source)
        _coconut_case_tp_3 = tp  #758 (line in Coconut source)
        if _is_data(_coconut_case_tp_3):  #758 (line in Coconut source)
            return genericParseJSON(defaultOptions, _coconut_case_tp_3, _coconut_case_v_11)  #758 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_sentinel  #759 (line in Coconut source)
        raise TypeError("no FromJSON instance for " + _type_name(_coconut_case_tp_4))  #760 (line in Coconut source)


else:  #652 (line in Coconut source)
    @_coconut_tco  #652 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, v', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "v": 'Value', "return": 'Either'})  #652 (line in Coconut source)
    def _parse_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #652 (line in Coconut source)
        """_parse, given tp's origin and args."""  #652 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #652 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #652 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #652 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #652 (line in Coconut source)
        if not _coconut_match_check_9:  #655 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #655 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #655 (line in Coconut source)
                if (_is_value_type)(_coconut_match_args[0]):  #655 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #655 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #655 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_78  #655 (line in Coconut source)
                    if not _coconut_match_kwargs:  #655 (line in Coconut source)
                        _coconut_match_check_9 = True  #655 (line in Coconut source)
            if _coconut_match_check_9:  #655 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #655 (line in Coconut source)
                v = _coconut_match_set_name_v  #655 (line in Coconut source)

                if (isinstance)(v, origin):  #657 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(v)  #656 (line in Coconut source)
                return _coconut_tail_call_of(_mismatch)(_type_name(origin), origin.__name__, v)  #658 (line in Coconut source)

        if not _coconut_match_check_9:  #660 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #660 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #660 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #660 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #660 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #660 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_79  #660 (line in Coconut source)
                if not _coconut_match_kwargs:  #660 (line in Coconut source)
                    _coconut_match_check_9 = True  #660 (line in Coconut source)
            if _coconut_match_check_9:  #660 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #660 (line in Coconut source)
                args = _coconut_match_set_name_args  #660 (line in Coconut source)
                v = _coconut_match_set_name_v  #660 (line in Coconut source)
                if (defines)(origin, "__parseJSON__"):  #665 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseJSON__"))(v, *args)  #666 (line in Coconut source)
                else:  #665 (line in Coconut source)
                    _coconut_match_check_9 = False  #660 (line in Coconut source)

        if not _coconut_match_check_9:  #667 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #667 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #667 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #667 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #667 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_80  #667 (line in Coconut source)
                if not _coconut_match_kwargs:  #667 (line in Coconut source)
                    _coconut_match_check_9 = True  #667 (line in Coconut source)
            if _coconut_match_check_9:  #667 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #667 (line in Coconut source)
                v = _coconut_match_set_name_v  #667 (line in Coconut source)
                if origin is T.Any or origin is object:  #667 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_plain(v))  #667 (line in Coconut source)
                else:  #667 (line in Coconut source)
                    _coconut_match_check_9 = False  #667 (line in Coconut source)

        if not _coconut_match_check_9:  #668 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #668 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #668 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #668 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #668 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[3]  #668 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, Null):  #668 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_data_fields(_coconut_match_temp_81, Null, 'Null', 0)  #668 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #668 (line in Coconut source)
                        if not _coconut_match_kwargs:  #668 (line in Coconut source)
                            _coconut_match_check_9 = True  #668 (line in Coconut source)
            if _coconut_match_check_9:  #668 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #668 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #668 (line in Coconut source)
                if origin is type(None) or tp is None:  #668 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #668 (line in Coconut source)
                else:  #668 (line in Coconut source)
                    _coconut_match_check_9 = False  #668 (line in Coconut source)

        if not _coconut_match_check_9:  #669 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #669 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #669 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #669 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #669 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #669 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_83  #669 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_84  #669 (line in Coconut source)
                if not _coconut_match_kwargs:  #669 (line in Coconut source)
                    _coconut_match_check_9 = True  #669 (line in Coconut source)
            if _coconut_match_check_9:  #669 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #669 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #669 (line in Coconut source)
                v = _coconut_match_set_name_v  #669 (line in Coconut source)
                if origin is type(None) or tp is None:  #674 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("()", "Null", v)  #675 (line in Coconut source)
                else:  #674 (line in Coconut source)
                    _coconut_match_check_9 = False  #669 (line in Coconut source)

        if not _coconut_match_check_9:  #676 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #676 (line in Coconut source)
            if _coconut_match_args_len == 4:  #676 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #676 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[3]  #676 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_85, Bool):  #676 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_data_fields(_coconut_match_temp_85, Bool, 'Bool', 1)  #676 (line in Coconut source)
                        if _coconut_match_temp_86 is not None:  #676 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_86[0]  #676 (line in Coconut source)
                            if not _coconut_match_kwargs:  #676 (line in Coconut source)
                                _coconut_match_check_9 = True  #676 (line in Coconut source)
            if _coconut_match_check_9:  #676 (line in Coconut source)
                b = _coconut_match_set_name_b  #676 (line in Coconut source)

                return _coconut_tail_call_of(Right)(b)  #676 (line in Coconut source)

        if not _coconut_match_check_9:  #677 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #677 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #677 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #677 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #677 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_87  #677 (line in Coconut source)
                    if not _coconut_match_kwargs:  #677 (line in Coconut source)
                        _coconut_match_check_9 = True  #677 (line in Coconut source)
            if _coconut_match_check_9:  #677 (line in Coconut source)
                v = _coconut_match_set_name_v  #677 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Bool", "Bool", v)  #677 (line in Coconut source)

        if not _coconut_match_check_9:  #678 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #678 (line in Coconut source)
            if _coconut_match_args_len == 4:  #678 (line in Coconut source)
                if _coconut_match_args[0] == int:  #678 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[3]  #678 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_88, Number):  #678 (line in Coconut source)
                        _coconut_match_temp_89 = _coconut_match_data_fields(_coconut_match_temp_88, Number, 'Number', 1)  #678 (line in Coconut source)
                        if _coconut_match_temp_89 is not None:  #678 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_89[0]  #678 (line in Coconut source)
                            if not _coconut_match_kwargs:  #678 (line in Coconut source)
                                _coconut_match_check_9 = True  #678 (line in Coconut source)
            if _coconut_match_check_9:  #678 (line in Coconut source)
                n = _coconut_match_set_name_n  #678 (line in Coconut source)
                if (isinstance)(n, Scientific):  #683 (line in Coconut source)

                    return _coconut_tail_call_of(_bounded(n).__bind__)(_parse_integral)  #684 (line in Coconut source)
                else:  #683 (line in Coconut source)
                    _coconut_match_check_9 = False  #678 (line in Coconut source)

        if not _coconut_match_check_9:  #685 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #685 (line in Coconut source)
            if _coconut_match_args_len == 4:  #685 (line in Coconut source)
                if _coconut_match_args[0] == int:  #685 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[3]  #685 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_90, Number):  #685 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_match_data_fields(_coconut_match_temp_90, Number, 'Number', 1)  #685 (line in Coconut source)
                        if _coconut_match_temp_91 is not None:  #685 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_91[0]  #685 (line in Coconut source)
                            if not _coconut_match_kwargs:  #685 (line in Coconut source)
                                _coconut_match_check_9 = True  #685 (line in Coconut source)
            if _coconut_match_check_9:  #685 (line in Coconut source)
                n = _coconut_match_set_name_n  #685 (line in Coconut source)
                if (_coconut.isinstance)(n, int) or n.is_integer():  #685 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(int(n))  #685 (line in Coconut source)
                else:  #685 (line in Coconut source)
                    _coconut_match_check_9 = False  #685 (line in Coconut source)

        if not _coconut_match_check_9:  #686 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #686 (line in Coconut source)
            if _coconut_match_args_len == 4:  #686 (line in Coconut source)
                if _coconut_match_args[0] == int:  #686 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[3]  #686 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_92, Number):  #686 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_match_data_fields(_coconut_match_temp_92, Number, 'Number', 1)  #686 (line in Coconut source)
                        if _coconut_match_temp_93 is not None:  #686 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_93[0]  #686 (line in Coconut source)
                            if not _coconut_match_kwargs:  #686 (line in Coconut source)
                                _coconut_match_check_9 = True  #686 (line in Coconut source)
            if _coconut_match_check_9:  #686 (line in Coconut source)
                m = _coconut_match_set_name_m  #686 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #686 (line in Coconut source)
                    f"parsing Int failed, unexpected floating number {m}")  #687 (line in Coconut source)

        if not _coconut_match_check_9:  #689 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #689 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #689 (line in Coconut source)
                if _coconut_match_args[0] == int:  #689 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #689 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_94  #689 (line in Coconut source)
                    if not _coconut_match_kwargs:  #689 (line in Coconut source)
                        _coconut_match_check_9 = True  #689 (line in Coconut source)
            if _coconut_match_check_9:  #689 (line in Coconut source)
                v = _coconut_match_set_name_v  #689 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Int", "Number", v)  #689 (line in Coconut source)

        if not _coconut_match_check_9:  #690 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #690 (line in Coconut source)
            if _coconut_match_args_len == 4:  #690 (line in Coconut source)
                if _coconut_match_args[0] == float:  #690 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[3]  #690 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_95, Number):  #690 (line in Coconut source)
                        _coconut_match_temp_96 = _coconut_match_data_fields(_coconut_match_temp_95, Number, 'Number', 1)  #690 (line in Coconut source)
                        if _coconut_match_temp_96 is not None:  #690 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_96[0]  #690 (line in Coconut source)
                            if not _coconut_match_kwargs:  #690 (line in Coconut source)
                                _coconut_match_check_9 = True  #690 (line in Coconut source)
            if _coconut_match_check_9:  #690 (line in Coconut source)
                f = _coconut_match_set_name_f  #690 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(f))  #690 (line in Coconut source)


        if not _coconut_match_check_9:  #692 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #692 (line in Coconut source)
            if _coconut_match_args_len == 4:  #692 (line in Coconut source)
                if _coconut_match_args[0] == float:  #692 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_args[3]  #692 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_97, Null):  #692 (line in Coconut source)
                        _coconut_match_temp_98 = _coconut_match_data_fields(_coconut_match_temp_97, Null, 'Null', 0)  #692 (line in Coconut source)
                        if _coconut_match_temp_98 is not None:  #692 (line in Coconut source)
                            if not _coconut_match_kwargs:  #692 (line in Coconut source)
                                _coconut_match_check_9 = True  #692 (line in Coconut source)
            if _coconut_match_check_9:  #692 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float("nan"))  #692 (line in Coconut source)

        if not _coconut_match_check_9:  #693 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #693 (line in Coconut source)
            if _coconut_match_args_len == 4:  #693 (line in Coconut source)
                if _coconut_match_args[0] == float:  #693 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[3]  #693 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_99, String):  #693 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut_match_data_fields(_coconut_match_temp_99, String, 'String', 1)  #693 (line in Coconut source)
                        if _coconut_match_temp_100 is not None:  #693 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_100[0]  #693 (line in Coconut source)
                            _coconut_match_temp_101 = _coconut_match_temp_100[0]  #693 (line in Coconut source)
                            if not _coconut_match_kwargs:  #693 (line in Coconut source)
                                _coconut_match_check_9 = True  #693 (line in Coconut source)
            if _coconut_match_check_9:  #693 (line in Coconut source)
                _coconut_match_check_9 = False  #693 (line in Coconut source)
                if not _coconut_match_check_9:  #693 (line in Coconut source)
                    if _coconut_match_temp_101 == "+inf":  #693 (line in Coconut source)
                        _coconut_match_check_9 = True  #693 (line in Coconut source)

                if not _coconut_match_check_9:  #693 (line in Coconut source)
                    if _coconut_match_temp_101 == "-inf":  #693 (line in Coconut source)
                        _coconut_match_check_9 = True  #693 (line in Coconut source)

            if _coconut_match_check_9:  #693 (line in Coconut source)
                s = _coconut_match_set_name_s  #693 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(s))  #693 (line in Coconut source)

        if not _coconut_match_check_9:  #694 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #694 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #694 (line in Coconut source)
                if _coconut_match_args[0] == float:  #694 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #694 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_102  #694 (line in Coconut source)
                    if not _coconut_match_kwargs:  #694 (line in Coconut source)
                        _coconut_match_check_9 = True  #694 (line in Coconut source)
            if _coconut_match_check_9:  #694 (line in Coconut source)
                v = _coconut_match_set_name_v  #694 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #694 (line in Coconut source)

        if not _coconut_match_check_9:  #695 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #695 (line in Coconut source)
            if _coconut_match_args_len == 4:  #695 (line in Coconut source)
                if _coconut_match_args[0] == str:  #695 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_args[3]  #695 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_103, String):  #695 (line in Coconut source)
                        _coconut_match_temp_104 = _coconut_match_data_fields(_coconut_match_temp_103, String, 'String', 1)  #695 (line in Coconut source)
                        if _coconut_match_temp_104 is not None:  #695 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_104[0]  #695 (line in Coconut source)
                            if not _coconut_match_kwargs:  #695 (line in Coconut source)
                                _coconut_match_check_9 = True  #695 (line in Coconut source)
            if _coconut_match_check_9:  #695 (line in Coconut source)
                text = _coconut_match_set_name_text  #695 (line in Coconut source)

                return _coconut_tail_call_of(Right)(text)  #695 (line in Coconut source)

        if not _coconut_match_check_9:  #696 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #696 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #696 (line in Coconut source)
                if _coconut_match_args[0] == str:  #696 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #696 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_105  #696 (line in Coconut source)
                    if not _coconut_match_kwargs:  #696 (line in Coconut source)
                        _coconut_match_check_9 = True  #696 (line in Coconut source)
            if _coconut_match_check_9:  #696 (line in Coconut source)
                v = _coconut_match_set_name_v  #696 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #696 (line in Coconut source)

        if not _coconut_match_check_9:  #697 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #697 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #697 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #697 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #697 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_106  #697 (line in Coconut source)
                if not _coconut_match_kwargs:  #697 (line in Coconut source)
                    _coconut_match_check_9 = True  #697 (line in Coconut source)
            if _coconut_match_check_9:  #697 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #697 (line in Coconut source)
                v = _coconut_match_set_name_v  #697 (line in Coconut source)
                if (_is_subclass)(origin, int):  #697 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_int_type)(origin, v)  #697 (line in Coconut source)
                else:  #697 (line in Coconut source)
                    _coconut_match_check_9 = False  #697 (line in Coconut source)

        if not _coconut_match_check_9:  #698 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #698 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #698 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #698 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #698 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #698 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #698 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_107  #698 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_108  #698 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_109  #698 (line in Coconut source)
                    if not _coconut_match_kwargs:  #698 (line in Coconut source)
                        _coconut_match_check_9 = True  #698 (line in Coconut source)
            if _coconut_match_check_9:  #698 (line in Coconut source)
                args = _coconut_match_set_name_args  #698 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #698 (line in Coconut source)
                v = _coconut_match_set_name_v  #698 (line in Coconut source)

                return _coconut_tail_call_of(_parse_union)(tp, args, v)  #698 (line in Coconut source)

        if not _coconut_match_check_9:  #699 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #699 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #699 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #699 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[3]  #699 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_110, Null):  #699 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_data_fields(_coconut_match_temp_110, Null, 'Null', 0)  #699 (line in Coconut source)
                    if _coconut_match_temp_111 is not None:  #699 (line in Coconut source)
                        if not _coconut_match_kwargs:  #699 (line in Coconut source)
                            _coconut_match_check_9 = True  #699 (line in Coconut source)
            if _coconut_match_check_9:  #699 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #699 (line in Coconut source)
                if origin is Maybe or origin is Just:  #699 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #699 (line in Coconut source)
                else:  #699 (line in Coconut source)
                    _coconut_match_check_9 = False  #699 (line in Coconut source)

        if not _coconut_match_check_9:  #700 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #700 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #700 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #700 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #700 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #700 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_112  #700 (line in Coconut source)
                if not _coconut_match_kwargs:  #700 (line in Coconut source)
                    _coconut_match_check_9 = True  #700 (line in Coconut source)
            if _coconut_match_check_9:  #700 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #700 (line in Coconut source)
                args = _coconut_match_set_name_args  #700 (line in Coconut source)
                v = _coconut_match_set_name_v  #700 (line in Coconut source)
                if origin is Maybe or origin is Just:  #705 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Just, _parse(args[0] if args else T.Any, v))  #706 (line in Coconut source)
                else:  #705 (line in Coconut source)
                    _coconut_match_check_9 = False  #700 (line in Coconut source)

        if not _coconut_match_check_9:  #709 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #709 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #709 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #709 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #709 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[3]  #709 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_113, Object):  #709 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_data_fields(_coconut_match_temp_113, Object, 'Object', 1)  #709 (line in Coconut source)
                        if _coconut_match_temp_114 is not None:  #709 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_114[0]  #709 (line in Coconut source)
                            if not _coconut_match_kwargs:  #709 (line in Coconut source)
                                _coconut_match_check_9 = True  #709 (line in Coconut source)
            if _coconut_match_check_9:  #709 (line in Coconut source)
                args = _coconut_match_set_name_args  #709 (line in Coconut source)
                items = _coconut_match_set_name_items  #709 (line in Coconut source)
                if len(items) == 1 and ("Left" in items or "Right" in items):  #714 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_either)(args, items)  #716 (line in Coconut source)
                else:  #714 (line in Coconut source)
                    _coconut_match_check_9 = False  #709 (line in Coconut source)

        if not _coconut_match_check_9:  #718 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #718 (line in Coconut source)
            if _coconut_match_args_len == 4:  #718 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #718 (line in Coconut source)
                    if not _coconut_match_kwargs:  #718 (line in Coconut source)
                        _coconut_match_check_9 = True  #718 (line in Coconut source)
            if _coconut_match_check_9:  #718 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #718 (line in Coconut source)
                    'parsing Either failed, expected an object with a single property "Left" or "Right"')  #719 (line in Coconut source)

        if not _coconut_match_check_9:  #721 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #721 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #721 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #721 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #721 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #721 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[2]  #721 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[3]  #721 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_115, Array):  #721 (line in Coconut source)
                        _coconut_match_temp_116 = _coconut_match_data_fields(_coconut_match_temp_115, Array, 'Array', 1)  #721 (line in Coconut source)
                        if _coconut_match_temp_116 is not None:  #721 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_116[0]  #721 (line in Coconut source)
                            if not _coconut_match_kwargs:  #721 (line in Coconut source)
                                _coconut_match_check_9 = True  #721 (line in Coconut source)
            if _coconut_match_check_9:  #721 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #721 (line in Coconut source)
                args = _coconut_match_set_name_args  #721 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #721 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #721 (line in Coconut source)

                return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #726 (line in Coconut source)

        if not _coconut_match_check_9:  #727 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #727 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #727 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #727 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #727 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #727 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #727 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_117  #727 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_118  #727 (line in Coconut source)
                    if not _coconut_match_kwargs:  #727 (line in Coconut source)
                        _coconut_match_check_9 = True  #727 (line in Coconut source)
            if _coconut_match_check_9:  #727 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #727 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #727 (line in Coconut source)
                v = _coconut_match_set_name_v  #727 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #727 (line in Coconut source)

        if not _coconut_match_check_9:  #728 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #728 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #728 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #728 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #728 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[3]  #728 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_119, Object):  #728 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_data_fields(_coconut_match_temp_119, Object, 'Object', 1)  #728 (line in Coconut source)
                    if _coconut_match_temp_120 is not None:  #728 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_120[0]  #728 (line in Coconut source)
                        if not _coconut_match_kwargs:  #728 (line in Coconut source)
                            _coconut_match_check_9 = True  #728 (line in Coconut source)
            if _coconut_match_check_9:  #728 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #728 (line in Coconut source)
                args = _coconut_match_set_name_args  #728 (line in Coconut source)
                items = _coconut_match_set_name_items  #728 (line in Coconut source)
                if origin in _MAPPINGS:  #733 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #734 (line in Coconut source)

                else:  #733 (line in Coconut source)
                    _coconut_match_check_9 = False  #728 (line in Coconut source)

        if not _coconut_match_check_9:  #736 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #736 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #736 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #736 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[1]  #736 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[3]  #736 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_121, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_121, _coconut.list) or _coconut.isinstance(_coconut_match_temp_121, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_121, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_121) == 2) and (  #736 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_122, Array)):  #739 (line in Coconut source)
                    _coconut_match_set_name_key_tp = _coconut_match_temp_121[0]  #736 (line in Coconut source)
                    _coconut_match_set_name_value_tp = _coconut_match_temp_121[1]  #736 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_data_fields(_coconut_match_temp_122, Array, 'Array', 1)  #736 (line in Coconut source)
                    if _coconut_match_temp_123 is not None:  #736 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_123[0]  #736 (line in Coconut source)
                        if not _coconut_match_kwargs:  #736 (line in Coconut source)
                            _coconut_match_check_9 = True  #736 (line in Coconut source)
            if _coconut_match_check_9:  #736 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #736 (line in Coconut source)
                key_tp = _coconut_match_set_name_key_tp  #736 (line in Coconut source)
                value_tp = _coconut_match_set_name_value_tp  #736 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #736 (line in Coconut source)
                if origin in _MAPPINGS and key_tp not in (str, int):  #741 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_121, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_121, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_121, _coconut.str_like_types)):  #736 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (key_tp, value_tp), _, Array(elems), if origin in _MAPPINGS and key_tp not in (str, int))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #736 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(elems)))  #743 (line in Coconut source)
                else:  #741 (line in Coconut source)
                    _coconut_match_check_9 = False  #736 (line in Coconut source)

        if not _coconut_match_check_9:  #744 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #744 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #744 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #744 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #744 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #744 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_124  #744 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_125  #744 (line in Coconut source)
                if not _coconut_match_kwargs:  #744 (line in Coconut source)
                    _coconut_match_check_9 = True  #744 (line in Coconut source)
            if _coconut_match_check_9:  #744 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #744 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #744 (line in Coconut source)
                v = _coconut_match_set_name_v  #744 (line in Coconut source)
                if origin in _MAPPINGS:  #749 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #750 (line in Coconut source)
                else:  #749 (line in Coconut source)
                    _coconut_match_check_9 = False  #744 (line in Coconut source)

        if not _coconut_match_check_9:  #751 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #751 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #751 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #751 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #751 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #751 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_126  #751 (line in Coconut source)
                if not _coconut_match_kwargs:  #751 (line in Coconut source)
                    _coconut_match_check_9 = True  #751 (line in Coconut source)
            if _coconut_match_check_9:  #751 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #751 (line in Coconut source)
                args = _coconut_match_set_name_args  #751 (line in Coconut source)
                v = _coconut_match_set_name_v  #751 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #756 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin, _parse(_wrapped(origin, args), v))  #757 (line in Coconut source)
                else:  #756 (line in Coconut source)
                    _coconut_match_check_9 = False  #751 (line in Coconut source)

        if not _coconut_match_check_9:  #758 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #758 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #758 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #758 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #758 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_127  #758 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_128  #758 (line in Coconut source)
                if not _coconut_match_kwargs:  #758 (line in Coconut source)
                    _coconut_match_check_9 = True  #758 (line in Coconut source)
            if _coconut_match_check_9:  #758 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #758 (line in Coconut source)
                v = _coconut_match_set_name_v  #758 (line in Coconut source)
                if _is_data(tp):  #758 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseJSON)(defaultOptions, tp, v)  #758 (line in Coconut source)
                else:  #758 (line in Coconut source)
                    _coconut_match_check_9 = False  #758 (line in Coconut source)

        if not _coconut_match_check_9:  #759 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #759 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #759 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #759 (line in Coconut source)
                if not _coconut_match_kwargs:  #759 (line in Coconut source)
                    _coconut_match_check_9 = True  #759 (line in Coconut source)
            if _coconut_match_check_9:  #759 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #759 (line in Coconut source)

                raise TypeError("no FromJSON instance for " + _type_name(tp))  #760 (line in Coconut source)



        if _coconut_match_check_9 is False:  #652 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as', _coconut_match_args, _coconut_match_kwargs)  #652 (line in Coconut source)




def _is_subclass(origin: T.Any, cls: type) -> bool:  #763 (line in Coconut source)
    return ((_coconut.isinstance)(origin, type) and (issubclass)(origin, cls))  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #763 (line in Coconut source)


def _wrapped(newtype: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #768 (line in Coconut source)
    """The type that a newtype wraps."""  #769 (line in Coconut source)
    return (  #770 (line in Coconut source)
        (next)(  #773 (line in Coconut source)
        (iter)(  #772 (line in Coconut source)
        field_types(newtype, args).values())))  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #768 (line in Coconut source)


def _is_data(tp: T.Any) -> bool:  #777 (line in Coconut source)
    """Whether tp is a data type or a union."""  #778 (line in Coconut source)
    _coconut_where_origin_2 = type_parts(tp)[0]  #782 (line in Coconut source)


    return (  #779 (line in Coconut source)
        (hasattr)(_coconut_where_origin_2, "_fields") or (_coconut.isinstance)(_coconut_where_origin_2, type) and bool(_cases(_coconut_where_origin_2)))  #780 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #777 (line in Coconut source)


if TYPE_CHECKING:  #785 (line in Coconut source)
    @_coconut_tco  #785 (line in Coconut source)
    def _bounded(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _coconut.Union[int, float, Scientific]]:  #785 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #785 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #788 (line in Coconut source)
        if _coconut.isinstance(n, Scientific):  #788 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Scientific)(n))[1]  #788 (line in Coconut source)
            if abs(e) > 1024:  #788 (line in Coconut source)
                return Left(  #788 (line in Coconut source)
                    f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #789 (line in Coconut source)
        return Right(n)  #791 (line in Coconut source)


else:  #785 (line in Coconut source)
    @_coconut_tco  #785 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _coconut.Union[int, float, Scientific]]'})  #785 (line in Coconut source)
    def _bounded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #785 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #785 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #785 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #785 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #785 (line in Coconut source)
        if not _coconut_match_check_10:  #788 (line in Coconut source)
            if _coconut_match_args_len == 1:  #788 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0]  #788 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_129, Scientific if TYPE_CHECKING or _coconut_type(Scientific) is _coconut_type else _coconut_checkable(Scientific)):  #788 (line in Coconut source)
                    _coconut_match_temp_130 = _coconut_match_fields(_coconut_match_temp_129, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #788 (line in Coconut source)
                    if _coconut_match_temp_130 is not None:  #788 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_130[1]  #788 (line in Coconut source)
                        if not _coconut_match_kwargs:  #788 (line in Coconut source)
                            _coconut_match_check_10 = True  #788 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_130 is None:  #788 (line in Coconut source)
                        _coconut_match_check_10 = None  #788 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_129, Scientific, 'Scientific', 2, ())  #788 (line in Coconut source)
            if _coconut_match_check_10:  #788 (line in Coconut source)
                e = _coconut_match_set_name_e  #788 (line in Coconut source)
                if abs(e) > 1024:  #788 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #788 (line in Coconut source)
                        f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #789 (line in Coconut source)
                else:  #788 (line in Coconut source)
                    _coconut_match_check_10 = False  #788 (line in Coconut source)

        if not _coconut_match_check_10:  #791 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #791 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #791 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_131  #791 (line in Coconut source)
                if not _coconut_match_kwargs:  #791 (line in Coconut source)
                    _coconut_match_check_10 = True  #791 (line in Coconut source)
            if _coconut_match_check_10:  #791 (line in Coconut source)
                n = _coconut_match_set_name_n  #791 (line in Coconut source)

                return _coconut_tail_call_of(Right)(n)  #791 (line in Coconut source)



        if not _coconut_match_check_10:  #785 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_2)  #785 (line in Coconut source)




@_coconut_tco  #794 (line in Coconut source)
def _parse_integral(n: T.Any) -> Either:  #794 (line in Coconut source)
    if isInteger(n):  #796 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(n))  #795 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"parsing Int failed, unexpected floating number {n}")  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_integral)  #794 (line in Coconut source)


if TYPE_CHECKING:  #801 (line in Coconut source)
    @_coconut_tco  #801 (line in Coconut source)
    def _exact(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _Fraction]:  #801 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #801 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(Scientific, _coconut.typing.cast(Scientific, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #804 (line in Coconut source)
        if _coconut.is_instance(n, _coconut_case_instance_6):  #804 (line in Coconut source)
            _coconut_case_n_4 = n  #804 (line in Coconut source)
            return (fmap)(_Fraction, _bounded(_coconut_case_n_4))  #804 (line in Coconut source)
        return Right(_Fraction(str(n)))  #805 (line in Coconut source)


else:  #801 (line in Coconut source)
    @_coconut_tco  #801 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _Fraction]'})  #801 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #801 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #801 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #801 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #801 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #801 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #801 (line in Coconut source)
        if not _coconut_match_check_11:  #804 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #804 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #804 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #804 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_132, Scientific):  #804 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_132  #804 (line in Coconut source)
                    if not _coconut_match_kwargs:  #804 (line in Coconut source)
                        _coconut_match_check_11 = True  #804 (line in Coconut source)
            if _coconut_match_check_11:  #804 (line in Coconut source)
                n = _coconut_match_set_name_n  #804 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_Fraction, _bounded(n))  #804 (line in Coconut source)

        if not _coconut_match_check_11:  #805 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #805 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #805 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #805 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_133  #805 (line in Coconut source)
                if not _coconut_match_kwargs:  #805 (line in Coconut source)
                    _coconut_match_check_11 = True  #805 (line in Coconut source)
            if _coconut_match_check_11:  #805 (line in Coconut source)
                n = _coconut_match_set_name_n  #805 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(str(n)))  #805 (line in Coconut source)



        if _coconut_match_check_11 is False:  #801 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact', _coconut_match_args, _coconut_match_kwargs)  #801 (line in Coconut source)




@_coconut_tco  #808 (line in Coconut source)
def _parse_int_type(tp: T.Any, v: Value) -> Either:  #808 (line in Coconut source)
    """Natural, or one of the sized integers of Data.Int and Data.Word."""  #809 (line in Coconut source)
    return _coconut_tail_call_of(_parse(int, v).__bind__)(lambda n:  #810 (line in Coconut source)
        (lambda x: (  #811 (line in Coconut source)
            Right(x) if x is not None and int(x) == n  #812 (line in Coconut source)
            else Left(f"parsing {tp.__name__} failed, value is out of range: {n}")))(  #813 (line in Coconut source)
        (safe_call(tp, n)).result_or(None)))  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_int_type)  #808 (line in Coconut source)


@_coconut_tco  #818 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #818 (line in Coconut source)
    """The first type that v can be, or else the error of the one that got the furthest into it."""  #819 (line in Coconut source)
    _coconut_where_results_0 = reiterable((_parse(a, v) for a in args))  #829 (line in Coconut source)
    _coconut_where_others_0 = [a for a in args if a is not type(None)]  #830 (line in Coconut source)


    if (__coconut_none_coalesce_2__ := next((r for r in _coconut_where_results_0 if (isinstance)(r, Right)), None)) is None:  #820 (line in Coconut source)
        return _coconut_tail_call_of(Left)(max(  #820 (line in Coconut source)
            (r.x for r in _coconut_where_results_0 if r.x.startswith((".", "["))),  #821 (line in Coconut source)
            key=lambda msg: len(_split_path(msg)[0]),  #822 (line in Coconut source)
            default=(  #823 (line in Coconut source)
                # (of an A?, A's error says more)
                _parse(_coconut_where_others_0[0], v).x if len(_coconut_where_others_0) == 1  #825 (line in Coconut source)
                else f"parsing {_type_name(tp)} failed, no alternative matched {_value_type_name(v)}")))  #826 (line in Coconut source)
    return __coconut_none_coalesce_2__  #820 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #818 (line in Coconut source)


@_coconut_tco  #833 (line in Coconut source)
def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #833 (line in Coconut source)
    if "Left" in items:  #835 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"])))  #834 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Right,  #838 (line in Coconut source)
        _at(  #836 (line in Coconut source)
            '.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"])))  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #833 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #842 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #843 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping, frozendict)  #844 (line in Coconut source)


if TYPE_CHECKING:  #847 (line in Coconut source)
    @_coconut_tco  #847 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #847 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #847 (line in Coconut source)

        _coconut_case_item_22 = origin  #856 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #856 (line in Coconut source)
        _coconut_case_item_23 = args  #856 (line in Coconut source)
        if _coconut.bool():  #856 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, _coconut.abc.Sequence)  #856 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_23) == 2  #856 (line in Coconut source)
            _coconut_case_item_24 = _coconut_case_item_23[1]  # pyright: ignore[reportGeneralTypeIssues]  #856 (line in Coconut source)
            elem_tp = _coconut_case_item_23[0]  # pyright: ignore[reportGeneralTypeIssues]  #856 (line in Coconut source)
            return ((fmap)(tuple, _parse_elems([elem_tp,] * len(elems), elems)))  #857 (line in Coconut source)
        _coconut_case_item_25 = origin  #859 (line in Coconut source)
        if _coconut.bool():  #859 (line in Coconut source)
            if args and len(args) != len(elems):  #859 (line in Coconut source)
                return Left(  #859 (line in Coconut source)
                    f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #860 (line in Coconut source)
        _coconut_case_item_26 = origin  #862 (line in Coconut source)
        if _coconut.bool():  #863 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #862 (line in Coconut source)
            return ((fmap)(tuple, _parse_elems(list(_coconut_case_args_1) or [T.Any,] * len(elems), elems)))  #863 (line in Coconut source)
        return (fmap)(  #865 (line in Coconut source)
            origin  #871 (line in Coconut source)
            if origin in (list, frozenset, set)  #872 (line in Coconut source)
            else list  #873 (line in Coconut source)
            if origin in _SEQUENCES  #874 (line in Coconut source)
            else frozenset,  #875 (line in Coconut source)
            _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #870 (line in Coconut source)


else:  #847 (line in Coconut source)
    @_coconut_tco  #847 (line in Coconut source)
    @_coconut_match_params('1 tp, origin, args, elems', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "elems": 'T.Tuple[Value, ...]', "return": 'Either'})  #847 (line in Coconut source)
    def _parse_array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #847 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #847 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #847 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #847 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #847 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #847 (line in Coconut source)
        # a homogeneous tuple, T.Tuple[A, ...]
        if not _coconut_match_check_12:  #856 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #856 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #856 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #856 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_match_args[2]  #856 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #856 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_134, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_134, _coconut.list) or _coconut.isinstance(_coconut_match_temp_134, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_134, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_134) == 2) and (_coconut_match_temp_134[1] == Ellipsis):  #856 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_134[0]  #856 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_135  #856 (line in Coconut source)
                        if not _coconut_match_kwargs:  #856 (line in Coconut source)
                            _coconut_match_check_12 = True  #856 (line in Coconut source)
            if _coconut_match_check_12:  #856 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #856 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #856 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_134, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_134, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_134, _coconut.str_like_types)):  #856 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ==tuple, (elem_tp, ==Ellipsis), elems)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #856 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #857 (line in Coconut source)

        if not _coconut_match_check_12:  #859 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #859 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #859 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #859 (line in Coconut source)
                    _coconut_match_temp_136 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #859 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #859 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_136  #859 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_137  #859 (line in Coconut source)
                    if not _coconut_match_kwargs:  #859 (line in Coconut source)
                        _coconut_match_check_12 = True  #859 (line in Coconut source)
            if _coconut_match_check_12:  #859 (line in Coconut source)
                args = _coconut_match_set_name_args  #859 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #859 (line in Coconut source)
                if args and len(args) != len(elems):  #859 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #859 (line in Coconut source)
                        f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #860 (line in Coconut source)
                else:  #859 (line in Coconut source)
                    _coconut_match_check_12 = False  #859 (line in Coconut source)

        if not _coconut_match_check_12:  #862 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #862 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #862 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #862 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #862 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #862 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_138  #862 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_139  #862 (line in Coconut source)
                    if not _coconut_match_kwargs:  #862 (line in Coconut source)
                        _coconut_match_check_12 = True  #862 (line in Coconut source)
            if _coconut_match_check_12:  #862 (line in Coconut source)
                args = _coconut_match_set_name_args  #862 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #862 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #863 (line in Coconut source)

        if not _coconut_match_check_12:  #865 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #865 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #865 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #865 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #865 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #865 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_140  #865 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_141  #865 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_142  #865 (line in Coconut source)
                if not _coconut_match_kwargs:  #865 (line in Coconut source)
                    _coconut_match_check_12 = True  #865 (line in Coconut source)
            if _coconut_match_check_12:  #865 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #865 (line in Coconut source)
                args = _coconut_match_set_name_args  #865 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #865 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #870 (line in Coconut source)
                    origin  #871 (line in Coconut source)
                    if origin in (list, frozenset, set)  #872 (line in Coconut source)
                    else list  #873 (line in Coconut source)
                    if origin in _SEQUENCES  #874 (line in Coconut source)
                    else frozenset,  #875 (line in Coconut source)
                    _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #870 (line in Coconut source)



        if _coconut_match_check_12 is False:  #847 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array', _coconut_match_args, _coconut_match_kwargs)  #847 (line in Coconut source)




@_coconut_tco  #879 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #879 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at(f"[{i}]", _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #879 (line in Coconut source)


if TYPE_CHECKING:  #883 (line in Coconut source)
    @_coconut_tco  #883 (line in Coconut source)
    def fromJSONKey(tp: T.Any, key: str) -> Either:  #883 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #883 (line in Coconut source)

        _coconut_case_tp_5 = tp  #891 (line in Coconut source)
        if (defines)(type_parts(_coconut_case_tp_5)[0], "__parseJSONKey__"):  #894 (line in Coconut source)
            return method(type_parts(_coconut_case_tp_5)[0], "__parseJSONKey__")(key)  #895 (line in Coconut source)
        _coconut_case_item_27 = tp  #896 (line in Coconut source)
        if _coconut.bool():  #896 (line in Coconut source)
            return {"true": Right(True), "false": Right(False)}.get(  #896 (line in Coconut source)
                key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #897 (line in Coconut source)
        _coconut_case_tp_6 = _coconut_sentinel  #899 (line in Coconut source)
        if (_is_subclass)(_coconut_case_tp_6, int) or _coconut_case_tp_6 is float:  #899 (line in Coconut source)
            return (((fmap)(Right,  #901 (line in Coconut source)
                safe_call(_coconut_case_tp_6, key)))  #900 (line in Coconut source)
                .result_or(  #902 (line in Coconut source)
                    Left(  #903 (line in Coconut source)
                        f"parsing {_haskell_names.get(_coconut_case_tp_6, _coconut_case_tp_6.__name__)} failed, could not parse key {key!r}")))  #904 (line in Coconut source)
        _coconut_case_tp_7 = _coconut_sentinel  #908 (line in Coconut source)
        if (_is_subclass)(type_parts(_coconut_case_tp_7)[0], Wrapper):  #908 (line in Coconut source)
            return ((fmap)(type_parts(_coconut_case_tp_7)[0], fromJSONKey(_wrapped(*type_parts(_coconut_case_tp_7)), key)))  #909 (line in Coconut source)
        _coconut_case_tp_8 = _coconut_sentinel  #911 (line in Coconut source)
        if _is_data(_coconut_case_tp_8):  #911 (line in Coconut source)
            return _parse(_coconut_case_tp_8, String(key))  #911 (line in Coconut source)
        return Right(key)  #912 (line in Coconut source)


else:  #883 (line in Coconut source)
    @_coconut_tco  #883 (line in Coconut source)
    @_coconut_match_params('0 tp, key', {"tp": 'T.Any', "key": 'str', "return": 'Either'})  #883 (line in Coconut source)
    def fromJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #883 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #883 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #883 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #883 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #883 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #883 (line in Coconut source)
        if not _coconut_match_check_13:  #891 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #891 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #891 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #891 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #891 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_143  #891 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_144  #891 (line in Coconut source)
                if not _coconut_match_kwargs:  #891 (line in Coconut source)
                    _coconut_match_check_13 = True  #891 (line in Coconut source)
            if _coconut_match_check_13:  #891 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #891 (line in Coconut source)
                key = _coconut_match_set_name_key  #891 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__parseJSONKey__"):  #894 (line in Coconut source)

                    return _coconut_tail_call_of(method(type_parts(tp)[0], "__parseJSONKey__"))(key)  #895 (line in Coconut source)
                else:  #894 (line in Coconut source)
                    _coconut_match_check_13 = False  #891 (line in Coconut source)

        if not _coconut_match_check_13:  #896 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #896 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #896 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #896 (line in Coconut source)
                    _coconut_match_temp_145 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #896 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_145  #896 (line in Coconut source)
                    if not _coconut_match_kwargs:  #896 (line in Coconut source)
                        _coconut_match_check_13 = True  #896 (line in Coconut source)
            if _coconut_match_check_13:  #896 (line in Coconut source)
                key = _coconut_match_set_name_key  #896 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(  #896 (line in Coconut source)
                    key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #897 (line in Coconut source)

        if not _coconut_match_check_13:  #899 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #899 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #899 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #899 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #899 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_146  #899 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_147  #899 (line in Coconut source)
                if not _coconut_match_kwargs:  #899 (line in Coconut source)
                    _coconut_match_check_13 = True  #899 (line in Coconut source)
            if _coconut_match_check_13:  #899 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #899 (line in Coconut source)
                key = _coconut_match_set_name_key  #899 (line in Coconut source)
                if (_is_subclass)(tp, int) or tp is float:  #899 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right,  #901 (line in Coconut source)
                        safe_call(tp, key)))  #900 (line in Coconut source)
                        .result_or)(  #902 (line in Coconut source)
                            Left(  #903 (line in Coconut source)
                                f"parsing {_haskell_names.get(tp, tp.__name__)} failed, could not parse key {key!r}"))  #904 (line in Coconut source)
                else:  #899 (line in Coconut source)
                    _coconut_match_check_13 = False  #899 (line in Coconut source)

        if not _coconut_match_check_13:  #908 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #908 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #908 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #908 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #908 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_148  #908 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_149  #908 (line in Coconut source)
                if not _coconut_match_kwargs:  #908 (line in Coconut source)
                    _coconut_match_check_13 = True  #908 (line in Coconut source)
            if _coconut_match_check_13:  #908 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #908 (line in Coconut source)
                key = _coconut_match_set_name_key  #908 (line in Coconut source)
                if (_is_subclass)(type_parts(tp)[0], Wrapper):  #908 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type_parts(tp)[0], fromJSONKey(_wrapped(*type_parts(tp)), key))  #909 (line in Coconut source)
                else:  #908 (line in Coconut source)
                    _coconut_match_check_13 = False  #908 (line in Coconut source)

        if not _coconut_match_check_13:  #911 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #911 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #911 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #911 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #911 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_150  #911 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_151  #911 (line in Coconut source)
                if not _coconut_match_kwargs:  #911 (line in Coconut source)
                    _coconut_match_check_13 = True  #911 (line in Coconut source)
            if _coconut_match_check_13:  #911 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #911 (line in Coconut source)
                key = _coconut_match_set_name_key  #911 (line in Coconut source)
                if _is_data(tp):  #911 (line in Coconut source)

                    return _coconut_tail_call_of(_parse)(tp, String(key))  #911 (line in Coconut source)
                else:  #911 (line in Coconut source)
                    _coconut_match_check_13 = False  #911 (line in Coconut source)

        if not _coconut_match_check_13:  #912 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #912 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #912 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #912 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_152  #912 (line in Coconut source)
                if not _coconut_match_kwargs:  #912 (line in Coconut source)
                    _coconut_match_check_13 = True  #912 (line in Coconut source)
            if _coconut_match_check_13:  #912 (line in Coconut source)
                key = _coconut_match_set_name_key  #912 (line in Coconut source)

                return _coconut_tail_call_of(Right)(key)  #912 (line in Coconut source)



        if _coconut_match_check_13 is False:  #883 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromJSONKey', _coconut_match_args, _coconut_match_kwargs)  #883 (line in Coconut source)




_haskell_names = {int: "Int", float: "Double"}  #915 (line in Coconut source)


@_coconut_tco  #918 (line in Coconut source)
def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #918 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #923 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #924 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(dict, _sequence(  #919 (line in Coconut source)
        (_at(_key_path(k), (_both)(fromJSONKey(_coconut_where_key_tp_0, k), _parse(_coconut_where_value_tp_0, item)))  #920 (line in Coconut source)
        for k, item in items.items())))  #921 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #918 (line in Coconut source)


@_coconut_tco  #927 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #927 (line in Coconut source)
    if (isinstance)(a, Left):  #928 (line in Coconut source)
        return a  #928 (line in Coconut source)
    if (isinstance)(b, Left):  #928 (line in Coconut source)
        return b  #928 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #928 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #927 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #931 (line in Coconut source)

@_coconut_tco  #935 (line in Coconut source)
def genericParseJSON(opts: Options, tp: TypeForm[_coconut_typevar_A_1], v: Value) -> Either[str, _coconut_typevar_A_1]:  #931 (line in Coconut source)
    """
    genericParseJSON :: (Generic a, GFromJSON (Rep a)) => Options -> Value -> Parser a
    -- parses a data type, or a union, as opts say
    """  #935 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_1 = type_parts(tp)  #941 (line in Coconut source)


    if (hasattr)(_coconut_where_origin_3, "_fields") and not opts.tagSingleConstructors:  #938 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(opts, _coconut_where_origin_3, _coconut_where_args_1, _coconut_where_origin_3, v)  #937 (line in Coconut source)
    return _coconut_tail_call_of(_parse_variant)(opts, _coconut_where_origin_3, _coconut_where_args_1, _cases(_coconut_where_origin_3) or (_coconut_where_origin_3,), v)  #939 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseJSON)  #931 (line in Coconut source)


@_coconut_tco  #944 (line in Coconut source)
def _parse_data(  #944 (line in Coconut source)
    opts: Options,  #945 (line in Coconut source)
    cls: T.Any,  #946 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #947 (line in Coconut source)
    owner: T.Any,  #948 (line in Coconut source)
    v: Value  #949 (line in Coconut source)
    ) -> Either:  #950 (line in Coconut source)
    """A data type (or a variant of the union owner) from an Object of its fields."""  #951 (line in Coconut source)
    types = field_types(cls, args, owner)  #952 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(types) == 1 and _variant_base(cls) is None:  #953 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, _parse(types[cls._fields[0]], v))  #954 (line in Coconut source)
    if not (_coconut.isinstance)(v, Object):  #955 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #956 (line in Coconut source)
    unknown = v.items.keys() - {  #957 (line in Coconut source)
        *map(opts.fieldLabelModifier, types), _tag_field(opts.sumEncoding)}  #958 (line in Coconut source)
    if opts.rejectUnknownFields and unknown:  #960 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #961 (line in Coconut source)
            f"parsing {cls.__name__} failed, unknown fields: {sorted(unknown)!r}")  #962 (line in Coconut source)
    fields = (_parse_field(opts, cls, tp, v.items, name) for name, tp in types.items())  #964 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda values: cls(*values), _sequence(fields))  #965 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #944 (line in Coconut source)


def _tag_field(encoding: SumEncoding) -> _coconut.typing.Optional[str]:  #968 (line in Coconut source)
    return (encoding.tagFieldName if (_coconut.isinstance)(encoding, TaggedObject) else None)  #969 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_field)  #968 (line in Coconut source)


@_coconut_tco  #973 (line in Coconut source)
def _parse_field(  #973 (line in Coconut source)
    opts: Options,  #974 (line in Coconut source)
    cls: T.Any,  #975 (line in Coconut source)
    tp: T.Any,  #976 (line in Coconut source)
    items: T.Mapping[str, Value],  #977 (line in Coconut source)
    name: str  #978 (line in Coconut source)
    ) -> Either:  #979 (line in Coconut source)
    """The field called name (of type tp) of a cls, from the items of an Object."""  #980 (line in Coconut source)
    label = opts.fieldLabelModifier(name)  #981 (line in Coconut source)
    if label in items:  #982 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(label), _parse(tp, items[label]))  #983 (line in Coconut source)
    if name in field_defaults(cls):  #984 (line in Coconut source)
        return _coconut_tail_call_of(Right)(field_defaults(cls)[name])  #985 (line in Coconut source)
    if opts.allowOmittedFields and _is_optional(tp):  #986 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(T.Any, omittedField(tp)).x)  #987 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'parsing {cls.__name__} failed, key "{label}" not found')  #988 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #973 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #991 (line in Coconut source)

@_coconut_tco  #995 (line in Coconut source)
def omittedField(tp: TypeForm[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #991 (line in Coconut source)
    """
    omittedField :: FromJSON a => Maybe a
    -- what a missing field of type tp is, if it can be missing
    """  #995 (line in Coconut source)
    if not _is_optional(tp):  #998 (line in Coconut source)
        return nothing  #998 (line in Coconut source)
    return _coconut_tail_call_of(Just)(T.cast(T.Any, nothing if type_parts(tp)[0] in (Maybe, Just) else None))  #999 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omittedField)  #991 (line in Coconut source)


@_coconut_tco  #1003 (line in Coconut source)
def _parse_variant(  #1003 (line in Coconut source)
    opts: Options,  #1004 (line in Coconut source)
    base: T.Any,  #1005 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #1006 (line in Coconut source)
    classes: T.Tuple[T.Any, ...],  #1007 (line in Coconut source)
    v: Value  #1008 (line in Coconut source)
    ) -> Either:  #1009 (line in Coconut source)
    """A union, by the name of its variant, however opts say that's written."""  #1010 (line in Coconut source)
    variants = {opts.constructorTagModifier(cls.__name__): cls for cls in classes}  #1011 (line in Coconut source)
    if (  #1012 (line in Coconut source)
        opts.allNullaryToStringTag  #1013 (line in Coconut source)
        and _all_nullary(base)  #1014 (line in Coconut source)
        and (_coconut.isinstance)(v, String)  #1015 (line in Coconut source)
        and v.text in variants):  #1016 (line in Coconut source)
        return _coconut_tail_call_of(Right)(variants[v.text]())  #1018 (line in Coconut source)
    if (_coconut.isinstance)(opts.sumEncoding, UntaggedValue):  #1019 (line in Coconut source)
        return _coconut_tail_call_of(_parse_untagged)(opts, base, args, variants, v)  #1020 (line in Coconut source)
    _coconut_case_match_to_4 = _untag(opts.sumEncoding, v)  #1021 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #1022 (line in Coconut source)
    if TYPE_CHECKING:  #1022 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #1022 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #1022 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #1022 (line in Coconut source)
        name = _coconut.unmatched  #1022 (line in Coconut source)
        contents = _coconut.unmatched  #1022 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #1022 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_4[0]  #1022 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_case_match_to_4[1]  #1022 (line in Coconut source)
        _coconut_case_match_check_4 = True  #1022 (line in Coconut source)
    if _coconut_case_match_check_4:  #1022 (line in Coconut source)
        name = _coconut_match_set_name_name  #1022 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #1022 (line in Coconut source)
    if _coconut_case_match_check_4 and not (name in variants):  #1022 (line in Coconut source)
        _coconut_case_match_check_4 = False  #1022 (line in Coconut source)

    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #1022 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (name, contents)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1022 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #1022 (line in Coconut source)
        if TYPE_CHECKING:  #1022 (line in Coconut source)
            assert name in variants  #1022 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(  #1023 (line in Coconut source)
            opts,  #1024 (line in Coconut source)
            variants[name],  #1025 (line in Coconut source)
            args,  #1026 (line in Coconut source)
            base,  #1027 (line in Coconut source)
            contents if variants[name]._fields else emptyObject)  #1028 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #1030 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #1031 (line in Coconut source)
            f"parsing {base.__name__} failed, expected one of the tags {sorted(variants)!r}")  #1032 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #1003 (line in Coconut source)


if TYPE_CHECKING:  #1036 (line in Coconut source)
    def _untag(encoding: SumEncoding, v: Value) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]:  #1036 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #1036 (line in Coconut source)

        if _coconut.isinstance(encoding, TaggedObject) and _coconut.isinstance(v,  #1040 (line in Coconut source)
            Object):  #1041 (line in Coconut source)
            tag = encoding.tagFieldName  #1042 (line in Coconut source)
            _coconut_case_items_2 = v.items  #1042 (line in Coconut source)
            if tag in _coconut_case_items_2 and (_coconut.isinstance)(_coconut_case_items_2[tag], String):  #1042 (line in Coconut source)
                _coconut_case_name_0 = T.cast(String, _coconut_case_items_2[tag])  #1044 (line in Coconut source)
                return (_coconut_case_name_0.text, Object(_coconut_case_items_2))  #1045 (line in Coconut source)
        if _coconut.isinstance(encoding, ObjectWithSingleField) and _coconut.isinstance(v,  #1047 (line in Coconut source)
            Object):  #1048 (line in Coconut source)
            _coconut_case_items_3 = v.items  #1049 (line in Coconut source)
            if len(_coconut_case_items_3) == 1:  #1049 (line in Coconut source)
                return tuple(_coconut_case_items_3.items())[0]  #1050 (line in Coconut source)
        if _coconut.isinstance(encoding, TwoElemArray) and _coconut.isinstance(v, Array) and _coconut.isinstance(v.elems, _coconut.abc.Sequence) and not _coconut.isinstance(v.elems, (_coconut.str, _coconut.bytes)) and _coconut.len(v.elems) == 2 and _coconut.bool():  #1051 (line in Coconut source)
            _coconut_case_item_28 = v.elems[0]  # pyright: ignore[reportGeneralTypeIssues]  #1051 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, String)  #1051 (line in Coconut source)
            _coconut_case_name_1 = _coconut_case_item_28.text  #1051 (line in Coconut source)
            contents = v.elems[1]  # pyright: ignore[reportGeneralTypeIssues]  #1051 (line in Coconut source)
            return (_coconut_case_name_1, contents)  #1051 (line in Coconut source)
        return None  #1052 (line in Coconut source)


else:  #1036 (line in Coconut source)
    @_coconut_match_params('2 encoding, v', {"encoding": 'SumEncoding', "v": 'Value', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]'})  #1036 (line in Coconut source)
    def _untag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1036 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #1036 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #1036 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1036 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1036 (line in Coconut source)
        if not _coconut_match_check_14:  #1039 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1039 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_args[0]  #1039 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[1]  #1039 (line in Coconut source)
                if (  #1039 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_153, TaggedObject)) and (_coconut.isinstance(_coconut_match_temp_154, Object)):  #1040 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_match_temp_153 if _coconut_type(_coconut_match_temp_153) is TaggedObject and _coconut.len(_coconut_match_temp_153) == 2 else _coconut_match_data_fields(_coconut_match_temp_153, TaggedObject, 'TaggedObject', 2)  #1039 (line in Coconut source)
                    _coconut_match_temp_156 = _coconut_match_data_fields(_coconut_match_temp_154, Object, 'Object', 1)  #1039 (line in Coconut source)
                    if (_coconut_match_temp_155 is not None) and (_coconut_match_temp_156 is not None):  #1039 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_155[0]  #1039 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_156[0]  #1039 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1039 (line in Coconut source)
                            _coconut_match_check_14 = True  #1039 (line in Coconut source)
            if _coconut_match_check_14:  #1039 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #1039 (line in Coconut source)
                items = _coconut_match_set_name_items  #1039 (line in Coconut source)
                if tag in items and (_coconut.isinstance)(items[tag], String):  #1042 (line in Coconut source)

                    name = T.cast(String, items[tag])  #1044 (line in Coconut source)
                    return (name.text, Object(items))  #1045 (line in Coconut source)
                else:  #1042 (line in Coconut source)
                    _coconut_match_check_14 = False  #1039 (line in Coconut source)

        if not _coconut_match_check_14:  #1046 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1046 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_args[0]  #1046 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[1]  #1046 (line in Coconut source)
                if (  #1046 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_157, ObjectWithSingleField)) and (_coconut.isinstance(_coconut_match_temp_158, Object)):  #1047 (line in Coconut source)
                    _coconut_match_temp_159 = _coconut_match_temp_157 if _coconut_type(_coconut_match_temp_157) is ObjectWithSingleField and _coconut.len(_coconut_match_temp_157) == 0 else _coconut_match_data_fields(_coconut_match_temp_157, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #1046 (line in Coconut source)
                    _coconut_match_temp_160 = _coconut_match_data_fields(_coconut_match_temp_158, Object, 'Object', 1)  #1046 (line in Coconut source)
                    if (_coconut_match_temp_159 is not None) and (_coconut_match_temp_160 is not None):  #1046 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_160[0]  #1046 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1046 (line in Coconut source)
                            _coconut_match_check_14 = True  #1046 (line in Coconut source)
            if _coconut_match_check_14:  #1046 (line in Coconut source)
                items = _coconut_match_set_name_items  #1046 (line in Coconut source)
                if len(items) == 1:  #1049 (line in Coconut source)

                    return tuple(items.items())[0]  #1050 (line in Coconut source)
                else:  #1049 (line in Coconut source)
                    _coconut_match_check_14 = False  #1046 (line in Coconut source)

        if not _coconut_match_check_14:  #1051 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1051 (line in Coconut source)
                _coconut_match_temp_161 = _coconut_match_args[0]  #1051 (line in Coconut source)
                _coconut_match_temp_162 = _coconut_match_args[1]  #1051 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_161, TwoElemArray)) and (_coconut.isinstance(_coconut_match_temp_162, Array)):  #1051 (line in Coconut source)
                    _coconut_match_temp_163 = _coconut_match_temp_161 if _coconut_type(_coconut_match_temp_161) is TwoElemArray and _coconut.len(_coconut_match_temp_161) == 0 else _coconut_match_data_fields(_coconut_match_temp_161, TwoElemArray, 'TwoElemArray', 0)  #1051 (line in Coconut source)
                    _coconut_match_temp_164 = _coconut_match_data_fields(_coconut_match_temp_162, Array, 'Array', 1)  #1051 (line in Coconut source)
                    if (_coconut_match_temp_163 is not None) and (_coconut_match_temp_164 is not None):  #1051 (line in Coconut source)
                        _coconut_match_temp_165 = _coconut_match_temp_164[0]  #1051 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_165, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_165, _coconut.list) or _coconut.isinstance(_coconut_match_temp_165, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_165, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_165) == 2):  #1051 (line in Coconut source)
                            _coconut_match_temp_166 = _coconut_match_temp_165[0]  #1051 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_165[1]  #1051 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_166, String):  #1051 (line in Coconut source)
                                _coconut_match_temp_167 = _coconut_match_data_fields(_coconut_match_temp_166, String, 'String', 1)  #1051 (line in Coconut source)
                                if _coconut_match_temp_167 is not None:  #1051 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_167[0]  #1051 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #1051 (line in Coconut source)
                                        _coconut_match_check_14 = True  #1051 (line in Coconut source)
            if _coconut_match_check_14:  #1051 (line in Coconut source)
                name = _coconut_match_set_name_name  #1051 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #1051 (line in Coconut source)
                if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_165, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_165, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_165, _coconut.str_like_types)):  #1051 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TwoElemArray(), Array((String(name), contents)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1051 (line in Coconut source)

                return (name, contents)  #1051 (line in Coconut source)

        if not _coconut_match_check_14:  #1052 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1052 (line in Coconut source)
                if not _coconut_match_kwargs:  #1052 (line in Coconut source)
                    _coconut_match_check_14 = True  #1052 (line in Coconut source)
            if _coconut_match_check_14:  #1052 (line in Coconut source)

                return None  #1052 (line in Coconut source)



        if _coconut_match_check_14 is False:  #1036 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _untag', _coconut_match_args, _coconut_match_kwargs)  #1036 (line in Coconut source)




@_coconut_tco  #1055 (line in Coconut source)
def _parse_untagged(  #1055 (line in Coconut source)
    opts: Options,  #1056 (line in Coconut source)
    base: T.Any,  #1057 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #1058 (line in Coconut source)
    variants: T.Mapping[str, T.Any],  #1059 (line in Coconut source)
    v: Value  #1060 (line in Coconut source)
    ) -> Either:  #1061 (line in Coconut source)
    """The first variant that v can be."""  #1062 (line in Coconut source)
    _coconut_where_results_1 = (  #1066 (line in Coconut source)
        _parse_data(opts, cls, args, base, v) if cls._fields  #1067 (line in Coconut source)
        else Right(cls()) if v == String(name) else Left(name)  #1068 (line in Coconut source)
        for name, cls in variants.items())  #1069 (line in Coconut source)
    _coconut_where_successes_0 = (result for result in _coconut_where_results_1 if (isinstance)(result, Right))  #1071 (line in Coconut source)


    if (__coconut_none_coalesce_3__ := next(_coconut_where_successes_0, None)) is None:  #1063 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #1063 (line in Coconut source)
            f"parsing {base.__name__} failed, no variant matched {_value_type_name(v)}")  #1064 (line in Coconut source)
    return __coconut_none_coalesce_3__  #1063 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_untagged)  #1055 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #1077 (line in Coconut source)
class _Deriver(T.Protocol):  #1074 (line in Coconut source)
    """A decorator that returns the type it's given."""  #1075 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_3, /) -> _coconut_typevar_A_3:  #1077 (line in Coconut source)
        ...  #1077 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #1077 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1077 (line in Coconut source)

def deriveJSON(opts: Options) -> _Deriver:  #1080 (line in Coconut source)
    """
    deriveJSON :: Options -> Name -> Q [Dec]
    -- (from Data.Aeson.TH) a decorator for a data type, or a function to
    --  call on a union, that makes it convert to and from JSON as opts say:
    --      instance ToJSON a where toJSON = genericToJSON opts
    --      instance FromJSON a where parseJSON = genericParseJSON opts
    """  #1087 (line in Coconut source)
    return _coconut_partial(_derive_json, opts)  #1088 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveJSON)  #1080 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #1091 (line in Coconut source)

def _derive_json(opts: Options, tp: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #1091 (line in Coconut source)
    @instance(tp)  #1092 (line in Coconut source)
    class _Derived():  #1093 (line in Coconut source)
        @_coconut_tco  #1094 (line in Coconut source)
        def __toJSON__(self) -> Value:  #1094 (line in Coconut source)
            return _coconut_tail_call_of(genericToJSON)(opts, self)  #1094 (line in Coconut source)

        # (for whatever else follows from them, such as a schema)

        @staticmethod  #1097 (line in Coconut source)
        def __jsonOptions__() -> Options:  #1098 (line in Coconut source)
            return opts  #1098 (line in Coconut source)


        @classmethod  #1100 (line in Coconut source)
        @_coconut_tco  #1101 (line in Coconut source)
        def __parseJSON__(cls, v: Value, *args: T.Any) -> Either:  #1101 (line in Coconut source)
            return _coconut_tail_call_of(genericParseJSON)(opts, T.cast(T.Any, cls)[args] if args else cls, v)  #1102 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Value": lambda: Value, "Options": lambda: Options, "T": lambda: T, "Either": lambda: Either})  #1102 (line in Coconut source)

    return tp  #1104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_json)  #1091 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #1107 (line in Coconut source)

@_coconut_tco  #1110 (line in Coconut source)
def fromJSON(tp: TypeForm[_coconut_typevar_A_5], v: Value) -> Result[_coconut_typevar_A_5]:  #1107 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #1110 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #1111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #1107 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #1114 (line in Coconut source)

@_coconut_tco  #1118 (line in Coconut source)
def parseJSON(tp: TypeForm[_coconut_typevar_A_6], v: Value) -> Either[str, _coconut_typevar_A_6]:  #1114 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #1118 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #1119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #1114 (line in Coconut source)


@_coconut_tco  #1122 (line in Coconut source)
def _float_or_exact(s: str) -> _coconut.typing.Union[float, Scientific]:  #1122 (line in Coconut source)
    """The number that s is, as a float if that has the same digits."""  #1123 (line in Coconut source)
    near = float(s)  #1124 (line in Coconut source)
    # (every number of up to 15 digits does)
    if len(s) <= 16 and 1e-300 < abs(near) < 1e300:  #1126 (line in Coconut source)
        return near  #1127 (line in Coconut source)
    exact = T.cast(Just[Scientific], _from_text(s)).x  #1128 (line in Coconut source)
    if near == 0 and not exact:  #1129 (line in Coconut source)
        return near  #1129 (line in Coconut source)
    return _coconut_tail_call_of(_simplest)(exact)  #1129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_or_exact)  #1122 (line in Coconut source)


@_coconut_tco  #1132 (line in Coconut source)
def _loads(s: _coconut.typing.Union[bytes, str]) -> Either[str, Value]:  #1132 (line in Coconut source)
    """The Value for some JSON, or what's wrong with it."""  #1133 (line in Coconut source)
    try:  #1134 (line in Coconut source)
        plain = _json.loads(s, parse_constant=_no_constant, parse_float=_float_or_exact)  #1135 (line in Coconut source)
    except ValueError as err:  #1136 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #1137 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_from_plain(plain))  #1138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loads)  #1132 (line in Coconut source)


def _no_constant(name: str) -> T.NoReturn:  #1141 (line in Coconut source)
    raise ValueError(f"{name} isn't JSON")  #1142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_constant)  #1141 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #1145 (line in Coconut source)

@_coconut_tco  #1148 (line in Coconut source)
def eitherDecode(tp: TypeForm[_coconut_typevar_A_7], s: _coconut.typing.Union[bytes, str]) -> Either[str, _coconut_typevar_A_7]:  #1145 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #1148 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_loads(s).__bind__(_coconut_partial(_parse, tp)))  #1149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #1145 (line in Coconut source)


@_coconut_tco  #1152 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #1152 (line in Coconut source)
    # aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #1154 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #1154 (line in Coconut source)
    return result  #1154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #1152 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #1157 (line in Coconut source)

@_coconut_tco  #1160 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_8], s: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_A_8]:  #1157 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #1160 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #1161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #1157 (line in Coconut source)


decodeStrict = decode  #1164 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #1165 (line in Coconut source)
decodeStrictText = decode  #1166 (line in Coconut source)
eitherDecodeStrictText = eitherDecode  #1167 (line in Coconut source)
# (the versions with a prime parse eagerly, as these always do)
decode_ = decode  #1169 (line in Coconut source)
eitherDecode_ = eitherDecode  #1170 (line in Coconut source)
decodeStrict_ = decode  #1171 (line in Coconut source)
eitherDecodeStrict_ = eitherDecode  #1172 (line in Coconut source)


class AesonException(Exception):  #1175 (line in Coconut source)
    """
    newtype AesonException = AesonException String
    -- what throwDecode throws
    """  #1179 (line in Coconut source)


@_coconut_tco  #1182 (line in Coconut source)
def throwDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> T.Any:  #1182 (line in Coconut source)
    """
    throwDecode :: (FromJSON a, MonadThrow m) => ByteString -> m a
    """  #1185 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: pure(r.x) if (isinstance)(r, Right) else throwM(AesonException(r.x)))))(eitherDecode(tp, s))  #1186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwDecode)  #1182 (line in Coconut source)


throwDecodeStrict = throwDecode  #1191 (line in Coconut source)
throwDecodeStrictText = throwDecode  #1192 (line in Coconut source)


@_coconut_tco  #1195 (line in Coconut source)
def encodeFile(path: str, x: T.Any) -> IO[Unit]:  #1195 (line in Coconut source)
    """
    encodeFile :: ToJSON a => FilePath -> a -> IO ()
    """  #1198 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, encode(x)))  #1199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #1195 (line in Coconut source)


def _write_file(path: str, contents: bytes) -> Unit:  #1202 (line in Coconut source)
    with open(path, "wb") as handle:  #1203 (line in Coconut source)
        handle.write(contents)  #1204 (line in Coconut source)
    return ()  #1205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #1202 (line in Coconut source)


def _read_file(path: str) -> bytes:  #1208 (line in Coconut source)
    with open(path, "rb") as handle:  #1209 (line in Coconut source)
        return handle.read()  #1210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #1208 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #1213 (line in Coconut source)

@_coconut_tco  #1216 (line in Coconut source)
def decodeFileStrict(tp: TypeForm[_coconut_typevar_A_9], path: str) -> IO[Maybe[_coconut_typevar_A_9]]:  #1213 (line in Coconut source)
    """
    decodeFileStrict :: FromJSON a => FilePath -> IO (Maybe a)
    """  #1216 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: decode(tp, _read_file(path)))  #1217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileStrict)  #1213 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #1220 (line in Coconut source)

@_coconut_tco  #1223 (line in Coconut source)
def eitherDecodeFileStrict(tp: TypeForm[_coconut_typevar_A_10], path: str) -> IO[Either[str, _coconut_typevar_A_10]]:  #1220 (line in Coconut source)
    """
    eitherDecodeFileStrict :: FromJSON a => FilePath -> IO (Either String a)
    """  #1223 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: eitherDecode(tp, _read_file(path)))  #1224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecodeFileStrict)  #1220 (line in Coconut source)


decodeFileStrict_ = decodeFileStrict  #1227 (line in Coconut source)
eitherDecodeFileStrict_ = eitherDecodeFileStrict  #1228 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #1234 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #1234 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #1237 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #1234 (line in Coconut source)


@_coconut_tco  #1241 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #1241 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #1244 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #1245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #1241 (line in Coconut source)


@_coconut_tco  #1248 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #1248 (line in Coconut source)
    if (isinstance)(v, kind):  #1249 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #1249 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #1249 (line in Coconut source)
        f"parsing {name} failed, expected {kind.__name__}, but encountered {_value_type_name(v)}")  #1250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #1248 (line in Coconut source)


@_coconut_tco  #1254 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #1254 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #1257 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #1258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #1254 (line in Coconut source)


@_coconut_tco  #1261 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #1261 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #1264 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #1265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #1261 (line in Coconut source)


@_coconut_tco  #1268 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #1268 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #1271 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #1272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #1268 (line in Coconut source)


@_coconut_tco  #1275 (line in Coconut source)
def withScientific(  #1275 (line in Coconut source)
    name: str,  #1276 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.Union[int, float, Scientific]], Either],  #1277 (line in Coconut source)
    v: Value  #1278 (line in Coconut source)
    ) -> Either:  #1279 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #1282 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #1283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #1275 (line in Coconut source)


@_coconut_tco  #1286 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #1286 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #1289 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #1290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #1286 (line in Coconut source)


@_coconut_tco  #1293 (line in Coconut source)
def withEmbeddedJSON(name: str, func: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1293 (line in Coconut source)
    """
    withEmbeddedJSON :: String -> (Value -> Parser a) -> Value -> Parser a
    -- for a String that itself holds JSON
    """  #1297 (line in Coconut source)
    return _coconut_tail_call_of(withText)(name, lambda s: _loads(s).__bind__(func), v)  #1298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEmbeddedJSON)  #1293 (line in Coconut source)


@_coconut_tco  #1301 (line in Coconut source)
def typeMismatch(expected: str, v: Value) -> Either:  #1301 (line in Coconut source)
    """
    typeMismatch :: String -> Value -> Parser a
    -- fails, saying what kind of JSON value was expected instead of v
    """  #1305 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"expected {expected}, but encountered {_value_type_name(v)}")  #1306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeMismatch)  #1301 (line in Coconut source)


@_coconut_tco  #1309 (line in Coconut source)
def unexpected(v: Value) -> Either:  #1309 (line in Coconut source)
    """
    unexpected :: Value -> Parser a
    """  #1312 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"unexpected {_value_type_name(v)}")  #1313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #1309 (line in Coconut source)


@_coconut_tco  #1316 (line in Coconut source)
def parseFail(msg: str) -> Either:  #1316 (line in Coconut source)
    """
    parseFail :: String -> Parser a
    """  #1319 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #1320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFail)  #1316 (line in Coconut source)


@_coconut_tco  #1323 (line in Coconut source)
def modifyFailure(func: _coconut.typing.Callable[[str], str], parser: Either) -> Either:  #1323 (line in Coconut source)
    """
    modifyFailure :: (String -> String) -> Parser a -> Parser a
    -- changes the message of a failure (but not where it happened)
    """  #1327 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_msg_0 = _split_path(parser.x) if (isinstance)(parser, Left) else ("", "")  #1333 (line in Coconut source)


    if (isinstance)(parser, Left):  #1330 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_path_0 + (": " if _coconut_where_path_0 else "") + func(_coconut_where_msg_0))  #1329 (line in Coconut source)
    return parser  #1330 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyFailure)  #1323 (line in Coconut source)


def _split_path(msg: str) -> (_coconut.typing.Tuple[str, str]):  #1336 (line in Coconut source)
    """Where a failure happened, and its message."""  #1337 (line in Coconut source)
    _coconut_where_found_0 = _re.match(r"((?:\.\w+|\[\d+\]|\['.*?'\])+): (.*)", msg, _re.DOTALL)  #1339 (line in Coconut source)


    return (_coconut_where_found_0.group(1), _coconut_where_found_0.group(2)) if _coconut_where_found_0 else ("", msg)  #1338 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path)  #1336 (line in Coconut source)


@_coconut_tco  #1342 (line in Coconut source)
def prependFailure(prefix: str, parser: Either) -> Either:  #1342 (line in Coconut source)
    """
    prependFailure :: String -> Parser a -> Parser a
    """  #1345 (line in Coconut source)
    return _coconut_tail_call_of(modifyFailure)((_coconut_left_section(_coconut.operator.add, prefix)), parser)  #1346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependFailure)  #1342 (line in Coconut source)


@_coconut_tco  #1349 (line in Coconut source)
def withPath(parser: Either, elem: JSONPathElement) -> Either:  #1349 (line in Coconut source)
    """
    (<?>) :: Parser a -> JSONPathElement -> Parser a
    -- adds where in a value parser was parsing to its error message
    """  #1353 (line in Coconut source)
    return _coconut_tail_call_of(_at)(_element_path(elem), parser)  #1354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPath)  #1349 (line in Coconut source)


_coconut_op_U3c_U3f_U3e = withPath  #1358 (line in Coconut source)


@_coconut_tco  #1361 (line in Coconut source)
def explicitParseField(  #1361 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1362 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1363 (line in Coconut source)
    key: str  #1364 (line in Coconut source)
    ) -> Either:  #1365 (line in Coconut source)
    """
    explicitParseField :: (Value -> Parser a) -> Object -> Key -> Parser a
    -- the key's value, parsed with parser
    """  #1369 (line in Coconut source)
    if key in obj:  #1372 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(key), parser(obj[key]))  #1371 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'key "{key}" not found')  #1373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseField)  #1361 (line in Coconut source)


@_coconut_tco  #1377 (line in Coconut source)
def explicitParseFieldMaybe(  #1377 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1378 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1379 (line in Coconut source)
    key: str  #1380 (line in Coconut source)
    ) -> Either:  #1381 (line in Coconut source)
    """
    explicitParseFieldMaybe :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1385 (line in Coconut source)
    if (_coconut.isinstance)(obj.get(key), Null):  #1388 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #1387 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(parser, obj, key)  #1389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe)  #1377 (line in Coconut source)


@_coconut_tco  #1393 (line in Coconut source)
def explicitParseFieldMaybe_(  #1393 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1394 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1395 (line in Coconut source)
    key: str  #1396 (line in Coconut source)
    ) -> Either:  #1397 (line in Coconut source)
    """
    explicitParseFieldMaybe' :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing
    """  #1401 (line in Coconut source)
    if key in obj:  #1402 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Just, explicitParseField(parser, obj, key))  #1402 (line in Coconut source)
    return _coconut_tail_call_of(Right)(nothing)  #1402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe_)  #1393 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #1405 (line in Coconut source)

@_coconut_tco  #1413 (line in Coconut source)
def field(  #1405 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1406 (line in Coconut source)
    key: str,  #1407 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11]=T.Any  #1408 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_11]:  #1409 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #1413 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseField)(_coconut_partial(_parse, tp), obj, key)  #1414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #1405 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #1417 (line in Coconut source)

@_coconut_tco  #1425 (line in Coconut source)
def fieldMaybe(  #1417 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1418 (line in Coconut source)
    key: str,  #1419 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12]=T.Any  #1420 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_12]]:  #1421 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1425 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe)(_coconut_partial(_parse, tp), obj, key)  #1426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #1417 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1429 (line in Coconut source)

@_coconut_tco  #1437 (line in Coconut source)
def fieldMaybe_(  #1429 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1430 (line in Coconut source)
    key: str,  #1431 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_13]=T.Any  #1432 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_13]]:  #1433 (line in Coconut source)
    """
    (.:!) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing (a null has to parse as a tp)
    """  #1437 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(_coconut_partial(_parse, tp), obj, key)  #1438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe_)  #1429 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1441 (line in Coconut source)

@_coconut_tco  #1449 (line in Coconut source)
def fieldOmit(  #1441 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1442 (line in Coconut source)
    key: str,  #1443 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_14]  #1444 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_14]:  #1445 (line in Coconut source)
    """
    (.:?=) :: FromJSON a => Object -> Key -> Parser a
    -- the omittedField of tp if the key is missing or null
    """  #1449 (line in Coconut source)
    _coconut_case_match_to_5 = omittedField(tp)  #1450 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1451 (line in Coconut source)
    if TYPE_CHECKING:  #1451 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1451 (line in Coconut source)
        _coconut_match_set_name_default = _coconut.unmatched  #1451 (line in Coconut source)
        default = _coconut.unmatched  #1451 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1451 (line in Coconut source)
        _coconut_match_temp_168 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #1451 (line in Coconut source)
        if _coconut_match_temp_168 is not None:  #1451 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_168[0]  #1451 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1451 (line in Coconut source)
    if _coconut_case_match_check_5:  #1451 (line in Coconut source)
        default = _coconut_match_set_name_default  #1451 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1451 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1451 (line in Coconut source)
            lambda m: m.x if (isinstance)(m, Just) else default,  #1452 (line in Coconut source)
            fieldMaybe(obj, key, tp))  #1451 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1454 (line in Coconut source)
        if TYPE_CHECKING:  #1454 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1454 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1454 (line in Coconut source)
            _coconut_match_temp_169 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1454 (line in Coconut source)
            if _coconut_match_temp_169 is not None:  #1454 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1454 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1454 (line in Coconut source)
            return _coconut_tail_call_of(field)(obj, key, tp)  #1454 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1450 (line in Coconut source)
        if TYPE_CHECKING:  #1450 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1450 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1450 (line in Coconut source)
                _coconut.match_already_handled()  #1450 (line in Coconut source)
            else:  #1450 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1450 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1450 (line in Coconut source)

    raise _coconut_MatchError('match omittedField(tp):', _coconut_case_match_to_5)  #1450 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldOmit)  #1441 (line in Coconut source)


parseField = field  #1457 (line in Coconut source)
parseFieldMaybe = fieldMaybe  #1458 (line in Coconut source)
parseFieldMaybe_ = fieldMaybe_  #1459 (line in Coconut source)
parseFieldOmit = fieldOmit  #1460 (line in Coconut source)


@_coconut_tco  #1463 (line in Coconut source)
def parseIndexedJSON(parser: _coconut.typing.Callable[[Value], Either], i: int, v: Value) -> Either:  #1463 (line in Coconut source)
    """
    parseIndexedJSON :: (Value -> Parser a) -> Int -> Value -> Parser a
    -- parses an element of an Array, adding its index to an error
    """  #1467 (line in Coconut source)
    return _coconut_tail_call_of(_at)(f"[{i}]", parser(v))  #1468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIndexedJSON)  #1463 (line in Coconut source)


@_coconut_tco  #1471 (line in Coconut source)
def listParser(parser: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1471 (line in Coconut source)
    """
    listParser :: (Value -> Parser a) -> Value -> Parser [a]
    """  #1474 (line in Coconut source)
    return _coconut_tail_call_of(withArray)(  #1475 (line in Coconut source)
        "[]",  #1476 (line in Coconut source)
        lambda xs: _sequence((parseIndexedJSON(parser, i, x) for i, x in enumerate(xs))),  #1477 (line in Coconut source)
        v)  #1478 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(listParser)  #1471 (line in Coconut source)


@_coconut_tco  #1485 (line in Coconut source)
def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #1485 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #1489 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #1490 (line in Coconut source)


# Instances for the prelude's own types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #1485 (line in Coconut source)


@_coconut_tco  #1496 (line in Coconut source)
def _parse_text(name: str, parser: _coconut.typing.Callable[[str], Maybe[T.Any]], text: str) -> Either:  #1496 (line in Coconut source)
    _coconut_case_match_to_6 = parser(text)  #1497 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1498 (line in Coconut source)
    if TYPE_CHECKING:  #1498 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1498 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #1498 (line in Coconut source)
        x = _coconut.unmatched  #1498 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1498 (line in Coconut source)
        _coconut_match_temp_170 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #1498 (line in Coconut source)
        if _coconut_match_temp_170 is not None:  #1498 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_170[0]  #1498 (line in Coconut source)
            _coconut_case_match_check_6 = True  #1498 (line in Coconut source)
    if _coconut_case_match_check_6:  #1498 (line in Coconut source)
        x = _coconut_match_set_name_x  #1498 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1498 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #1498 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1499 (line in Coconut source)
        if TYPE_CHECKING:  #1499 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1499 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1499 (line in Coconut source)
            _coconut_match_temp_171 = _coconut_match_fields(_coconut_case_match_to_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1499 (line in Coconut source)
            if _coconut_match_temp_171 is not None:  #1499 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1499 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1499 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"could not parse {name}: {text!r}")  #1499 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #1497 (line in Coconut source)
        if TYPE_CHECKING:  #1497 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1497 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1497 (line in Coconut source)
                _coconut.match_already_handled()  #1497 (line in Coconut source)
            else:  #1497 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #1497 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1497 (line in Coconut source)

    raise _coconut_MatchError('match parser(text):', _coconut_case_match_to_6)  #1497 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_text)  #1496 (line in Coconut source)


@_coconut_tco  #1502 (line in Coconut source)
def _parse_iso(tp: T.Any, text: str) -> Maybe[T.Any]:  #1502 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(iso8601ParseM(tp, text), nothing)  #1503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_iso)  #1502 (line in Coconut source)


@instance(Day, TimeOfDay, LocalTime, Month, CalendarDiffDays, CalendarDiffTime)  #1507 (line in Coconut source)
class _ISO8601JSON():  #1508 (line in Coconut source)
    """The types that are written in their ISO 8601 formats."""  #1509 (line in Coconut source)

    @_coconut_tco  #1511 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1511 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1511 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1513 (line in Coconut source)
        return String(iso8601Show(self))  #1513 (line in Coconut source)


    @classmethod  #1515 (line in Coconut source)
    @_coconut_tco  #1516 (line in Coconut source)
    def __parseJSONKey__(cls, text: str) -> Either:  #1516 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1516 (line in Coconut source)
            cls.__name__, _coconut_partial(_parse_iso, cls), text)  #1517 (line in Coconut source)


    @classmethod  #1520 (line in Coconut source)
    @_coconut_tco  #1521 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1521 (line in Coconut source)
        return _coconut_tail_call_of(withText)(  #1521 (line in Coconut source)
            cls.__name__, _coconut_partial(fromJSONKey, cls), v)  #1522 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1521 (line in Coconut source)

@_coconut_tco  #1526 (line in Coconut source)
def _parse_zoned(text: str) -> Maybe[ZonedTime]:  #1526 (line in Coconut source)
    """A time with an offset, which can be Z, and with a space for the T."""  #1527 (line in Coconut source)
    return _coconut_tail_call_of(_parse_iso)(ZonedTime, _re.sub("Z$", "+00:00", text.replace(" ", "T", 1)))  #1528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_zoned)  #1526 (line in Coconut source)


@instance(ZonedTime)  #1531 (line in Coconut source)
class _ZonedTimeJSON():  #1532 (line in Coconut source)
    @_coconut_tco  #1533 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1533 (line in Coconut source)
        return _coconut_tail_call_of((_re.sub))(r"\+00:00$", "Z", iso8601Show(self))  #1533 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1535 (line in Coconut source)
        return String(_ZonedTimeJSON.__toJSONKey__(self))  #1535 (line in Coconut source)


    @staticmethod  #1537 (line in Coconut source)
    @_coconut_tco  #1538 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1538 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1538 (line in Coconut source)
            "ZonedTime", _parse_zoned, text)  #1539 (line in Coconut source)


    @staticmethod  #1542 (line in Coconut source)
    @_coconut_tco  #1543 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1543 (line in Coconut source)
        return _coconut_tail_call_of(withText)(  #1543 (line in Coconut source)
            "ZonedTime", _coconut_partial(fromJSONKey, ZonedTime), v)  #1544 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1543 (line in Coconut source)

@instance(UTCTime)  #1548 (line in Coconut source)
class _UTCTimeJSON():  #1549 (line in Coconut source)
    @_coconut_tco  #1550 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1550 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1550 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1552 (line in Coconut source)
        return String(iso8601Show(self))  #1552 (line in Coconut source)


    @staticmethod  #1554 (line in Coconut source)
    @_coconut_tco  #1555 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1555 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("UTCTime", lambda s: (fmap)(zonedTimeToUTC, _parse_zoned(s)), text)  #1556 (line in Coconut source)


    @staticmethod  #1558 (line in Coconut source)
    @_coconut_tco  #1559 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1559 (line in Coconut source)
        return _coconut_tail_call_of(withText)("UTCTime", _coconut_partial(fromJSONKey, UTCTime), v)  #1559 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1559 (line in Coconut source)

def _number(x: _Fraction) -> Value:  #1562 (line in Coconut source)
    """The Number for x, or the nearest one to it if its digits never end."""  #1563 (line in Coconut source)
    return Number(  #1564 (line in Coconut source)
        x.numerator  #1565 (line in Coconut source)
        if x.denominator == 1  #1566 (line in Coconut source)
        else maybe(float(x), _simplest, _terminating(x)))  #1567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #1562 (line in Coconut source)


@instance(Scientific)  #1571 (line in Coconut source)
class _ScientificJSON():  #1572 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1573 (line in Coconut source)
        return str(self)  #1573 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1575 (line in Coconut source)
        return Number(_plainest(T.cast(Scientific, self)))  #1575 (line in Coconut source)


    @staticmethod  #1577 (line in Coconut source)
    @_coconut_tco  #1578 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1578 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1578 (line in Coconut source)
            "Scientific", _from_text, text)  #1579 (line in Coconut source)


    @staticmethod  #1582 (line in Coconut source)
    @_coconut_tco  #1583 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1583 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(  #1583 (line in Coconut source)
            "Scientific", _coconut_base_compose(_as_scientific, (Right, 0, False)), v)  #1584 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1583 (line in Coconut source)

@instance(DiffTime, NominalDiffTime)  #1588 (line in Coconut source)
class _DiffTimeJSON():  #1589 (line in Coconut source)
    """Lengths of time, as numbers of seconds."""  #1590 (line in Coconut source)

    @_coconut_tco  #1592 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1592 (line in Coconut source)
        return _coconut_tail_call_of(_number)(T.cast(DiffTime, self).seconds())  #1592 (line in Coconut source)


    @classmethod  #1594 (line in Coconut source)
    @_coconut_tco  #1595 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1595 (line in Coconut source)
        _coconut_where_to_diff_time_0: T.Any = (  #1597 (line in Coconut source)
            secondsToDiffTime  #1598 (line in Coconut source)
            if (issubclass)(cls, DiffTime)  #1599 (line in Coconut source)
            else secondsToNominalDiffTime)  #1600 (line in Coconut source)


        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, _coconut_where_to_diff_time_0), 0, False)), v)  #1596 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1597 (line in Coconut source)

deriveJSON(defaultOptions._replace(constructorTagModifier=((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))))(DayOfWeek)  #1604 (line in Coconut source)


@instance(Fixed)  #1607 (line in Coconut source)
class _FixedJSON():  #1608 (line in Coconut source)
    @_coconut_tco  #1609 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1609 (line in Coconut source)
        return _coconut_tail_call_of(_number)(_Fraction(T.cast(Fixed, self)))  #1609 (line in Coconut source)


    @classmethod  #1611 (line in Coconut source)
    @_coconut_tco  #1612 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1612 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(  #1612 (line in Coconut source)
            cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, cls), 0, False)), v)  #1613 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1612 (line in Coconut source)

@instance(_Fraction)  #1617 (line in Coconut source)
class _RatioJSON():  #1618 (line in Coconut source)
    @_coconut_tco  #1619 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1619 (line in Coconut source)
        return _coconut_tail_call_of(object)(  #1620 (line in Coconut source)
            numerator=T.cast(_Fraction, self).numerator,  #1621 (line in Coconut source)
            denominator=T.cast(_Fraction, self).denominator)  #1622 (line in Coconut source)


    @staticmethod  #1625 (line in Coconut source)
    @_coconut_tco  #1626 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1626 (line in Coconut source)
        return _coconut_tail_call_of(withObject("Rational", lambda o: (_both)(field(o, "numerator", int), field(o, "denominator", int)), v).__bind__)(  #1627 (line in Coconut source)
            _ratio)  #1628 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1627 (line in Coconut source)

if TYPE_CHECKING:  #1632 (line in Coconut source)
    @_coconut_tco  #1632 (line in Coconut source)
    def _ratio(parts: (_coconut.typing.Tuple[int, int])) -> Either:  #1632 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #1632 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #1632 (line in Coconut source)
                pass  #1632 (line in Coconut source)
            else:  #1632 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1632 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #1634 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2 and _coconut.bool():  #1634 (line in Coconut source)
            _coconut_case_item_29 = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #1634 (line in Coconut source)
            assert _coconut_case_item_29 == 0  #1634 (line in Coconut source)
            return Left("Ratio has zero denominator")  #1634 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #1635 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #1635 (line in Coconut source)
            n = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #1635 (line in Coconut source)
            d = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #1635 (line in Coconut source)
            return Right(_Fraction(n, d))  #1635 (line in Coconut source)


        raise _coconut.NotImplementedError  #1632 (line in Coconut source)
else:  #1632 (line in Coconut source)
    @_coconut_tco  #1632 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[int, int])', "return": 'Either'})  #1632 (line in Coconut source)
    def _ratio(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1632 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #1632 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1632 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1632 (line in Coconut source)
        if not _coconut_match_check_15:  #1634 (line in Coconut source)
            if not TYPE_CHECKING:  #1634 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #1634 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #1634 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1634 (line in Coconut source)
                    _coconut_match_temp_172 = _coconut_match_args[0]  #1634 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_172, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_172, _coconut.list) or _coconut.isinstance(_coconut_match_temp_172, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_172, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_172) == 2) and (_coconut_match_temp_172[1] == 0):  #1634 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1634 (line in Coconut source)
                            _coconut_match_check_15 = True  #1634 (line in Coconut source)
                if _coconut_match_check_15:  #1634 (line in Coconut source)
                    if _coconut_match_check_15 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_172, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_172, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_172, _coconut.str_like_types)):  #1634 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, 0))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1634 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("Ratio has zero denominator")  #1634 (line in Coconut source)

        if not _coconut_match_check_15:  #1635 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #1635 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1635 (line in Coconut source)
                    _coconut_match_temp_173 = _coconut_match_args[0]  #1635 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_173, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_173, _coconut.list) or _coconut.isinstance(_coconut_match_temp_173, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_173, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_173) == 2):  #1635 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_173[0]  #1635 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_173[1]  #1635 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1635 (line in Coconut source)
                            _coconut_match_check_15 = True  #1635 (line in Coconut source)
                if _coconut_match_check_15:  #1635 (line in Coconut source)
                    n = _coconut_match_set_name_n  #1635 (line in Coconut source)
                    d = _coconut_match_set_name_d  #1635 (line in Coconut source)
                    if _coconut_match_check_15 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_173, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_173, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_173, _coconut.str_like_types)):  #1635 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1635 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_Fraction(n, d))  #1635 (line in Coconut source)



        if _coconut_match_check_15 is False:  #1632 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ratio', _coconut_match_args, _coconut_match_kwargs)  #1632 (line in Coconut source)




@instance(NonEmpty)  #1638 (line in Coconut source)
class _NonEmptyJSON():  #1639 (line in Coconut source)
    @_coconut_tco  # type: ignore  #1640 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1640 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)([self.head, *self.tail])  # type: ignore  #1640 (line in Coconut source)


    @staticmethod  #1642 (line in Coconut source)
    @_coconut_tco  #1643 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1643 (line in Coconut source)
        return _coconut_tail_call_of(_parse(  #1643 (line in Coconut source)
            T.List[tp], v  #1644 (line in Coconut source)
            ).__bind__)(_nonempty)  #1645 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1643 (line in Coconut source)

if TYPE_CHECKING:  #1648 (line in Coconut source)
    @_coconut_tco  #1648 (line in Coconut source)
    def _nonempty(xs: T.List[T.Any]) -> Either:  #1648 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #1650 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) >= 1:  #1650 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #1650 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(xs)[1:]  #1650 (line in Coconut source)
            return Right(NonEmpty(x, _coconut_case_xs_0))  #1650 (line in Coconut source)
        return Left("parsing NonEmpty failed, unexpected empty list")  #1651 (line in Coconut source)


else:  #1648 (line in Coconut source)
    @_coconut_tco  #1648 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Either'})  #1648 (line in Coconut source)
    def _nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1648 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #1648 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1648 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1648 (line in Coconut source)
        if not _coconut_match_check_16:  #1650 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1650 (line in Coconut source)
                _coconut_match_temp_174 = _coconut_match_args[0]  #1650 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_174, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_174, _coconut.list) or _coconut.isinstance(_coconut_match_temp_174, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_174, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_174) >= 1):  #1650 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_174[0]  #1650 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut.list(_coconut_match_temp_174)[1:]  #1650 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_175  #1650 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1650 (line in Coconut source)
                        _coconut_match_check_16 = True  #1650 (line in Coconut source)
            if _coconut_match_check_16:  #1650 (line in Coconut source)
                x = _coconut_match_set_name_x  #1650 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1650 (line in Coconut source)
                if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_174, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_174, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_174, _coconut.str_like_types)):  #1650 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x] + xs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1650 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NonEmpty(x, xs))  #1650 (line in Coconut source)

        if not _coconut_match_check_16:  #1651 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1651 (line in Coconut source)
                if not _coconut_match_kwargs:  #1651 (line in Coconut source)
                    _coconut_match_check_16 = True  #1651 (line in Coconut source)
            if _coconut_match_check_16:  #1651 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing NonEmpty failed, unexpected empty list")  #1651 (line in Coconut source)



        if _coconut_match_check_16 is False:  #1648 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonempty', _coconut_match_args, _coconut_match_kwargs)  #1648 (line in Coconut source)




@instance(Seq)  #1654 (line in Coconut source)
class _SeqJSON():  #1655 (line in Coconut source)
    @_coconut_tco  #1656 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1656 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(T.cast(T.Any, self)))  #1656 (line in Coconut source)


    @staticmethod  #1658 (line in Coconut source)
    @_coconut_tco  #1659 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1659 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: Seq(*xs), _parse(T.List[tp], v))  #1660 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1659 (line in Coconut source)

@instance(Node)  #1664 (line in Coconut source)
class _TreeJSON():  #1665 (line in Coconut source)
    """A Tree, as [its label, [its subtrees]]."""  #1666 (line in Coconut source)

    @_coconut_tco  # type: ignore  #1668 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1668 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)((self.rootLabel, self.subForest))  # type: ignore  #1668 (line in Coconut source)


    @staticmethod  #1670 (line in Coconut source)
    @_coconut_tco  #1671 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1671 (line in Coconut source)
        if TYPE_CHECKING:  #1672 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1673 (line in Coconut source)
        else:  #1672 (line in Coconut source)
            @_coconut_tco  #1672 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1672 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1672 (line in Coconut source)
                if TYPE_CHECKING:  #1672 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut.unmatched  #1672 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut.unmatched  #1672 (line in Coconut source)
                    label = _coconut.unmatched  #1673 (line in Coconut source)
                    forest = _coconut.unmatched  #1673 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1672 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #1672 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1672 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1672 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1672 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1672 (line in Coconut source)
                _coconut_match_temp_176 = _coconut_match_args[0]  #1672 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_176, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_176, _coconut.list) or _coconut.isinstance(_coconut_match_temp_176, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_176, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_176) == 2)):  #1672 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1672 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_176[0]  #1672 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_match_temp_176[1]  #1672 (line in Coconut source)
                if _coconut_match_kwargs:  #1672 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1672 (line in Coconut source)
                label = _coconut_match_set_name_label  #1672 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #1672 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_176, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_176, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_176, _coconut.str_like_types)):  #1672 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((label, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1672 (line in Coconut source)
                return _coconut_tail_call_of(Node)(label, forest)  #1673 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #1672 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #1673 (line in Coconut source)
            _parse(T.Tuple[tp, T.List[Node[tp]]], v))  #1672 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1672 (line in Coconut source)

@instance(These_)  #1677 (line in Coconut source)
class _TheseJSON():  #1678 (line in Coconut source)
    """{"This": x}, {"That": y}, or both."""  #1679 (line in Coconut source)

    @_coconut_tco  #1681 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1681 (line in Coconut source)
        _coconut_case_match_to_7 = T.cast(These_[T.Any, T.Any], self)  #1682 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #1683 (line in Coconut source)
        if TYPE_CHECKING:  #1683 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1683 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #1683 (line in Coconut source)
            x = _coconut.unmatched  #1683 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This)):  #1683 (line in Coconut source)
            _coconut_match_temp_177 = _coconut_match_fields(_coconut_case_match_to_7, This, 'This', 1)  # type: _coconut_matched_fields  #1683 (line in Coconut source)
            if _coconut_match_temp_177 is not None:  #1683 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_177[0]  #1683 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1683 (line in Coconut source)
        if _coconut_case_match_check_7:  #1683 (line in Coconut source)
            x = _coconut_match_set_name_x  #1683 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1683 (line in Coconut source)
            return _coconut_tail_call_of(object)(This=x)  #1683 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1684 (line in Coconut source)
            if TYPE_CHECKING:  #1684 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1684 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #1684 (line in Coconut source)
                y = _coconut.unmatched  #1684 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That)):  #1684 (line in Coconut source)
                _coconut_match_temp_178 = _coconut_match_fields(_coconut_case_match_to_7, That, 'That', 1)  # type: _coconut_matched_fields  #1684 (line in Coconut source)
                if _coconut_match_temp_178 is not None:  #1684 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_178[0]  #1684 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1684 (line in Coconut source)
            if _coconut_case_match_check_7:  #1684 (line in Coconut source)
                y = _coconut_match_set_name_y  #1684 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1684 (line in Coconut source)
                return _coconut_tail_call_of(object)(That=y)  #1684 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1685 (line in Coconut source)
            if TYPE_CHECKING:  #1685 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1685 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #1685 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #1685 (line in Coconut source)
                x = _coconut.unmatched  #1685 (line in Coconut source)
                y = _coconut.unmatched  #1685 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These)):  #1685 (line in Coconut source)
                _coconut_match_temp_179 = _coconut_match_fields(_coconut_case_match_to_7, These, 'These', 2)  # type: _coconut_matched_fields  #1685 (line in Coconut source)
                if _coconut_match_temp_179 is not None:  #1685 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_179[0]  #1685 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_179[1]  #1685 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1685 (line in Coconut source)
            if _coconut_case_match_check_7:  #1685 (line in Coconut source)
                x = _coconut_match_set_name_x  #1685 (line in Coconut source)
                y = _coconut_match_set_name_y  #1685 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1685 (line in Coconut source)
                return _coconut_tail_call_of(object)(This=x, That=y)  #1685 (line in Coconut source)

        if _coconut_case_match_check_7 is False:  #1682 (line in Coconut source)
            if TYPE_CHECKING:  #1682 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1682 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(These, 2)[0] or These):  #1682 (line in Coconut source)
                    _coconut.match_already_handled()  #1682 (line in Coconut source)
                else:  #1682 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_7)  #1682 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_7)  #1682 (line in Coconut source)

        raise _coconut_MatchError('match T.cast(These_[T.Any, T.Any], self):', _coconut_case_match_to_7)  #1682 (line in Coconut source)


    @staticmethod  #1687 (line in Coconut source)
    @_coconut_tco  #1688 (line in Coconut source)
    def __parseJSON__(v: Value, a: T.Any=T.Any, b: T.Any=T.Any) -> Either:  #1688 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("These", _coconut_partial(_parse_these, a, b), v)  #1689 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1689 (line in Coconut source)

@_coconut_tco  #1692 (line in Coconut source)
def _parse_these(a: T.Any, b: T.Any, obj: T.Mapping[str, Value]) -> Either:  #1692 (line in Coconut source)
    _coconut_case_match_to_8 = (set(obj), field(obj, "This", a), field(obj, "That", b))  #1693 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #1694 (line in Coconut source)
    if not TYPE_CHECKING:  #1694 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_8) if (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0)) else -1  #1694 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #1694 (line in Coconut source)
        if TYPE_CHECKING:  #1694 (line in Coconut source)
            _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1694 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1694 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #1694 (line in Coconut source)
            x = _coconut.unmatched  #1694 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_8) == 3):  #1694 (line in Coconut source)
            _coconut_match_temp_180 = _coconut_case_match_to_8[0]  #1694 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1694 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_180, _coconut.abc.Set)) and (_coconut.len(_coconut_match_temp_180) == 1) and ("This" in _coconut_match_temp_180):  #1694 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1694 (line in Coconut source)
        if _coconut_case_match_check_8:  #1694 (line in Coconut source)
            x = _coconut_match_set_name_x  #1694 (line in Coconut source)
        if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1694 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", *()}, x, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1694 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #1694 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(This, x)  #1694 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1695 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #1695 (line in Coconut source)
            if TYPE_CHECKING:  #1695 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1695 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1695 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #1695 (line in Coconut source)
                y = _coconut.unmatched  #1695 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_8) == 3):  #1695 (line in Coconut source)
                _coconut_match_temp_181 = _coconut_case_match_to_8[0]  #1695 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1695 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_181, _coconut.abc.Set)) and (_coconut.len(_coconut_match_temp_181) == 1) and ("That" in _coconut_match_temp_181):  #1695 (line in Coconut source)
                    _coconut_case_match_check_8 = True  #1695 (line in Coconut source)
            if _coconut_case_match_check_8:  #1695 (line in Coconut source)
                y = _coconut_match_set_name_y  #1695 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1695 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"That", *()}, _, y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1695 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1695 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(That, y)  #1695 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1696 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #1696 (line in Coconut source)
            if TYPE_CHECKING:  #1696 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1696 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1696 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #1696 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #1696 (line in Coconut source)
                x = _coconut.unmatched  #1696 (line in Coconut source)
                y = _coconut.unmatched  #1696 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_8) == 3):  #1696 (line in Coconut source)
                _coconut_match_temp_182 = _coconut_case_match_to_8[0]  #1696 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1696 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1696 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_182, _coconut.abc.Set)) and (_coconut.len(_coconut_match_temp_182) == 2) and ("This" in _coconut_match_temp_182) and ("That" in _coconut_match_temp_182):  #1696 (line in Coconut source)
                    _coconut_case_match_check_8 = True  #1696 (line in Coconut source)
            if _coconut_case_match_check_8:  #1696 (line in Coconut source)
                x = _coconut_match_set_name_x  #1696 (line in Coconut source)
                y = _coconut_match_set_name_y  #1696 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1696 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1696 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1696 (line in Coconut source)
            if TYPE_CHECKING:  #1696 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1697 (line in Coconut source)
            else:  #1696 (line in Coconut source)
                @_coconut_tco  #1696 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1696 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1696 (line in Coconut source)
                    if TYPE_CHECKING:  #1696 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #1696 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #1696 (line in Coconut source)
                        x = _coconut.unmatched  #1696 (line in Coconut source)
                        y = _coconut.unmatched  #1696 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1697 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1696 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #1696 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1696 (line in Coconut source)
                    _coconut_match_temp_183 = _coconut_match_args[0]  #1696 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_183, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_183, _coconut.list) or _coconut.isinstance(_coconut_match_temp_183, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_183, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_183) == 2)):  #1696 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1696 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_183[0]  #1696 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_183[1]  #1696 (line in Coconut source)
                    if _coconut_match_kwargs:  #1696 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1696 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1696 (line in Coconut source)
                    y = _coconut_match_set_name_y  #1696 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_183, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_183, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_183, _coconut.str_like_types)):  #1696 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1696 (line in Coconut source)
                    return _coconut_tail_call_of(These)(x, y)  #1697 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(  #1696 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (_both)(x, y))  #1697 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing These failed, expected 'This' or 'That' or both")  #1699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_these)  #1692 (line in Coconut source)


def _parse_version(text: str) -> Maybe[Version]:  #1702 (line in Coconut source)
    return ((nothing if  #1711 (line in Coconut source)
        (__coconut_none_coalesce_4__ := next((  #1703 (line in Coconut source)
                Just(version)  #1705 (line in Coconut source)
                for version, rest in readP_to_S(parseVersion, text)  #1706 (line in Coconut source)
                if not rest),  #1707 (line in Coconut source)
            None)) is None else __coconut_none_coalesce_4__))  #1709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_version)  #1702 (line in Coconut source)


@instance(Version)  #1715 (line in Coconut source)
class _VersionJSON():  #1716 (line in Coconut source)
    @_coconut_tco  #1717 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1717 (line in Coconut source)
        return _coconut_tail_call_of(showVersion)(T.cast(Version, self))  #1717 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1719 (line in Coconut source)
        return String(showVersion(T.cast(Version, self)))  #1719 (line in Coconut source)


    @staticmethod  #1721 (line in Coconut source)
    @_coconut_tco  #1722 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1722 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1722 (line in Coconut source)
            "Version", _parse_version, text)  #1723 (line in Coconut source)


    @staticmethod  #1726 (line in Coconut source)
    @_coconut_tco  #1727 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1727 (line in Coconut source)
        return _coconut_tail_call_of(withText)("Version", _coconut_partial(fromJSONKey, Version), v)  #1727 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1727 (line in Coconut source)

__all__ = [  #1730 (line in Coconut source)
    "Value",  #1731 (line in Coconut source)
    "Object",  #1732 (line in Coconut source)
    "Array",  #1733 (line in Coconut source)
    "String",  #1734 (line in Coconut source)
    "Number",  #1735 (line in Coconut source)
    "Bool",  #1736 (line in Coconut source)
    "Null",  #1737 (line in Coconut source)
    "object",  #1738 (line in Coconut source)
    "pair",  #1739 (line in Coconut source)
    "emptyObject",  #1740 (line in Coconut source)
    "emptyArray",  #1741 (line in Coconut source)
    "toJSON",  #1742 (line in Coconut source)
    "encode",  #1743 (line in Coconut source)
    "encodePretty",  #1744 (line in Coconut source)
    "Result",  #1745 (line in Coconut source)
    "Error",  #1746 (line in Coconut source)
    "Success",  #1747 (line in Coconut source)
    "fromJSON",  #1748 (line in Coconut source)
    "parseJSON",  #1749 (line in Coconut source)
    "eitherDecode",  #1750 (line in Coconut source)
    "eitherDecodeStrict",  #1751 (line in Coconut source)
    "decode",  #1752 (line in Coconut source)
    "decodeStrict",  #1753 (line in Coconut source)
    "parseEither",  #1754 (line in Coconut source)
    "parseMaybe",  #1755 (line in Coconut source)
    "withObject",  #1756 (line in Coconut source)
    "withArray",  #1757 (line in Coconut source)
    "withText",  #1758 (line in Coconut source)
    "withScientific",  #1759 (line in Coconut source)
    "withBool",  #1760 (line in Coconut source)
    "field",  #1761 (line in Coconut source)
    "fieldMaybe", "_coconut_op_U2e_U21_U3d",  #1762 (line in Coconut source)
    "pairOmit",  #1764 (line in Coconut source)
    "explicitToField",  #1765 (line in Coconut source)
    "isEmptyArray",  #1766 (line in Coconut source)
    "SumEncoding",  #1767 (line in Coconut source)
    "TaggedObject",  #1768 (line in Coconut source)
    "UntaggedValue",  #1769 (line in Coconut source)
    "ObjectWithSingleField",  #1770 (line in Coconut source)
    "TwoElemArray",  #1771 (line in Coconut source)
    "defaultTaggedObject",  #1772 (line in Coconut source)
    "Options",  #1773 (line in Coconut source)
    "defaultOptions",  #1774 (line in Coconut source)
    "camelTo2",  #1775 (line in Coconut source)
    "omitField",  #1776 (line in Coconut source)
    "genericToJSON",  #1777 (line in Coconut source)
    "toJSONKey",  #1778 (line in Coconut source)
    "fromJSONKey",  #1779 (line in Coconut source)
    "genericParseJSON",  #1780 (line in Coconut source)
    "omittedField",  #1781 (line in Coconut source)
    "deriveJSON",  #1782 (line in Coconut source)
    "decodeStrictText",  #1783 (line in Coconut source)
    "eitherDecodeStrictText",  #1784 (line in Coconut source)
    "decode_",  #1785 (line in Coconut source)
    "eitherDecode_",  #1786 (line in Coconut source)
    "decodeStrict_",  #1787 (line in Coconut source)
    "eitherDecodeStrict_",  #1788 (line in Coconut source)
    "AesonException",  #1789 (line in Coconut source)
    "throwDecode",  #1790 (line in Coconut source)
    "throwDecodeStrict",  #1791 (line in Coconut source)
    "throwDecodeStrictText",  #1792 (line in Coconut source)
    "encodeFile",  #1793 (line in Coconut source)
    "decodeFileStrict",  #1794 (line in Coconut source)
    "eitherDecodeFileStrict",  #1795 (line in Coconut source)
    "decodeFileStrict_",  #1796 (line in Coconut source)
    "eitherDecodeFileStrict_",  #1797 (line in Coconut source)
    "withEmbeddedJSON",  #1798 (line in Coconut source)
    "typeMismatch",  #1799 (line in Coconut source)
    "unexpected",  #1800 (line in Coconut source)
    "parseFail",  #1801 (line in Coconut source)
    "modifyFailure",  #1802 (line in Coconut source)
    "prependFailure",  #1803 (line in Coconut source)
    "withPath", "_coconut_op_U3c_U3f_U3e",  #1804 (line in Coconut source)
    "explicitParseField",  #1806 (line in Coconut source)
    "explicitParseFieldMaybe",  #1807 (line in Coconut source)
    "explicitParseFieldMaybe_",  #1808 (line in Coconut source)
    "fieldMaybe_",  #1809 (line in Coconut source)
    "fieldOmit",  #1810 (line in Coconut source)
    "parseField",  #1811 (line in Coconut source)
    "parseFieldMaybe",  #1812 (line in Coconut source)
    "parseFieldMaybe_",  #1813 (line in Coconut source)
    "parseFieldOmit",  #1814 (line in Coconut source)
    "parseIndexedJSON",  #1815 (line in Coconut source)
    "listParser"]  #1816 (line in Coconut source)
