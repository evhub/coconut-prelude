#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1efc36c

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from prelude.util import _union_of as _variant_base  #72 (line in Coconut source)
from prelude.util import _union_variants as _cases  #72 (line in Coconut source)
from prelude.util import type_parts  #72 (line in Coconut source)
from prelude.util import field_types  #72 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #78 (line in Coconut source)
from prelude.Data.Aeson.Path import JSONPathElement  #79 (line in Coconut source)
from prelude.Data.Aeson.Path import _element_path  #79 (line in Coconut source)
from prelude.Data.Aeson.Path import _key_path  #79 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #80 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #81 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #82 (line in Coconut source)
from prelude.Data.Scientific import Generic  #82 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #82 (line in Coconut source)
from prelude.Data.Scientific import isInteger  #82 (line in Coconut source)
from prelude.Data.Scientific import _as_scientific  #82 (line in Coconut source)
from prelude.Data.Scientific import _from_text  #82 (line in Coconut source)
from prelude.Data.Scientific import _simplest  #82 (line in Coconut source)
from prelude.Data.Scientific import _terminating  #82 (line in Coconut source)
from prelude.Data.Sequence import Seq  #92 (line in Coconut source)
from prelude.Data.These import These_  #93 (line in Coconut source)
from prelude.Data.These import This  #93 (line in Coconut source)
from prelude.Data.These import That  #93 (line in Coconut source)
from prelude.Data.These import These  #93 (line in Coconut source)
from prelude.Data.Time import Day  #94 (line in Coconut source)
from prelude.Data.Time import DayOfWeek  #94 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #94 (line in Coconut source)
from prelude.Data.Time import LocalTime  #94 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #94 (line in Coconut source)
from prelude.Data.Time import UTCTime  #94 (line in Coconut source)
from prelude.Data.Time import DiffTime  #94 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #94 (line in Coconut source)
from prelude.Data.Time import CalendarDiffDays  #94 (line in Coconut source)
from prelude.Data.Time import CalendarDiffTime  #94 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #94 (line in Coconut source)
from prelude.Data.Time import secondsToDiffTime  #94 (line in Coconut source)
from prelude.Data.Time import secondsToNominalDiffTime  #94 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #109 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601Show  #110 (line in Coconut source)
from prelude.Data.Time.Format.ISO8601 import iso8601ParseM  #110 (line in Coconut source)
from prelude.Data.Tree import Node  #111 (line in Coconut source)
from prelude.Data.Version import Version  #112 (line in Coconut source)
from prelude.Data.Version import showVersion  #112 (line in Coconut source)
from prelude.Data.Version import parseVersion  #112 (line in Coconut source)
from prelude.Text.ParserCombinators.ReadP import readP_to_S  #113 (line in Coconut source)


# Values:


@deriving(Read)  #119 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Value'))  #120 (line in Coconut source)
class _coconut_union_Value(_coconut.union_base):  #120 (line in Coconut source)
    """
    data Value = Object Object | Array Array | String Text | Number Scientific | Bool Bool | Null
    -- an Object holds a frozendict, an Array a tuple, and a Number an int, a
    --  float, or (if a float would change or lose any of its digits) a Scientific
    """  #125 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    if TYPE_CHECKING:  #120 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Object], _coconut.typing.Type[Array], _coconut.typing.Type[String], _coconut.typing.Type[Number], _coconut.typing.Type[Bool], _coconut.typing.Type[Null]], ...]]'  #120 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Value]]'  #120 (line in Coconut source)
    else:  #120 (line in Coconut source)
        _coconut_union_variants = ('Object', 'Array', 'String', 'Number', 'Bool', 'Null')  #120 (line in Coconut source)

    @staticmethod  #138 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def __arbitrary__() -> T.Any:  #139 (line in Coconut source)
        """Any JSON value, whose parts share out its size."""  #140 (line in Coconut source)
        from prelude.Test.QuickCheck import sized  #141 (line in Coconut source)
        return _coconut_tail_call_of(sized)(_arbitrary_value)  #142 (line in Coconut source)


    def __shrink__(self: Value) -> _coconut.typing.Iterable[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #144 (line in Coconut source)
        from prelude.Test.QuickCheck import shrink  #145 (line in Coconut source)
        _coconut_case_match_to_0 = self  #146 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #147 (line in Coconut source)
            _coconut_match_set_name_items = _coconut.unmatched  #147 (line in Coconut source)
            items = _coconut.unmatched  #147 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Object):  #147 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Object, 'Object', 1)  #147 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #147 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_0[0]  #147 (line in Coconut source)
                _coconut_case_match_check_0 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_0:  #147 (line in Coconut source)
            items = _coconut_match_set_name_items  #147 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
            return (map)(  #147 (line in Coconut source)
                lambda xs: Object(frozendict(xs)),  #148 (line in Coconut source)
                shrink(T.Dict[str, Value], items))  #147 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #150 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut.unmatched  #150 (line in Coconut source)
                elems = _coconut.unmatched  #150 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Array):  #150 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, Array, 'Array', 1)  #150 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #150 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_1[0]  #150 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_case_match_check_0:  #150 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #150 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #150 (line in Coconut source)
                return (map)(_coconut_base_compose(tuple, (Array, 0, False)), shrink(T.List[Value], elems))  #150 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  #151 (line in Coconut source)
                text = _coconut.unmatched  #151 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, String):  #151 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, String, 'String', 1)  #151 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #151 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_2[0]  #151 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_case_match_check_0:  #151 (line in Coconut source)
                text = _coconut_match_set_name_text  #151 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
                return (map)(String, shrink(str, text))  #151 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #152 (line in Coconut source)
            if TYPE_CHECKING:  #152 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #152 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #152 (line in Coconut source)
                n = _coconut.unmatched  #152 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Number):  #152 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, Number, 'Number', 1)  #152 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #152 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3[0]  #152 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_case_match_check_0:  #152 (line in Coconut source)
                n = _coconut_match_set_name_n  #152 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
                return (map)(Number, shrink(type(n), n))  #152 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #153 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #153 (line in Coconut source)
                b = _coconut.unmatched  #153 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Bool):  #153 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, Bool, 'Bool', 1)  #153 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #153 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_4[0]  #153 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_case_match_check_0:  #153 (line in Coconut source)
                b = _coconut_match_set_name_b  #153 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #153 (line in Coconut source)
                return (map)(Bool, shrink(bool, b))  #153 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Null):  #154 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_0, Null, 'Null', 0)  #154 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #154 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
                return ()  #154 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Object) or _coconut.isinstance(_coconut_case_match_to_0, Array) or _coconut.isinstance(_coconut_case_match_to_0, String) or _coconut.isinstance(_coconut_case_match_to_0, Number) or _coconut.isinstance(_coconut_case_match_to_0, Bool) or _coconut.isinstance(_coconut_case_match_to_0, Null):  #146 (line in Coconut source)
                    _coconut.match_already_handled()  #146 (line in Coconut source)
                else:  #146 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #146 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #146 (line in Coconut source)

        raise _coconut_MatchError('match self:', _coconut_case_match_to_0)  #146 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #120 (line in Coconut source)
class Object(_coconut_union_Value, _coconut.NamedTuple("Object", [("items", 'T.Mapping[str, Value]')]), _coconut.union_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('items',)  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        items: T.Mapping[str, Value]  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (items,) = _coconut.data_field_getters(1)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #126 (line in Coconut source)

class Array(_coconut_union_Value, _coconut.NamedTuple("Array", [("elems", 'T.Tuple[Value, ...]')]), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('elems',)  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        elems: T.Tuple[Value, ...]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elems,) = _coconut.data_field_getters(1)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)

    @_coconut_tco  #129 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #129 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_forward_compose(showsPrec(11, list(self.elems)), showString("Array ")))  #130 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elems',))  #130 (line in Coconut source)

class String(_coconut_union_Value, _coconut.NamedTuple("String", [("text", 'str')]), _coconut.union_variant):  #132 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('text',)  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        text: str  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #132 (line in Coconut source)
class Number(_coconut_union_Value, _coconut.NamedTuple("Number", [("n", '_coconut.typing.Union[int, float, Scientific]')]), _coconut.union_variant):  #133 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('n',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        n: _coconut.typing.Union[int, float, Scientific]  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #133 (line in Coconut source)
class Bool(_coconut_union_Value, _coconut.NamedTuple("Bool", [("b", 'bool')]), _coconut.union_variant):  #134 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('b',)  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        b: bool  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (b,) = _coconut.data_field_getters(1)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('b',))  #134 (line in Coconut source)
class Null(_coconut_union_Value, _coconut.collections.namedtuple("Null", ()), _coconut.union_variant):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ()  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    Value: _coconut.typing.TypeAlias = Object | Array | String | Number | Bool | Null  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    _coconut_union_Value.__union_variants__ = (Object, Array, String, Number, Bool, Null)  #120 (line in Coconut source)
    _coconut_union_Value.__union__ = _coconut_union_Value  #120 (line in Coconut source)
    Value = _coconut_union_Value  #120 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def _arbitrary_value(size: int) -> T.Any:  #157 (line in Coconut source)
    from prelude.Test.QuickCheck import arbitrary  #158 (line in Coconut source)
    from prelude.Test.QuickCheck import elements  #158 (line in Coconut source)
    from prelude.Test.QuickCheck import listOf  #158 (line in Coconut source)
    from prelude.Test.QuickCheck import oneof  #158 (line in Coconut source)
    from prelude.Test.QuickCheck import resize  #158 (line in Coconut source)
    texts = arbitrary(str)  #159 (line in Coconut source)
    parts = resize(size // 4, arbitrary(Value))  #160 (line in Coconut source)
    leaves = [  #161 (line in Coconut source)
        elements([Null(), Bool(True), Bool(False)]),  #162 (line in Coconut source)
        (fmap)(String, texts),  #163 (line in Coconut source)
        (fmap)(Number, arbitrary(int)),  #164 (line in Coconut source)
        (fmap)(_coconut_base_compose(_plainest, (Number, 0, False)), arbitrary(Scientific))]  #165 (line in Coconut source)
    return _coconut_tail_call_of(oneof)(leaves if size < 2 else leaves + [  #167 (line in Coconut source)
        (fmap)(_coconut_base_compose(tuple, (Array, 0, False)), listOf(parts)),  #168 (line in Coconut source)
        (fmap)(_coconut_base_compose(frozendict, (Object, 0, False)), listOf(liftA2((_coconut_comma_op), texts, parts)))])  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arbitrary_value)  #157 (line in Coconut source)


def _value_type_name(v: T.Any) -> str:  #173 (line in Coconut source)
    return (type(v).__name__ if (isinstance)(v, Value) else "a non-Value")  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value_type_name)  #173 (line in Coconut source)


def object(pairs: T.Any=(), **kwargs: T.Any) -> Value:  #178 (line in Coconut source)
    """
    object :: [Pair] -> Value
    -- from (key, value) pairs (from pair), a mapping, or keyword arguments;
    --  the values are converted with toJSON
    """  #183 (line in Coconut source)
    _coconut_where_items_0 = list(pairs.items() if (isinstance)(pairs, _abc.Mapping) else pairs) + list(  #185 (line in Coconut source)
        kwargs.items())  #186 (line in Coconut source)


    return Object(_coconut_frozendict({str(k): toJSON(v) for k, v in _coconut_where_items_0}))  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(object)  #178 (line in Coconut source)


def pair(key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #190 (line in Coconut source)
    """
    (.=) :: ToJSON v => Key -> v -> Pair
    """  #193 (line in Coconut source)
    return (key, toJSON(value))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #190 (line in Coconut source)


def pairOmit(key: str, value: T.Any) -> T.List[(_coconut.typing.Tuple[str, Value])]:  #197 (line in Coconut source)
    """
    (.?=) :: ToJSON v => Key -> v -> [Pair]
    -- no pairs at all if value is Nothing (or None), otherwise one:
    --  object([pair("a", 1), *pairOmit("b", b)])
    """  #202 (line in Coconut source)
    return [] if omitField(value) else [pair(key, value),]  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairOmit)  #197 (line in Coconut source)


def explicitToField(encoder: _coconut.typing.Callable[[T.Any], Value], key: str, value: T.Any) -> (_coconut.typing.Tuple[str, Value]):  #206 (line in Coconut source)
    """
    explicitToField :: (v -> Value) -> Key -> v -> Pair
    """  #209 (line in Coconut source)
    return (key, encoder(value))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitToField)  #206 (line in Coconut source)


emptyObject: Value = Object(_coconut_frozendict())  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)
emptyArray: Value = Array(())  #214 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)


def isEmptyArray(v: Value) -> bool:  #217 (line in Coconut source)
    """
    isEmptyArray :: Value -> Bool
    """  #220 (line in Coconut source)
    return v == emptyArray  #221 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyArray)  #217 (line in Coconut source)


class _coconut_union_SumEncoding(_coconut.union_base):  #227 (line in Coconut source)
    """
    data SumEncoding
        = TaggedObject {tagFieldName :: String, contentsFieldName :: String}
        | UntaggedValue | ObjectWithSingleField | TwoElemArray
    -- how to write which variant of a union a value is: in a field beside
    --  the variant's own, not at all, as {name: fields}, or as [name, fields]
    --  (the fields of a data type always have names, so contentsFieldName
    --  goes unused)
    """  #236 (line in Coconut source)
    __slots__ = ()  #227 (line in Coconut source)
    if TYPE_CHECKING:  #227 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TaggedObject], _coconut.typing.Type[UntaggedValue], _coconut.typing.Type[ObjectWithSingleField], _coconut.typing.Type[TwoElemArray]], ...]]'  #227 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SumEncoding]]'  #227 (line in Coconut source)
    else:  #227 (line in Coconut source)
        _coconut_union_variants = ('TaggedObject', 'UntaggedValue', 'ObjectWithSingleField', 'TwoElemArray')  #227 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SumEncoding = _coconut.class_named(_coconut_py_str('SumEncoding'))(_coconut_union_SumEncoding)  #227 (line in Coconut source)
class TaggedObject(_coconut_union_SumEncoding, _coconut.NamedTuple("TaggedObject", [("tagFieldName", 'str'), ("contentsFieldName", 'str')]), _coconut.union_variant):  #237 (line in Coconut source)
    __slots__ = ()  #237 (line in Coconut source)
    _coconut_is_data = True  #237 (line in Coconut source)
    __match_args__ = ('tagFieldName', 'contentsFieldName')  #237 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #237 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #237 (line in Coconut source)
    def __eq__(self, other):  #237 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #237 (line in Coconut source)
    def __hash__(self):  #237 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        tagFieldName: str  #237 (line in Coconut source)
        contentsFieldName: str  #237 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #237 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #237 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #237 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #237 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #237 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tagFieldName, contentsFieldName,) = _coconut.data_field_getters(2)  #237 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #237 (line in Coconut source)
    def __new__(cls, tagFieldName: str="tag", contentsFieldName: str="contents"):  #237 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tagFieldName, contentsFieldName))  #237 (line in Coconut source)
    if not TYPE_CHECKING:  #237 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #237 (line in Coconut source)
        _field_defaults = {"tagFieldName": __new__.__defaults__[0], "contentsFieldName": __new__.__defaults__[1]}  #237 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tagFieldName', 'contentsFieldName'))  #237 (line in Coconut source)
class UntaggedValue(_coconut_union_SumEncoding, _coconut.collections.namedtuple("UntaggedValue", ()), _coconut.union_variant):  #238 (line in Coconut source)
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

class ObjectWithSingleField(_coconut_union_SumEncoding, _coconut.collections.namedtuple("ObjectWithSingleField", ()), _coconut.union_variant):  #239 (line in Coconut source)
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

class TwoElemArray(_coconut_union_SumEncoding, _coconut.collections.namedtuple("TwoElemArray", ()), _coconut.union_variant):  #240 (line in Coconut source)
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



#: defaultTaggedObject :: SumEncoding
if TYPE_CHECKING:  #227 (line in Coconut source)
    SumEncoding: _coconut.typing.TypeAlias = TaggedObject | UntaggedValue | ObjectWithSingleField | TwoElemArray  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    _coconut_union_SumEncoding.__union_variants__ = (TaggedObject, UntaggedValue, ObjectWithSingleField, TwoElemArray)  #227 (line in Coconut source)
    _coconut_union_SumEncoding.__union__ = _coconut_union_SumEncoding  #227 (line in Coconut source)
    SumEncoding = _coconut_union_SumEncoding  #227 (line in Coconut source)

defaultTaggedObject: SumEncoding = TaggedObject("tag", "contents")  #244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)


class Options(_coconut.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]'), ("constructorTagModifier", '_coconut.typing.Callable[[str], str]'), ("allNullaryToStringTag", 'bool'), ("omitNothingFields", 'bool'), ("allowOmittedFields", 'bool'), ("sumEncoding", 'SumEncoding'), ("unwrapUnaryRecords", 'bool'), ("tagSingleConstructors", 'bool'), ("rejectUnknownFields", 'bool')])):  #247 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String, ...}
    -- how a data type converts to and from JSON, with aeson's fields:
    --  change defaultOptions with _replace
    """  #262 (line in Coconut source)


    #: defaultOptions :: Options
    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields')  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #247 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]  #247 (line in Coconut source)
        allNullaryToStringTag: bool  #247 (line in Coconut source)
        omitNothingFields: bool  #247 (line in Coconut source)
        allowOmittedFields: bool  #247 (line in Coconut source)
        sumEncoding: SumEncoding  #247 (line in Coconut source)
        unwrapUnaryRecords: bool  #247 (line in Coconut source)
        tagSingleConstructors: bool  #247 (line in Coconut source)
        rejectUnknownFields: bool  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields,) = _coconut.data_field_getters(9)  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)
    def __new__(cls,  #247 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident,  #248 (line in Coconut source)
        constructorTagModifier: _coconut.typing.Callable[[str], str]=ident,  #249 (line in Coconut source)
        allNullaryToStringTag: bool=True,  #250 (line in Coconut source)
        omitNothingFields: bool=False,  #251 (line in Coconut source)
        allowOmittedFields: bool=True,  #252 (line in Coconut source)
        sumEncoding: SumEncoding=defaultTaggedObject,  #253 (line in Coconut source)
        unwrapUnaryRecords: bool=False,  #254 (line in Coconut source)
        tagSingleConstructors: bool=False,  #255 (line in Coconut source)
        rejectUnknownFields: bool=False):  #256 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier, constructorTagModifier, allNullaryToStringTag, omitNothingFields, allowOmittedFields, sumEncoding, unwrapUnaryRecords, tagSingleConstructors, rejectUnknownFields))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8]}  #247 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0], "constructorTagModifier": __new__.__defaults__[1], "allNullaryToStringTag": __new__.__defaults__[2], "omitNothingFields": __new__.__defaults__[3], "allowOmittedFields": __new__.__defaults__[4], "sumEncoding": __new__.__defaults__[5], "unwrapUnaryRecords": __new__.__defaults__[6], "tagSingleConstructors": __new__.__defaults__[7], "rejectUnknownFields": __new__.__defaults__[8]}  #247 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier', 'constructorTagModifier', 'allNullaryToStringTag', 'omitNothingFields', 'allowOmittedFields', 'sumEncoding', 'unwrapUnaryRecords', 'tagSingleConstructors', 'rejectUnknownFields'))  #247 (line in Coconut source)

defaultOptions = Options()  #266 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def camelTo2(sep: str, name: str) -> str:  #269 (line in Coconut source)
    """
    camelTo2 :: Char -> String -> String
    -- camelTo2("_", "CamelAPICase") == "camel_api_case"
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(((_re.sub)(r"([a-z0-9])([A-Z])", fr"\1{sep}\2",  #274 (line in Coconut source)
        (_re.sub)(r"([^\W_])([A-Z][a-z])", fr"\1{sep}\2", name)))  #276 (line in Coconut source)
        .lower)()  #278 (line in Coconut source)


# Encoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(camelTo2)  #269 (line in Coconut source)


def _all_nullary(base: T.Any) -> bool:  #285 (line in Coconut source)
    return all((not c._fields for c in _cases(base)))  # type: ignore  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_nullary)  #285 (line in Coconut source)


if TYPE_CHECKING:  #289 (line in Coconut source)
    @_coconut_tco  #289 (line in Coconut source)
    def toJSON(x: T.Any) -> Value:  #289 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #289 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #294 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #294 (line in Coconut source)
            _coconut_case_x_0 = x  #294 (line in Coconut source)
            return _coconut_case_x_0  #294 (line in Coconut source)
        _coconut_case_x_1 = x  #295 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__toJSON__"):  #295 (line in Coconut source)
            return toJSON(method(_coconut_case_x_1, "__toJSON__")())  #295 (line in Coconut source)
        if x is None:  #296 (line in Coconut source)
            return Null()  #296 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #297 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #297 (line in Coconut source)
            return Bool(_coconut_case_x_2)  #297 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #298 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_3, float) and _math.isnan(_coconut_case_x_3):  #298 (line in Coconut source)
            return Null()  #298 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #299 (line in Coconut source)
        if (_coconut.isinstance)(_coconut_case_x_4, float) and _math.isinf(_coconut_case_x_4):  #301 (line in Coconut source)
            return String("+inf" if _coconut_case_x_4 > 0 else "-inf")  #302 (line in Coconut source)
        _coconut_case_item_0 = x  #303 (line in Coconut source)
        if _coconut.bool():  #303 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #303 (line in Coconut source)
            return Number(_coconut_case_x_5)  #303 (line in Coconut source)
        if _coconut.isinstance(x, str):  #304 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #304 (line in Coconut source)
            return String(_coconut_case_x_6)  #304 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #305 (line in Coconut source)
            y = _coconut_sentinel  #305 (line in Coconut source)
            return toJSON(y)  #305 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #306 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #306 (line in Coconut source)
            return Null()  #306 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #307 (line in Coconut source)
            l = _coconut_sentinel  #307 (line in Coconut source)
            return Object(_coconut_frozendict({"Left": toJSON(l)}))  #307 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #308 (line in Coconut source)
            r = _coconut_sentinel  #308 (line in Coconut source)
            return Object(_coconut_frozendict({"Right": toJSON(r)}))  #308 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #309 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #309 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #309 (line in Coconut source)
            return toJSON(_coconut_case_x_7.unwrap())  #309 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #310 (line in Coconut source)
        if (hasattr)(_coconut_case_x_8, "_fields"):  #310 (line in Coconut source)
            return genericToJSON(defaultOptions, _coconut_case_x_8)  #310 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #311 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #311 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #311 (line in Coconut source)
            return _mapping_to_json(_coconut_case_x_9)  #311 (line in Coconut source)
        _coconut_case_item_1 = x  #312 (line in Coconut source)
        if _coconut.bool():  #312 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #312 (line in Coconut source)
            return Array(  #312 (line in Coconut source)
                tuple(map(toJSON, _sorted_if_possible(_coconut_case_x_10))))  #313 (line in Coconut source)
        _coconut_case_item_2 = x  #315 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #315 (line in Coconut source)
        if _coconut.bool():  #317 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #315 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_4)  #317 (line in Coconut source)
            if not (_coconut.isinstance)(_coconut_case_x_11, (bytes, bytearray)):  #317 (line in Coconut source)
                return Array(tuple(map(toJSON, _coconut_case_x_11)))  #318 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  #319 (line in Coconut source)
        raise TypeError(f"no ToJSON instance for {type(_coconut_case_x_12).__name__}")  #320 (line in Coconut source)


else:  #289 (line in Coconut source)
    @_coconut_tco  #289 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #289 (line in Coconut source)
    def toJSON(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #289 (line in Coconut source)
        """
    toJSON :: ToJSON a => a -> Value
    """  #289 (line in Coconut source)
        while True:  #289 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #289 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #289 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #289 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #289 (line in Coconut source)
            if not _coconut_match_check_0:  #294 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #294 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, Value):  #294 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_0 = True  #294 (line in Coconut source)
                if _coconut_match_check_0:  #294 (line in Coconut source)
                    x = _coconut_match_set_name_x  #294 (line in Coconut source)

                    return x  #294 (line in Coconut source)

            if not _coconut_match_check_0:  #295 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #295 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #295 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #295 (line in Coconut source)
                    if not _coconut_match_kwargs:  #295 (line in Coconut source)
                        _coconut_match_check_0 = True  #295 (line in Coconut source)
                if _coconut_match_check_0:  #295 (line in Coconut source)
                    x = _coconut_match_set_name_x  #295 (line in Coconut source)
                    if (defines)(x, "__toJSON__"):  #295 (line in Coconut source)

                        try:  #295 (line in Coconut source)
                            _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #295 (line in Coconut source)
                        except _coconut.NameError:  #295 (line in Coconut source)
                            _coconut_tre_check_0 = False  #295 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #295 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (method(x, "__toJSON__")(),), {}  #295 (line in Coconut source)
                            continue  #295 (line in Coconut source)
                        else:  #295 (line in Coconut source)
                            return _coconut_tail_call_of(toJSON)(method(x, "__toJSON__")())  #295 (line in Coconut source)

                    else:  #295 (line in Coconut source)
                        _coconut_match_check_0 = False  #295 (line in Coconut source)

            if not _coconut_match_check_0:  #296 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #296 (line in Coconut source)
                if _coconut_match_args_len == 1:  #296 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #296 (line in Coconut source)
                        if not _coconut_match_kwargs:  #296 (line in Coconut source)
                            _coconut_match_check_0 = True  #296 (line in Coconut source)
                if _coconut_match_check_0:  #296 (line in Coconut source)

                    return Null()  #296 (line in Coconut source)

            if not _coconut_match_check_0:  #297 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #297 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #297 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_8, bool):  #297 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_0 = True  #297 (line in Coconut source)
                if _coconut_match_check_0:  #297 (line in Coconut source)
                    x = _coconut_match_set_name_x  #297 (line in Coconut source)

                    return Bool(x)  #297 (line in Coconut source)

            if not _coconut_match_check_0:  #298 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #298 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #298 (line in Coconut source)
                    if not _coconut_match_kwargs:  #298 (line in Coconut source)
                        _coconut_match_check_0 = True  #298 (line in Coconut source)
                if _coconut_match_check_0:  #298 (line in Coconut source)
                    x = _coconut_match_set_name_x  #298 (line in Coconut source)
                    if (_coconut.isinstance)(x, float) and _math.isnan(x):  #298 (line in Coconut source)

                        return Null()  #298 (line in Coconut source)
                    else:  #298 (line in Coconut source)
                        _coconut_match_check_0 = False  #298 (line in Coconut source)

            if not _coconut_match_check_0:  #299 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #299 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #299 (line in Coconut source)
                    if not _coconut_match_kwargs:  #299 (line in Coconut source)
                        _coconut_match_check_0 = True  #299 (line in Coconut source)
                if _coconut_match_check_0:  #299 (line in Coconut source)
                    x = _coconut_match_set_name_x  #299 (line in Coconut source)
                    if (_coconut.isinstance)(x, float) and _math.isinf(x):  #301 (line in Coconut source)

                        return String("+inf" if x > 0 else "-inf")  #302 (line in Coconut source)
                    else:  #301 (line in Coconut source)
                        _coconut_match_check_0 = False  #299 (line in Coconut source)

            if not _coconut_match_check_0:  #303 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #303 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_11, (int, float)):  #303 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #303 (line in Coconut source)
                        if not _coconut_match_kwargs:  #303 (line in Coconut source)
                            _coconut_match_check_0 = True  #303 (line in Coconut source)
                if _coconut_match_check_0:  #303 (line in Coconut source)
                    x = _coconut_match_set_name_x  #303 (line in Coconut source)

                    return Number(x)  #303 (line in Coconut source)

            if not _coconut_match_check_0:  #304 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #304 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #304 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #304 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_12, str):  #304 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #304 (line in Coconut source)
                            _coconut_match_check_0 = True  #304 (line in Coconut source)
                if _coconut_match_check_0:  #304 (line in Coconut source)
                    x = _coconut_match_set_name_x  #304 (line in Coconut source)

                    return String(x)  #304 (line in Coconut source)

            if not _coconut_match_check_0:  #305 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #305 (line in Coconut source)
                if _coconut_match_args_len == 1:  #305 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #305 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #305 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #305 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_14[0]  #305 (line in Coconut source)
                            if not _coconut_match_kwargs:  #305 (line in Coconut source)
                                _coconut_match_check_0 = True  #305 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #305 (line in Coconut source)
                            _coconut_match_check_0 = None  #305 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_13, Just, 'Just', 1, ())  #305 (line in Coconut source)
                if _coconut_match_check_0:  #305 (line in Coconut source)
                    y = _coconut_match_set_name_y  #305 (line in Coconut source)

                    try:  #305 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #305 (line in Coconut source)
                    except _coconut.NameError:  #305 (line in Coconut source)
                        _coconut_tre_check_0 = False  #305 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #305 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (y,), {}  #305 (line in Coconut source)
                        continue  #305 (line in Coconut source)
                    else:  #305 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(y)  #305 (line in Coconut source)


            if not _coconut_match_check_0:  #306 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
                if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #306 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #306 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #306 (line in Coconut source)
                            if not _coconut_match_kwargs:  #306 (line in Coconut source)
                                _coconut_match_check_0 = True  #306 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #306 (line in Coconut source)
                            _coconut_match_check_0 = None  #306 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, Nothing, 'Nothing', 0, ())  #306 (line in Coconut source)
                if _coconut_match_check_0:  #306 (line in Coconut source)

                    return Null()  #306 (line in Coconut source)

            if not _coconut_match_check_0:  #307 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #307 (line in Coconut source)
                if _coconut_match_args_len == 1:  #307 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #307 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #307 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #307 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_18[0]  #307 (line in Coconut source)
                            if not _coconut_match_kwargs:  #307 (line in Coconut source)
                                _coconut_match_check_0 = True  #307 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #307 (line in Coconut source)
                            _coconut_match_check_0 = None  #307 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_17, Left, 'Left', 1, ())  #307 (line in Coconut source)
                if _coconut_match_check_0:  #307 (line in Coconut source)
                    l = _coconut_match_set_name_l  #307 (line in Coconut source)

                    return Object(_coconut_frozendict({"Left": toJSON(l)}))  #307 (line in Coconut source)

            if not _coconut_match_check_0:  #308 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #308 (line in Coconut source)
                if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #308 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #308 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Right, 'Right', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #308 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_20[0]  #308 (line in Coconut source)
                            if not _coconut_match_kwargs:  #308 (line in Coconut source)
                                _coconut_match_check_0 = True  #308 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #308 (line in Coconut source)
                            _coconut_match_check_0 = None  #308 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_19, Right, 'Right', 1, ())  #308 (line in Coconut source)
                if _coconut_match_check_0:  #308 (line in Coconut source)
                    r = _coconut_match_set_name_r  #308 (line in Coconut source)

                    return Object(_coconut_frozendict({"Right": toJSON(r)}))  #308 (line in Coconut source)

            if not _coconut_match_check_0:  #309 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #309 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_21, Wrapper):  #309 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_0 = True  #309 (line in Coconut source)
                if _coconut_match_check_0:  #309 (line in Coconut source)
                    x = _coconut_match_set_name_x  #309 (line in Coconut source)

                    try:  #309 (line in Coconut source)
                        _coconut_tre_check_0 = toJSON is _coconut_recursive_func_0  #309 (line in Coconut source)
                    except _coconut.NameError:  #309 (line in Coconut source)
                        _coconut_tre_check_0 = False  #309 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #309 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x.unwrap(),), {}  #309 (line in Coconut source)
                        continue  #309 (line in Coconut source)
                    else:  #309 (line in Coconut source)
                        return _coconut_tail_call_of(toJSON)(x.unwrap())  #309 (line in Coconut source)


            if not _coconut_match_check_0:  #310 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #310 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #310 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #310 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_22  #310 (line in Coconut source)
                    if not _coconut_match_kwargs:  #310 (line in Coconut source)
                        _coconut_match_check_0 = True  #310 (line in Coconut source)
                if _coconut_match_check_0:  #310 (line in Coconut source)
                    x = _coconut_match_set_name_x  #310 (line in Coconut source)
                    if (hasattr)(x, "_fields"):  #310 (line in Coconut source)

                        return _coconut_tail_call_of(genericToJSON)(defaultOptions, x)  #310 (line in Coconut source)
                    else:  #310 (line in Coconut source)
                        _coconut_match_check_0 = False  #310 (line in Coconut source)

            if not _coconut_match_check_0:  #311 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #311 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #311 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_23, _abc.Mapping):  #311 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_0 = True  #311 (line in Coconut source)
                if _coconut_match_check_0:  #311 (line in Coconut source)
                    x = _coconut_match_set_name_x  #311 (line in Coconut source)

                    return _coconut_tail_call_of(_mapping_to_json)(x)  #311 (line in Coconut source)

            if not _coconut_match_check_0:  #312 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #312 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #312 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #312 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_24, (frozenset, set)):  #312 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_0 = True  #312 (line in Coconut source)
                if _coconut_match_check_0:  #312 (line in Coconut source)
                    x = _coconut_match_set_name_x  #312 (line in Coconut source)

                    return Array(  #312 (line in Coconut source)
                        tuple(map(toJSON, _sorted_if_possible(x))))  #313 (line in Coconut source)

            if not _coconut_match_check_0:  #315 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #315 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #315 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #315 (line in Coconut source)
                    if (isinstance)(  #315 (line in Coconut source)
                        _coconut_match_temp_25, _abc.Iterable):  #316 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_0 = True  #315 (line in Coconut source)
                if _coconut_match_check_0:  #315 (line in Coconut source)
                    x = _coconut_match_set_name_x  #315 (line in Coconut source)
                    if not (_coconut.isinstance)(x, (bytes, bytearray)):  #317 (line in Coconut source)

                        return Array(tuple(map(toJSON, x)))  #318 (line in Coconut source)
                    else:  #317 (line in Coconut source)
                        _coconut_match_check_0 = False  #315 (line in Coconut source)

            if not _coconut_match_check_0:  #319 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #319 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #319 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #319 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_26  #319 (line in Coconut source)
                    if not _coconut_match_kwargs:  #319 (line in Coconut source)
                        _coconut_match_check_0 = True  #319 (line in Coconut source)
                if _coconut_match_check_0:  #319 (line in Coconut source)
                    x = _coconut_match_set_name_x  #319 (line in Coconut source)

                    raise TypeError(f"no ToJSON instance for {type(x).__name__}")  #320 (line in Coconut source)



            if not _coconut_match_check_0:  #289 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSON', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #289 (line in Coconut source)
            return None  #289 (line in Coconut source)

    _coconut_recursive_func_0 = toJSON  #289 (line in Coconut source)



def omitField(x: T.Any) -> bool:  #323 (line in Coconut source)
    """
    omitField :: ToJSON a => a -> Bool
    -- whether omitNothingFields and pairOmit leave x out
    """  #327 (line in Coconut source)
    return x is None or (isinstance)(x, Nothing)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omitField)  #323 (line in Coconut source)


def _sorted_if_possible(xs: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #331 (line in Coconut source)
    return (sorted(xs)  #332 (line in Coconut source)
        if all(((isinstance)(x, (int, float, str, Scientific)) for x in xs))  #333 (line in Coconut source)
        else list(xs))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_if_possible)  #331 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def genericToJSON(opts: Options, x: T.Any) -> Value:  #338 (line in Coconut source)
    """
    genericToJSON :: (Generic a, GToJSON (Rep a)) => Options -> a -> Value
    -- the Value for a data type (or a variant of a union), as opts say
    """  #342 (line in Coconut source)
    _coconut_where_base_0 = _variant_base(type(x))  #348 (line in Coconut source)
    _coconut_where_name_0 = opts.constructorTagModifier(type(x).__name__)  #349 (line in Coconut source)


    if _coconut_where_base_0 is not None or opts.tagSingleConstructors:  #345 (line in Coconut source)
        return _coconut_tail_call_of(_encode_variant)(opts, _coconut_where_name_0, x)  #344 (line in Coconut source)
    return _coconut_tail_call_of(_encode_fields)(opts, x)  #346 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToJSON)  #338 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _encode_fields(opts: Options, x: T.Any) -> Value:  #352 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(x._fields) == 1 and _variant_base(type(x)) is None:  #354 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(getattr(x, x._fields[0]))  #353 (line in Coconut source)
    return Object(  #355 (line in Coconut source)
                _coconut_frozendict({opts.fieldLabelModifier(name): toJSON(getattr(x, name)) for name in x._fields  #357 (line in Coconut source)
                if not (opts.omitNothingFields and omitField(getattr(x, name)))}))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_fields)  #352 (line in Coconut source)


def _encode_variant(opts: Options, name: str, x: T.Any) -> Value:  #364 (line in Coconut source)
    if (  #365 (line in Coconut source)
        opts.allNullaryToStringTag  #366 (line in Coconut source)
        and _all_nullary((type(x) if (__coconut_none_coalesce_0__ := _variant_base(type(x))) is None else __coconut_none_coalesce_0__))  #367 (line in Coconut source)
        and not x._fields):  #368 (line in Coconut source)
        return String(name)  #370 (line in Coconut source)
    fields = _encode_fields(opts, x)  #371 (line in Coconut source)
    _coconut_case_match_to_1 = opts.sumEncoding  #372 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #373 (line in Coconut source)
    if TYPE_CHECKING:  #373 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #373 (line in Coconut source)
        _coconut_match_set_name_tag = _coconut.unmatched  #373 (line in Coconut source)
        tag = _coconut.unmatched  #373 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject):  #373 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TaggedObject and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, TaggedObject, 'TaggedObject', 2)  #373 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #373 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_match_temp_27[0]  #373 (line in Coconut source)
            _coconut_case_match_check_1 = True  #373 (line in Coconut source)
    if _coconut_case_match_check_1:  #373 (line in Coconut source)
        tag = _coconut_match_set_name_tag  #373 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #373 (line in Coconut source)
        return Object(  #373 (line in Coconut source)
            _coconut_frozendict({tag: String(name)}) | T.cast(T.Any, fields).items)  #374 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #376 (line in Coconut source)
        if TYPE_CHECKING:  #376 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #376 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue):  #376 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is UntaggedValue and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, UntaggedValue, 'UntaggedValue', 0)  #376 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #376 (line in Coconut source)
                _coconut_case_match_check_1 = True  #376 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #376 (line in Coconut source)
            return fields if x._fields else String(name)  #376 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #377 (line in Coconut source)
        if TYPE_CHECKING:  #377 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #377 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField):  #377 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is ObjectWithSingleField and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #377 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #377 (line in Coconut source)
                _coconut_case_match_check_1 = True  #377 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #377 (line in Coconut source)
            return Object(  #377 (line in Coconut source)
                _coconut_frozendict({name: fields if x._fields else emptyArray}))  #378 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #380 (line in Coconut source)
        if TYPE_CHECKING:  #380 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #380 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #380 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is TwoElemArray and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, TwoElemArray, 'TwoElemArray', 0)  #380 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #380 (line in Coconut source)
                _coconut_case_match_check_1 = True  #380 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #380 (line in Coconut source)
            return Array((String(name), fields if x._fields else emptyArray))  #380 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #372 (line in Coconut source)
        if TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #372 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, TaggedObject) or _coconut.isinstance(_coconut_case_match_to_1, UntaggedValue) or _coconut.isinstance(_coconut_case_match_to_1, ObjectWithSingleField) or _coconut.isinstance(_coconut_case_match_to_1, TwoElemArray):  #372 (line in Coconut source)
                _coconut.match_already_handled()  #372 (line in Coconut source)
            else:  #372 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #372 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #372 (line in Coconut source)

    raise _coconut_MatchError('return match opts.sumEncoding:', _coconut_case_match_to_1)  #372 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encode_variant)  #364 (line in Coconut source)


if TYPE_CHECKING:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    def toJSONKey(x: T.Any) -> Maybe[str]:  #383 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #383 (line in Coconut source)

        _coconut_case_x_13 = x  #392 (line in Coconut source)
        if (defines)(_coconut_case_x_13, "__toJSONKey__"):  #392 (line in Coconut source)
            return Just(method(_coconut_case_x_13, "__toJSONKey__")())  #392 (line in Coconut source)
        if _coconut.isinstance(x, str):  #393 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #393 (line in Coconut source)
            return Just(_coconut_case_x_14)  #393 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #394 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #394 (line in Coconut source)
            return Just("true" if _coconut_case_x_15 else "false")  #394 (line in Coconut source)
        _coconut_case_item_3 = x  #395 (line in Coconut source)
        if _coconut.bool():  #395 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #395 (line in Coconut source)
            return Just(repr(_coconut_case_x_16))  #395 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #396 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #396 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #396 (line in Coconut source)
            return toJSONKey(_coconut_case_x_17.unwrap())  #396 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #397 (line in Coconut source)
        if _variant_base(type(_coconut_case_x_18)) is not None and _all_nullary(_variant_base(type(_coconut_case_x_18))):  #399 (line in Coconut source)
            return Just(type(_coconut_case_x_18).__name__)  #400 (line in Coconut source)
        return nothing  #401 (line in Coconut source)


else:  #383 (line in Coconut source)
    @_coconut_tco  #383 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Maybe[str]'})  #383 (line in Coconut source)
    def toJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #383 (line in Coconut source)
        """
    toJSONKey :: ToJSONKey a => ToJSONKeyFunction a
    -- the text to use for x as the key of an Object (ToJSONKeyText), or
    --  Nothing if it has to be a Value (ToJSONKeyValue), in which case a
    --  mapping becomes an Array of [key, value] pairs. A type can choose
    --  its text with __toJSONKey__.
    """  #383 (line in Coconut source)
        while True:  #383 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #383 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #383 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #383 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #383 (line in Coconut source)
            if not _coconut_match_check_1:  #392 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #392 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #392 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_31  #392 (line in Coconut source)
                    if not _coconut_match_kwargs:  #392 (line in Coconut source)
                        _coconut_match_check_1 = True  #392 (line in Coconut source)
                if _coconut_match_check_1:  #392 (line in Coconut source)
                    x = _coconut_match_set_name_x  #392 (line in Coconut source)
                    if (defines)(x, "__toJSONKey__"):  #392 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(method(x, "__toJSONKey__")())  #392 (line in Coconut source)
                    else:  #392 (line in Coconut source)
                        _coconut_match_check_1 = False  #392 (line in Coconut source)

            if not _coconut_match_check_1:  #393 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #393 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_32, str):  #393 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_1 = True  #393 (line in Coconut source)
                if _coconut_match_check_1:  #393 (line in Coconut source)
                    x = _coconut_match_set_name_x  #393 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #393 (line in Coconut source)

            if not _coconut_match_check_1:  #394 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #394 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #394 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #394 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_33, bool):  #394 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_1 = True  #394 (line in Coconut source)
                if _coconut_match_check_1:  #394 (line in Coconut source)
                    x = _coconut_match_set_name_x  #394 (line in Coconut source)

                    return _coconut_tail_call_of(Just)("true" if x else "false")  #394 (line in Coconut source)

            if not _coconut_match_check_1:  #395 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #395 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #395 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_34, (int, float)):  #395 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_1 = True  #395 (line in Coconut source)
                if _coconut_match_check_1:  #395 (line in Coconut source)
                    x = _coconut_match_set_name_x  #395 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(repr(x))  #395 (line in Coconut source)

            if not _coconut_match_check_1:  #396 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #396 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #396 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_35, Wrapper):  #396 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_1 = True  #396 (line in Coconut source)
                if _coconut_match_check_1:  #396 (line in Coconut source)
                    x = _coconut_match_set_name_x  #396 (line in Coconut source)

                    try:  #396 (line in Coconut source)
                        _coconut_tre_check_0 = toJSONKey is _coconut_recursive_func_1  #396 (line in Coconut source)
                    except _coconut.NameError:  #396 (line in Coconut source)
                        _coconut_tre_check_0 = False  #396 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #396 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x.unwrap(),), {}  #396 (line in Coconut source)
                        continue  #396 (line in Coconut source)
                    else:  #396 (line in Coconut source)
                        return _coconut_tail_call_of(toJSONKey)(x.unwrap())  #396 (line in Coconut source)


            if not _coconut_match_check_1:  #397 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #397 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #397 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #397 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #397 (line in Coconut source)
                    if not _coconut_match_kwargs:  #397 (line in Coconut source)
                        _coconut_match_check_1 = True  #397 (line in Coconut source)
                if _coconut_match_check_1:  #397 (line in Coconut source)
                    x = _coconut_match_set_name_x  #397 (line in Coconut source)
                    if _variant_base(type(x)) is not None and _all_nullary(_variant_base(type(x))):  #399 (line in Coconut source)

                        return _coconut_tail_call_of(Just)(type(x).__name__)  #400 (line in Coconut source)
                    else:  #399 (line in Coconut source)
                        _coconut_match_check_1 = False  #397 (line in Coconut source)

            if not _coconut_match_check_1:  #401 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #401 (line in Coconut source)
                if _coconut_match_args_len == 1:  #401 (line in Coconut source)
                    if not _coconut_match_kwargs:  #401 (line in Coconut source)
                        _coconut_match_check_1 = True  #401 (line in Coconut source)
                if _coconut_match_check_1:  #401 (line in Coconut source)

                    return nothing  #401 (line in Coconut source)



            if _coconut_match_check_1 is False:  #383 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toJSONKey', _coconut_match_args, _coconut_match_kwargs)  #383 (line in Coconut source)
            return None  #383 (line in Coconut source)

    _coconut_recursive_func_1 = toJSONKey  #383 (line in Coconut source)



def _mapping_to_json(m: T.Mapping[T.Any, T.Any]) -> Value:  #404 (line in Coconut source)
    _coconut_where_keys_0 = (  #409 (line in Coconut source)
        (tuple)(  #412 (line in Coconut source)
        (map)(toJSONKey,  #411 (line in Coconut source)
        m.keys())))  #410 (line in Coconut source)


    return (Object(_coconut_frozendict({T.cast(T.Any, k).x: toJSON(v) for k, v in zip(_coconut_where_keys_0, m.values())}))  #405 (line in Coconut source)
        if all(((isinstance)(k, Just) for k in _coconut_where_keys_0))  #406 (line in Coconut source)
        else Array(tuple((Array((toJSON(k), toJSON(v))) for k, v in m.items()))))  #407 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping_to_json)  #404 (line in Coconut source)


def _python_number(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float]:  #416 (line in Coconut source)
    return (float(n) if (isinstance)(n, Scientific) else n)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_python_number)  #416 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def _plain(v: Value, number: _coconut.typing.Callable[[T.Any], T.Any]=_python_number) -> T.Any:  #421 (line in Coconut source)
    """A Value as plain Python: dicts, lists, strs, numbers, bools, and None."""  #422 (line in Coconut source)
    _coconut_case_match_to_2 = v  #423 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #424 (line in Coconut source)
    if TYPE_CHECKING:  #424 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #424 (line in Coconut source)
        _coconut_match_set_name_items = _coconut.unmatched  #424 (line in Coconut source)
        items = _coconut.unmatched  #424 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Object):  #424 (line in Coconut source)
        _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_case_match_to_2, Object, 'Object', 1)  #424 (line in Coconut source)
        if _coconut_match_temp_37 is not None:  #424 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_match_temp_37[0]  #424 (line in Coconut source)
            _coconut_case_match_check_2 = True  #424 (line in Coconut source)
    if _coconut_case_match_check_2:  #424 (line in Coconut source)
        items = _coconut_match_set_name_items  #424 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #424 (line in Coconut source)
        return {k: _plain(item, number) for k, item in items.items()}  #425 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #426 (line in Coconut source)
        if TYPE_CHECKING:  #426 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #426 (line in Coconut source)
            _coconut_match_set_name_elems = _coconut.unmatched  #426 (line in Coconut source)
            elems = _coconut.unmatched  #426 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Array):  #426 (line in Coconut source)
            _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_case_match_to_2, Array, 'Array', 1)  #426 (line in Coconut source)
            if _coconut_match_temp_38 is not None:  #426 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_38[0]  #426 (line in Coconut source)
                _coconut_case_match_check_2 = True  #426 (line in Coconut source)
        if _coconut_case_match_check_2:  #426 (line in Coconut source)
            elems = _coconut_match_set_name_elems  #426 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #426 (line in Coconut source)
            return [_plain(e, number) for e in elems]  #427 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #428 (line in Coconut source)
        if TYPE_CHECKING:  #428 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #428 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #428 (line in Coconut source)
            text = _coconut.unmatched  #428 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, String):  #428 (line in Coconut source)
            _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_case_match_to_2, String, 'String', 1)  #428 (line in Coconut source)
            if _coconut_match_temp_39 is not None:  #428 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_39[0]  #428 (line in Coconut source)
                _coconut_case_match_check_2 = True  #428 (line in Coconut source)
        if _coconut_case_match_check_2:  #428 (line in Coconut source)
            text = _coconut_match_set_name_text  #428 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #428 (line in Coconut source)
            return text  #429 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #430 (line in Coconut source)
        if TYPE_CHECKING:  #430 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #430 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #430 (line in Coconut source)
            n = _coconut.unmatched  #430 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Number):  #430 (line in Coconut source)
            _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_case_match_to_2, Number, 'Number', 1)  #430 (line in Coconut source)
            if _coconut_match_temp_40 is not None:  #430 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_40[0]  #430 (line in Coconut source)
                _coconut_case_match_check_2 = True  #430 (line in Coconut source)
        if _coconut_case_match_check_2:  #430 (line in Coconut source)
            n = _coconut_match_set_name_n  #430 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #430 (line in Coconut source)
            return _coconut_tail_call_of(number)(n)  #431 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #432 (line in Coconut source)
        if TYPE_CHECKING:  #432 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #432 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #432 (line in Coconut source)
            b = _coconut.unmatched  #432 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Bool):  #432 (line in Coconut source)
            _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_case_match_to_2, Bool, 'Bool', 1)  #432 (line in Coconut source)
            if _coconut_match_temp_41 is not None:  #432 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_41[0]  #432 (line in Coconut source)
                _coconut_case_match_check_2 = True  #432 (line in Coconut source)
        if _coconut_case_match_check_2:  #432 (line in Coconut source)
            b = _coconut_match_set_name_b  #432 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #432 (line in Coconut source)
            return b  #433 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #434 (line in Coconut source)
        return None  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #421 (line in Coconut source)


def _from_plain(x: T.Any) -> Value:  #438 (line in Coconut source)
    """The Value for json.loads's result."""  #439 (line in Coconut source)
    _coconut_case_match_to_3 = x  #440 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #441 (line in Coconut source)
    if TYPE_CHECKING:  #441 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #441 (line in Coconut source)
    if _coconut_case_match_to_3 is None:  #441 (line in Coconut source)
        _coconut_case_match_check_3 = True  #441 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #441 (line in Coconut source)
        return Null()  #442 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #443 (line in Coconut source)
        if TYPE_CHECKING:  #443 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #443 (line in Coconut source)
            assert x is not None  #443 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, bool)) and ((bool is _coconut.bool or _coconut_match_fields(_coconut_case_match_to_3, bool, 'bool', 0) is not None)):  #443 (line in Coconut source)
            _coconut_case_match_check_3 = True  #443 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #443 (line in Coconut source)
            if TYPE_CHECKING:  #443 (line in Coconut source)
                assert _coconut.isinstance(x, bool)  #443 (line in Coconut source)
            return Bool(x)  #444 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #445 (line in Coconut source)
        if TYPE_CHECKING:  #445 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #445 (line in Coconut source)
            assert not _coconut.isinstance(x, bool)  #445 (line in Coconut source)
        _coconut_case_match_check_3 = True  #445 (line in Coconut source)
        if _coconut_case_match_check_3:  #445 (line in Coconut source)
            _coconut_case_match_check_3 = False  #445 (line in Coconut source)
            if not _coconut_case_match_check_3:  #445 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, int)) and ((int is _coconut.int or _coconut_match_fields(_coconut_case_match_to_3, int, 'int', 0) is not None)):  #445 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #445 (line in Coconut source)

            if not _coconut_case_match_check_3:  #445 (line in Coconut source)
                if (_coconut.isinstance(_coconut_case_match_to_3, float)) and ((float is _coconut.float or _coconut_match_fields(_coconut_case_match_to_3, float, 'float', 0) is not None)):  #445 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #445 (line in Coconut source)

            if not _coconut_case_match_check_3:  #445 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, Scientific if TYPE_CHECKING or _coconut_type(Scientific) is _coconut_type else _coconut_checkable(Scientific)):  #445 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_3, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #445 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #445 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #445 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #445 (line in Coconut source)
            if TYPE_CHECKING:  #445 (line in Coconut source)
                assert _coconut.isinstance(x, (int, float, Scientific))  #445 (line in Coconut source)
            return Number(x)  #446 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #447 (line in Coconut source)
        if TYPE_CHECKING:  #447 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #447 (line in Coconut source)
            assert not _coconut.isinstance(x, (int, float, _coconut.unhandled_data_type(Scientific, 2)[0] or Scientific))  #447 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_case_match_to_3, str, 'str', 0) is not None)):  #447 (line in Coconut source)
            _coconut_case_match_check_3 = True  #447 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #447 (line in Coconut source)
            if TYPE_CHECKING:  #447 (line in Coconut source)
                assert _coconut.isinstance(x, str)  #447 (line in Coconut source)
            return String(x)  #448 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #449 (line in Coconut source)
        if TYPE_CHECKING:  #449 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #449 (line in Coconut source)
            assert not _coconut.isinstance(x, str)  #449 (line in Coconut source)
        if (_coconut.isinstance(_coconut_case_match_to_3, list)) and ((list is _coconut.list or _coconut_match_fields(_coconut_case_match_to_3, list, 'list', 0) is not None)):  #449 (line in Coconut source)
            _coconut_case_match_check_3 = True  #449 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #449 (line in Coconut source)
            if TYPE_CHECKING:  #449 (line in Coconut source)
                assert _coconut.isinstance(x, list)  #449 (line in Coconut source)
            return Array(tuple(map(_from_plain, x)))  #450 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #451 (line in Coconut source)
        if TYPE_CHECKING:  #451 (line in Coconut source)
            assert not _coconut.isinstance(x, list)  #451 (line in Coconut source)
        return Object(_coconut_frozendict({k: _from_plain(v) for k, v in x.items()}))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_plain)  #438 (line in Coconut source)


class _NeedsAllDigits(Exception):  #455 (line in Coconut source)
    """Raised for a Value with a number that json.dumps would write as a different one."""  #456 (line in Coconut source)


if TYPE_CHECKING:  #459 (line in Coconut source)
    @_coconut_tco  #459 (line in Coconut source)
    def _plainest(n: _coconut.typing.Union[int, float, Scientific]) -> _coconut.typing.Union[int, float, Scientific]:  #459 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #459 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #464 (line in Coconut source)
        if not (isinstance)(n, Scientific):  #462 (line in Coconut source)
            return n  #462 (line in Coconut source)
        # (up to the exponent that aeson writes an integer out in full for)
        if _coconut.isinstance(n, Scientific):  #464 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Scientific)(n))[1]  #464 (line in Coconut source)
            _coconut_case_n_0 = n  #464 (line in Coconut source)
            if e <= 1024 and isInteger(_coconut_case_n_0):  #464 (line in Coconut source)
                return int(_coconut_case_n_0)  #464 (line in Coconut source)
        _coconut_case_n_1 = _coconut_sentinel  #465 (line in Coconut source)
        return _simplest(_coconut_case_n_1)  #465 (line in Coconut source)


else:  #459 (line in Coconut source)
    @_coconut_tco  #459 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": '_coconut.typing.Union[int, float, Scientific]'})  #459 (line in Coconut source)
    def _plainest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #459 (line in Coconut source)
        """The most ordinary number that's written in the same way as n."""  #459 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #459 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #459 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #459 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #459 (line in Coconut source)
        if not _coconut_match_check_2:  #462 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #462 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #462 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #462 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_43  #462 (line in Coconut source)
                if not _coconut_match_kwargs:  #462 (line in Coconut source)
                    _coconut_match_check_2 = True  #462 (line in Coconut source)
            if _coconut_match_check_2:  #462 (line in Coconut source)
                n = _coconut_match_set_name_n  #462 (line in Coconut source)
                if not (isinstance)(n, Scientific):  #462 (line in Coconut source)

                    return n  #462 (line in Coconut source)

                else:  #462 (line in Coconut source)
                    _coconut_match_check_2 = False  #462 (line in Coconut source)

        if not _coconut_match_check_2:  #464 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #464 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #464 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #464 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Scientific if TYPE_CHECKING or _coconut_type(Scientific) is _coconut_type else _coconut_checkable(Scientific)):  #464 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_44  #464 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #464 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #464 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_45[1]  #464 (line in Coconut source)
                        if not _coconut_match_kwargs:  #464 (line in Coconut source)
                            _coconut_match_check_2 = True  #464 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #464 (line in Coconut source)
                        _coconut_match_check_2 = None  #464 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_44, Scientific, 'Scientific', 2, ())  #464 (line in Coconut source)
            if _coconut_match_check_2:  #464 (line in Coconut source)
                n = _coconut_match_set_name_n  #464 (line in Coconut source)
                e = _coconut_match_set_name_e  #464 (line in Coconut source)
                if e <= 1024 and isInteger(n):  #464 (line in Coconut source)

                    return int(n)  #464 (line in Coconut source)
                else:  #464 (line in Coconut source)
                    _coconut_match_check_2 = False  #464 (line in Coconut source)

        if not _coconut_match_check_2:  #465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #465 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #465 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #465 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_46  #465 (line in Coconut source)
                if not _coconut_match_kwargs:  #465 (line in Coconut source)
                    _coconut_match_check_2 = True  #465 (line in Coconut source)
            if _coconut_match_check_2:  #465 (line in Coconut source)
                n = _coconut_match_set_name_n  #465 (line in Coconut source)

                return _coconut_tail_call_of(_simplest)(n)  #465 (line in Coconut source)



        if not _coconut_match_check_2:  #459 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plainest', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #459 (line in Coconut source)




def _dumpable(n: _coconut.typing.Union[int, float, Scientific]) -> T.Any:  #468 (line in Coconut source)
    """A number for json.dumps to write."""  #469 (line in Coconut source)
    plain = _plainest(n)  #470 (line in Coconut source)
    if (isinstance)(plain, Scientific):  #471 (line in Coconut source)
        raise _NeedsAllDigits()  #472 (line in Coconut source)
    return plain  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumpable)  #468 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def _dumps(v: Value, indent: _coconut.typing.Optional[int]) -> bytes:  #476 (line in Coconut source)
    try:  #477 (line in Coconut source)
        text = _json.dumps(_plain(v, _dumpable), **_style(indent))  #478 (line in Coconut source)
    except _NeedsAllDigits:  #479 (line in Coconut source)
        return _coconut_tail_call_of(_written(indent, "\n", v).encode)("utf-8")  #480 (line in Coconut source)
    return _coconut_tail_call_of(text.encode)("utf-8")  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dumps)  #476 (line in Coconut source)


def _style(indent: _coconut.typing.Optional[int]) -> dict[str, T.Any]:  #484 (line in Coconut source)
    return {  #485 (line in Coconut source)
        "indent": indent,  #486 (line in Coconut source)
        "separators": (",", ":" if indent is None else ": "),  #487 (line in Coconut source)
        "ensure_ascii": False,  #488 (line in Coconut source)
        "allow_nan": False}  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style)  #484 (line in Coconut source)


if TYPE_CHECKING:  #493 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    def _written(indent: _coconut.typing.Optional[int], margin: str, v: Value) -> str:  #493 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #493 (line in Coconut source)

        if _coconut.isinstance(v, Object):  #496 (line in Coconut source)
            items = v.items  #496 (line in Coconut source)
            if items:  #496 (line in Coconut source)
                colon = ":" if indent is None else ": "  #497 (line in Coconut source)
                inner = margin + " " * ((0 if indent is None else indent))  #498 (line in Coconut source)
                return _bracketed("{", "}", indent, margin, [  #499 (line in Coconut source)
                    _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item)  #500 (line in Coconut source)
                    for k, item in items.items()])  #501 (line in Coconut source)
        if _coconut.isinstance(v, Array):  #503 (line in Coconut source)
            elems = v.elems  #503 (line in Coconut source)
            if elems:  #503 (line in Coconut source)
                return _bracketed(  #504 (line in Coconut source)
                    "[",  #505 (line in Coconut source)
                    "]",  #506 (line in Coconut source)
                    indent,  #507 (line in Coconut source)
                    margin,  #508 (line in Coconut source)
                    [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #509 (line in Coconut source)
        if _coconut.isinstance(v, Number):  #514 (line in Coconut source)
            n = v.n  #515 (line in Coconut source)
            if (isinstance)(_plainest(n), Scientific):  #515 (line in Coconut source)
                return formatScientific(Generic(), nothing, T.cast(T.Any, n))  #516 (line in Coconut source)
        return _json.dumps(_plain(v, _dumpable), **_style(indent))  #517 (line in Coconut source)


else:  #493 (line in Coconut source)
    @_coconut_tco  #493 (line in Coconut source)
    @_coconut_match_params('0 indent, margin, v', {"indent": '_coconut.typing.Optional[int]', "margin": 'str', "v": 'Value', "return": 'str'})  #493 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #493 (line in Coconut source)
        """What json.dumps would write for a Value, if it could write a Scientific; margin starts a new line."""  #493 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #493 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #493 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #493 (line in Coconut source)
        if not _coconut_match_check_3:  #496 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #496 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #496 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #496 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #496 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Object):  #496 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_match_temp_47, Object, 'Object', 1)  #496 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #496 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_48[0]  #496 (line in Coconut source)
                        if not _coconut_match_kwargs:  #496 (line in Coconut source)
                            _coconut_match_check_3 = True  #496 (line in Coconut source)
            if _coconut_match_check_3:  #496 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #496 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #496 (line in Coconut source)
                items = _coconut_match_set_name_items  #496 (line in Coconut source)
                if items:  #496 (line in Coconut source)

                    colon = ":" if indent is None else ": "  #497 (line in Coconut source)
                    inner = margin + " " * ((0 if indent is None else indent))  #498 (line in Coconut source)
                    return _coconut_tail_call_of(_bracketed)("{", "}", indent, margin, [  #499 (line in Coconut source)
                        _json.dumps(k, ensure_ascii=False) + colon + _written(indent, inner, item)  #500 (line in Coconut source)
                        for k, item in items.items()])  #501 (line in Coconut source)
                else:  #496 (line in Coconut source)
                    _coconut_match_check_3 = False  #496 (line in Coconut source)

        if not _coconut_match_check_3:  #503 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("indent" not in _coconut_match_kwargs) and ("margin" not in _coconut_match_kwargs):  #503 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #503 (line in Coconut source)
                _coconut_match_set_name_margin = _coconut_match_args[1]  #503 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[2]  #503 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Array):  #503 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_49, Array, 'Array', 1)  #503 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #503 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_50[0]  #503 (line in Coconut source)
                        if not _coconut_match_kwargs:  #503 (line in Coconut source)
                            _coconut_match_check_3 = True  #503 (line in Coconut source)
            if _coconut_match_check_3:  #503 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #503 (line in Coconut source)
                margin = _coconut_match_set_name_margin  #503 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #503 (line in Coconut source)
                if elems:  #503 (line in Coconut source)

                    return _coconut_tail_call_of(_bracketed)(  #504 (line in Coconut source)
                        "[",  #505 (line in Coconut source)
                        "]",  #506 (line in Coconut source)
                        indent,  #507 (line in Coconut source)
                        margin,  #508 (line in Coconut source)
                        [_written(indent, margin + " " * ((0 if indent is None else indent)), e) for e in elems])  #509 (line in Coconut source)
                else:  #503 (line in Coconut source)
                    _coconut_match_check_3 = False  #503 (line in Coconut source)

        if not _coconut_match_check_3:  #511 (line in Coconut source)
            if _coconut_match_args_len == 3:  #511 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2]  #511 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, Number):  #511 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_data_fields(_coconut_match_temp_51, Number, 'Number', 1)  #511 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #511 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_52[0]  #511 (line in Coconut source)
                        if not _coconut_match_kwargs:  #511 (line in Coconut source)
                            _coconut_match_check_3 = True  #511 (line in Coconut source)
            if _coconut_match_check_3:  #511 (line in Coconut source)
                n = _coconut_match_set_name_n  #511 (line in Coconut source)
                if (isinstance)(_plainest(n), Scientific):  #515 (line in Coconut source)

                    return _coconut_tail_call_of(formatScientific)(Generic(), nothing, T.cast(T.Any, n))  #516 (line in Coconut source)
                else:  #515 (line in Coconut source)
                    _coconut_match_check_3 = False  #511 (line in Coconut source)

        if not _coconut_match_check_3:  #517 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("indent" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("v" in _coconut_match_kwargs)):  #517 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_match_args[0]  #517 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("v")  #517 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_53  #517 (line in Coconut source)
                if not _coconut_match_kwargs:  #517 (line in Coconut source)
                    _coconut_match_check_3 = True  #517 (line in Coconut source)
            if _coconut_match_check_3:  #517 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #517 (line in Coconut source)
                v = _coconut_match_set_name_v  #517 (line in Coconut source)

                return _coconut_tail_call_of(_json.dumps)(_plain(v, _dumpable), **_style(indent))  #517 (line in Coconut source)



        if _coconut_match_check_3 is False:  #493 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written', _coconut_match_args, _coconut_match_kwargs)  #493 (line in Coconut source)




def _bracketed(  #520 (line in Coconut source)
    start: str,  #521 (line in Coconut source)
    end: str,  #522 (line in Coconut source)
    indent: _coconut.typing.Optional[int],  #523 (line in Coconut source)
    margin: str,  #524 (line in Coconut source)
    items: T.List[str]  #525 (line in Coconut source)
    ) -> str:  #526 (line in Coconut source)
    _coconut_where_gap_0 = "" if indent is None else margin + " " * indent  #533 (line in Coconut source)


    return (  #527 (line in Coconut source)
        start  #528 (line in Coconut source)
        + f",{_coconut_where_gap_0}".join(["", *items])[1:]  #529 (line in Coconut source)
        + ("" if indent is None else margin)  #530 (line in Coconut source)
        + end)  #531 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bracketed)  #520 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def encode(x: T.Any) -> bytes:  #536 (line in Coconut source)
    """
    encode :: ToJSON a => a -> ByteString
    -- compact UTF-8 JSON (object keys keep their order: a data type's
    --  fields are in declaration order)
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), None)  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #536 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def encodePretty(x: T.Any, indent: int=4) -> bytes:  #545 (line in Coconut source)
    """
    encodePretty :: ToJSON a => a -> ByteString
    -- (from aeson-pretty) indented JSON
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(_dumps)(toJSON(x), indent)  #550 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodePretty)  #545 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #556 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #574 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #579 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Result: 'Result[_coconut.typing.Any]'  #556 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #556 (line in Coconut source)
    """
    data Result a = Error String | Success a
    -- a monad, in which the first Error is the result
    """  #560 (line in Coconut source)
    __slots__ = ()  #556 (line in Coconut source)
    if TYPE_CHECKING:  #556 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #556 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #556 (line in Coconut source)
    else:  #556 (line in Coconut source)
        _coconut_union_variants = ('Error', 'Success')  #556 (line in Coconut source)

    @staticmethod  #565 (line in Coconut source)
    def __pure__(x: T.Any) -> Result[T.Any]:  #566 (line in Coconut source)
        return Success(x)  #566 (line in Coconut source)


    @staticmethod  #568 (line in Coconut source)
    def __fail__(msg: str) -> Result[T.Any]:  #569 (line in Coconut source)
        return Error(msg)  #569 (line in Coconut source)


    @staticmethod  #571 (line in Coconut source)
    def __empty__() -> Result[T.Any]:  #572 (line in Coconut source)
        return Error("mzero")  #572 (line in Coconut source)


    if TYPE_CHECKING:  #574 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Result[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #574 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #574 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Error):  #574 (line in Coconut source)
                    pass  #574 (line in Coconut source)
                else:  #574 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #574 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #576 (line in Coconut source)
                x = self.x  #576 (line in Coconut source)
                return Success(func(x))  #576 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #577 (line in Coconut source)
                msg = self.msg  #577 (line in Coconut source)
                return Error(msg)  #577 (line in Coconut source)

            raise _coconut.NotImplementedError  #574 (line in Coconut source)
    else:  #574 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #574 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #574 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #574 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #574 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #574 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #574 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #574 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #574 (line in Coconut source)
            if not _coconut_match_check_4:  #576 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #576 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #576 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[0]  #576 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #576 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, Success):  #576 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_54, Success, 'Success', 1)  #576 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_55  #576 (line in Coconut source)
                        if _coconut_match_temp_56 is not None:  #576 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_56[0]  #576 (line in Coconut source)
                            if not _coconut_match_kwargs:  #576 (line in Coconut source)
                                _coconut_match_check_4 = True  #576 (line in Coconut source)
                if _coconut_match_check_4:  #576 (line in Coconut source)
                    x = _coconut_match_set_name_x  #576 (line in Coconut source)
                    func = _coconut_match_set_name_func  #576 (line in Coconut source)

                    return Success(func(x))  #576 (line in Coconut source)

            if not _coconut_match_check_4:  #577 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #577 (line in Coconut source)
                if _coconut_match_args_len == 2:  #577 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #577 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, Error):  #577 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_57, Error, 'Error', 1)  #577 (line in Coconut source)
                        if _coconut_match_temp_58 is not None:  #577 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_58[0]  #577 (line in Coconut source)
                            if not _coconut_match_kwargs:  #577 (line in Coconut source)
                                _coconut_match_check_4 = True  #577 (line in Coconut source)
                if _coconut_match_check_4:  #577 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #577 (line in Coconut source)

                    return Error(msg)  #577 (line in Coconut source)


            if _coconut_match_check_4 is False:  #574 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #574 (line in Coconut source)




    if TYPE_CHECKING:  #579 (line in Coconut source)
        @_coconut_tco  #579 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Result[_coconut_typevar_B_1]]) -> Result[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #579 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #579 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Error):  #579 (line in Coconut source)
                    pass  #579 (line in Coconut source)
                else:  #579 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #579 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #581 (line in Coconut source)
                x = self.x  #581 (line in Coconut source)
                return func(x)  #581 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #582 (line in Coconut source)
                msg = self.msg  #582 (line in Coconut source)
                return Error(msg)  #582 (line in Coconut source)

            raise _coconut.NotImplementedError  #579 (line in Coconut source)
    else:  #579 (line in Coconut source)
        @_coconut_tco  #579 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #579 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #579 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #579 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #579 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #579 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #579 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #579 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #579 (line in Coconut source)
            if not _coconut_match_check_5:  #581 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #581 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #581 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0]  #581 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #581 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, Success):  #581 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_59, Success, 'Success', 1)  #581 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_60  #581 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #581 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_61[0]  #581 (line in Coconut source)
                            if not _coconut_match_kwargs:  #581 (line in Coconut source)
                                _coconut_match_check_5 = True  #581 (line in Coconut source)
                if _coconut_match_check_5:  #581 (line in Coconut source)
                    x = _coconut_match_set_name_x  #581 (line in Coconut source)
                    func = _coconut_match_set_name_func  #581 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #581 (line in Coconut source)

            if not _coconut_match_check_5:  #582 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #582 (line in Coconut source)
                if _coconut_match_args_len == 2:  #582 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #582 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, Error):  #582 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, Error, 'Error', 1)  #582 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #582 (line in Coconut source)
                            _coconut_match_set_name_msg = _coconut_match_temp_63[0]  #582 (line in Coconut source)
                            if not _coconut_match_kwargs:  #582 (line in Coconut source)
                                _coconut_match_check_5 = True  #582 (line in Coconut source)
                if _coconut_match_check_5:  #582 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #582 (line in Coconut source)

                    return Error(msg)  #582 (line in Coconut source)


            if _coconut_match_check_5 is False:  #579 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #579 (line in Coconut source)




    if TYPE_CHECKING:  #584 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]], other: T.Any) -> Result[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #584 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #584 (line in Coconut source)
                if _coconut.isinstance(self, Error) or _coconut.isinstance(self, Success):  #584 (line in Coconut source)
                    pass  #584 (line in Coconut source)
                else:  #584 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #584 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #586 (line in Coconut source)
                return other  #586 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #587 (line in Coconut source)
                x = self  #587 (line in Coconut source)
                return x  #587 (line in Coconut source)

            raise _coconut.NotImplementedError  #584 (line in Coconut source)
    else:  #584 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'T.Any', "return": 'Result[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #584 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #584 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #584 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #584 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #584 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #584 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #584 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #584 (line in Coconut source)
            if not _coconut_match_check_6:  #586 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #586 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #586 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #586 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #586 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_64, Error):  #586 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_64, Error, 'Error', 1)  #586 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_65  #586 (line in Coconut source)
                        if _coconut_match_temp_66 is not None:  #586 (line in Coconut source)
                            if not _coconut_match_kwargs:  #586 (line in Coconut source)
                                _coconut_match_check_6 = True  #586 (line in Coconut source)
                if _coconut_match_check_6:  #586 (line in Coconut source)
                    other = _coconut_match_set_name_other  #586 (line in Coconut source)

                    return other  #586 (line in Coconut source)

            if not _coconut_match_check_6:  #587 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #587 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #587 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #587 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #587 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, Success):  #587 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_data_fields(_coconut_match_temp_67, Success, 'Success', 1)  #587 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #587 (line in Coconut source)
                            if not _coconut_match_kwargs:  #587 (line in Coconut source)
                                _coconut_match_check_6 = True  #587 (line in Coconut source)
                if _coconut_match_check_6:  #587 (line in Coconut source)
                    x = _coconut_match_set_name_x  #587 (line in Coconut source)

                    return x  #587 (line in Coconut source)


            if _coconut_match_check_6 is False:  #584 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #584 (line in Coconut source)




    @_coconut_tco  #589 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]], other: T.Any) -> Result[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #589 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #589 (line in Coconut source)


    if TYPE_CHECKING:  #591 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #591 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #591 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Error):  #591 (line in Coconut source)
                    pass  #591 (line in Coconut source)
                else:  #591 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #591 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #593 (line in Coconut source)
                x = self.x  #593 (line in Coconut source)
                return [x,]  #593 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #594 (line in Coconut source)
                return []  #594 (line in Coconut source)

            raise _coconut.NotImplementedError  #591 (line in Coconut source)
    else:  #591 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #591 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #591 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #591 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #591 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #591 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #591 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #591 (line in Coconut source)
            if not _coconut_match_check_7:  #593 (line in Coconut source)
                if _coconut_match_args_len == 1:  #593 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #593 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, Success):  #593 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_data_fields(_coconut_match_temp_69, Success, 'Success', 1)  #593 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #593 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_70[0]  #593 (line in Coconut source)
                            if not _coconut_match_kwargs:  #593 (line in Coconut source)
                                _coconut_match_check_7 = True  #593 (line in Coconut source)
                if _coconut_match_check_7:  #593 (line in Coconut source)
                    x = _coconut_match_set_name_x  #593 (line in Coconut source)

                    return [x,]  #593 (line in Coconut source)

            if not _coconut_match_check_7:  #594 (line in Coconut source)
                if _coconut_match_args_len == 1:  #594 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[0]  #594 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Error):  #594 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_data_fields(_coconut_match_temp_71, Error, 'Error', 1)  #594 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #594 (line in Coconut source)
                            if not _coconut_match_kwargs:  #594 (line in Coconut source)
                                _coconut_match_check_7 = True  #594 (line in Coconut source)
                if _coconut_match_check_7:  #594 (line in Coconut source)

                    return []  #594 (line in Coconut source)


            if _coconut_match_check_7 is False:  #591 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__', _coconut_match_args, _coconut_match_kwargs)  #591 (line in Coconut source)




    if TYPE_CHECKING:  #596 (line in Coconut source)
        @_coconut_tco  #596 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #596 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #596 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Error):  #596 (line in Coconut source)
                    pass  #596 (line in Coconut source)
                else:  #596 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #596 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #598 (line in Coconut source)
                x = self.x  #598 (line in Coconut source)
                return fmap(Success, func(x))  #598 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #599 (line in Coconut source)
                e = self  #599 (line in Coconut source)
                return pure(e)  #599 (line in Coconut source)


            raise _coconut.NotImplementedError  #596 (line in Coconut source)
    else:  #596 (line in Coconut source)
        @_coconut_tco  #596 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #596 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #596 (line in Coconut source)

            _coconut_match_check_8 = False  # type: _coconut.bool  #596 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #596 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #596 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #596 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #596 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #596 (line in Coconut source)
            if not _coconut_match_check_8:  #598 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #598 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #598 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[0]  #598 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #598 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Success):  #598 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_data_fields(_coconut_match_temp_73, Success, 'Success', 1)  #598 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_74  #598 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #598 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_75[0]  #598 (line in Coconut source)
                            if not _coconut_match_kwargs:  #598 (line in Coconut source)
                                _coconut_match_check_8 = True  #598 (line in Coconut source)
                if _coconut_match_check_8:  #598 (line in Coconut source)
                    x = _coconut_match_set_name_x  #598 (line in Coconut source)
                    func = _coconut_match_set_name_func  #598 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(Success, func(x))  #598 (line in Coconut source)

            if not _coconut_match_check_8:  #599 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #599 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("e" not in _coconut_match_kwargs):  #599 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_args[0]  #599 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[0]  #599 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_76, Error):  #599 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_data_fields(_coconut_match_temp_76, Error, 'Error', 1)  #599 (line in Coconut source)
                        if _coconut_match_temp_77 is not None:  #599 (line in Coconut source)
                            if not _coconut_match_kwargs:  #599 (line in Coconut source)
                                _coconut_match_check_8 = True  #599 (line in Coconut source)
                if _coconut_match_check_8:  #599 (line in Coconut source)
                    e = _coconut_match_set_name_e  #599 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(e)  #599 (line in Coconut source)



            if _coconut_match_check_8 is False:  #596 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #596 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #556 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #556 (line in Coconut source)
if TYPE_CHECKING:  #561 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #561 (line in Coconut source)
        __match_args__ = ('msg',)  #561 (line in Coconut source)
        def __new__(cls, msg: 'str') -> 'Error[_coconut.typing.Any]':  #561 (line in Coconut source)
            raise _coconut.NotImplementedError()  #561 (line in Coconut source)
        @_coconut.property  #561 (line in Coconut source)
        def msg(self) -> 'str':  #561 (line in Coconut source)
            raise _coconut.NotImplementedError()  #561 (line in Coconut source)
else:  #561 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.NamedTuple("Error", [("msg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #561 (line in Coconut source)
        __slots__ = ()  #561 (line in Coconut source)
class Error(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Error[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #561 (line in Coconut source)
    __slots__ = ()  #561 (line in Coconut source)
    _coconut_is_data = True  #561 (line in Coconut source)
    __match_args__ = ('msg',)  #561 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #561 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #561 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #561 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #561 (line in Coconut source)
    def __eq__(self, other):  #561 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #561 (line in Coconut source)
    def __hash__(self):  #561 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #561 (line in Coconut source)
    if not TYPE_CHECKING:  #561 (line in Coconut source)
        msg: str  #561 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #561 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #561 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #561 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #561 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #561 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #561 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msg,) = _coconut.data_field_getters(1)  #561 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #561 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #561 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #561 (line in Coconut source)
        __iter_getitem__ = None  #561 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msg',))  #561 (line in Coconut source)
if TYPE_CHECKING:  #562 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #562 (line in Coconut source)
        __match_args__ = ('x',)  #562 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #562 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #562 (line in Coconut source)
        @_coconut.property  #562 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #562 (line in Coconut source)
            raise _coconut.NotImplementedError()  #562 (line in Coconut source)
else:  #562 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.NamedTuple("Success", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #562 (line in Coconut source)
        __slots__ = ()  #562 (line in Coconut source)
class Success(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #562 (line in Coconut source)
    __slots__ = ()  #562 (line in Coconut source)
    _coconut_is_data = True  #562 (line in Coconut source)
    __match_args__ = ('x',)  #562 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #562 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #562 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #562 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #562 (line in Coconut source)
    def __eq__(self, other):  #562 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #562 (line in Coconut source)
    def __hash__(self):  #562 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #562 (line in Coconut source)
    if not TYPE_CHECKING:  #562 (line in Coconut source)
        x: _coconut_typevar_A_0  #562 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #562 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #562 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #562 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #562 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #562 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #562 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #562 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #562 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #562 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #562 (line in Coconut source)
        __iter_getitem__ = None  #562 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #562 (line in Coconut source)

if TYPE_CHECKING:  #556 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[Error[_coconut_typevar_A_0], Success[_coconut_typevar_A_0]]  #556 (line in Coconut source)
else:  #556 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Error, Success)  #556 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #556 (line in Coconut source)
    Result = _coconut_union_Result  #556 (line in Coconut source)

@_coconut_tco  #602 (line in Coconut source)
def _type_name(tp: T.Any) -> str:  #602 (line in Coconut source)
    if TYPE_CHECKING:  #603 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #603 (line in Coconut source)
    else:  #603 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #603 (line in Coconut source)
        if _coconut_tail_operand_0:  #603 (line in Coconut source)
            return _coconut_tail_operand_0  #603 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)("typing.", "")  #603 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #602 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def _mismatch(tp_name: str, expected: str, v: T.Any) -> Either:  #606 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #607 (line in Coconut source)
        f"parsing {tp_name} failed, expected {expected}, but encountered {_value_type_name(v)}")  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #606 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def _sequence(results: _coconut.typing.Iterable[Either]) -> Either:  #612 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #613 (line in Coconut source)
    _coconut_where_items_1 = tuple(results)  #617 (line in Coconut source)


    if (__coconut_none_coalesce_1__ := next((r for r in _coconut_where_items_1 if (isinstance)(r, Left)), None)) is None:  #614 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #614 (line in Coconut source)
            [r.x for r in _coconut_where_items_1])  #615 (line in Coconut source)
    return __coconut_none_coalesce_1__  #614 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #612 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def _at(path: str, result: Either) -> Either:  #620 (line in Coconut source)
    # prefixes a failure's message with where it happened (aeson's JSONPath)
    if (isinstance)(result, Left):  #622 (line in Coconut source)
        return _coconut_tail_call_of(Left)(path + _path_sep(result.x))  #622 (line in Coconut source)
    return result  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #620 (line in Coconut source)


def _path_sep(msg: str) -> str:  #625 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_sep)  #625 (line in Coconut source)


def _is_optional(tp: T.Any) -> bool:  #629 (line in Coconut source)
    _coconut_where_origin_0 = type_parts(tp)[0]  #634 (line in Coconut source)


    return (_coconut_where_origin_0 is Maybe  #630 (line in Coconut source)
        or _coconut_where_origin_0 is Just  #631 (line in Coconut source)
        or (_coconut_where_origin_0 is T.Union and type(None) in T.get_args(tp)))  #632 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_optional)  #629 (line in Coconut source)


def _is_value_type(origin: T.Any) -> bool:  #637 (line in Coconut source)
    return origin is Value or (_coconut.isinstance)(origin, type) and (issubclass)(origin, Value)  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_value_type)  #637 (line in Coconut source)


def _is_array_type(origin: T.Any) -> bool:  #641 (line in Coconut source)
    return origin is tuple or origin in _SEQUENCES or origin in _SETS  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_array_type)  #641 (line in Coconut source)


@_coconut_tco  #645 (line in Coconut source)
def _parse(tp: T.Any, v: Value) -> Either:  #645 (line in Coconut source)
    """parseJSON at type tp: Right(the value) or Left(an error message, with its path relative to v)."""  #646 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_0 = type_parts(tp)  #648 (line in Coconut source)


    return _coconut_tail_call_of(_parse_as)(_coconut_where_origin_1, _coconut_where_args_0, tp, v)  #647 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #645 (line in Coconut source)


if TYPE_CHECKING:  #651 (line in Coconut source)
    @_coconut_tco  #651 (line in Coconut source)
    def _parse_as(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any, v: Value) -> Either:  #651 (line in Coconut source)
        """_parse, given tp's origin and args."""  #651 (line in Coconut source)

        _coconut_case_item_4 = origin  #654 (line in Coconut source)
        if _coconut.bool():  #655 (line in Coconut source)
            _coconut_case_origin_0 = _coconut_sentinel  #654 (line in Coconut source)
            return (Right(v)  #655 (line in Coconut source)
                if (isinstance)(v, _coconut_case_origin_0)  #656 (line in Coconut source)
                else _mismatch(_type_name(_coconut_case_origin_0), _coconut_case_origin_0.__name__, v))  #657 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #659 (line in Coconut source)
        if (defines)(_coconut_case_origin_1, "__parseJSON__"):  #664 (line in Coconut source)
            return method(_coconut_case_origin_1, "__parseJSON__")(v, *args)  #665 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #666 (line in Coconut source)
        if _coconut_case_origin_2 is T.Any or _coconut_case_origin_2 is object:  #666 (line in Coconut source)
            return Right(_plain(v))  #666 (line in Coconut source)
        if _coconut.isinstance(v, Null):  #667 (line in Coconut source)
            _coconut_case_origin_3 = _coconut_sentinel  #667 (line in Coconut source)
            _coconut_case_tp_0 = tp  #667 (line in Coconut source)
            if _coconut_case_origin_3 is type(None) or _coconut_case_tp_0 is None:  #667 (line in Coconut source)
                return Right(None)  #667 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_case_tp_1 = _coconut_case_v_0 = _coconut_sentinel  #668 (line in Coconut source)
        if _coconut_case_origin_4 is type(None) or _coconut_case_tp_1 is None:  #673 (line in Coconut source)
            return _mismatch("()", "Null", _coconut_case_v_0)  #674 (line in Coconut source)
        _coconut_case_item_5 = origin  #675 (line in Coconut source)
        if _coconut.isinstance(v, Bool) and _coconut.bool():  #675 (line in Coconut source)
            b = v.b  #675 (line in Coconut source)
            return Right(b)  #675 (line in Coconut source)
        _coconut_case_item_6 = origin  #676 (line in Coconut source)
        if _coconut.bool():  #676 (line in Coconut source)
            _coconut_case_v_1 = _coconut_sentinel  #676 (line in Coconut source)
            return _mismatch("Bool", "Bool", _coconut_case_v_1)  #676 (line in Coconut source)
        _coconut_case_item_7 = origin  #677 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #681 (line in Coconut source)
            _coconut_case_n_2 = v.n  #682 (line in Coconut source)
            if (isinstance)(_coconut_case_n_2, Scientific):  #682 (line in Coconut source)
                return _bounded(_coconut_case_n_2).__bind__(_parse_integral)  #683 (line in Coconut source)
        _coconut_case_item_8 = origin  #684 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #684 (line in Coconut source)
            _coconut_case_n_3 = _coconut_sentinel  #684 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_n_3, int) or _coconut_case_n_3.is_integer():  #684 (line in Coconut source)
                return Right(int(_coconut_case_n_3))  #684 (line in Coconut source)
        _coconut_case_item_9 = origin  #685 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #685 (line in Coconut source)
            m = _coconut_sentinel  #685 (line in Coconut source)
            return Left(  #685 (line in Coconut source)
                f"parsing Int failed, unexpected floating number {m}")  #686 (line in Coconut source)
        _coconut_case_item_10 = origin  #688 (line in Coconut source)
        if _coconut.bool():  #688 (line in Coconut source)
            _coconut_case_v_2 = _coconut_sentinel  #688 (line in Coconut source)
            return _mismatch("Int", "Number", _coconut_case_v_2)  #688 (line in Coconut source)
        _coconut_case_item_11 = origin  #689 (line in Coconut source)
        if _coconut.isinstance(v, Number) and _coconut.bool():  #689 (line in Coconut source)
            _coconut_case_f_0 = _coconut_sentinel  #689 (line in Coconut source)
            return Right(float(_coconut_case_f_0))  #689 (line in Coconut source)
        # (as toJSON writes the ones that JSON doesn't have)
        _coconut_case_item_12 = origin  #691 (line in Coconut source)
        if _coconut.isinstance(v, Null) and _coconut.bool():  #691 (line in Coconut source)
            return Right(float("nan"))  #691 (line in Coconut source)
        _coconut_case_item_13 = origin  #692 (line in Coconut source)
        if _coconut.isinstance(v, String) and (v.text == "+inf" or v.text == "-inf") and _coconut.bool():  #692 (line in Coconut source)
            s = _coconut_sentinel  #692 (line in Coconut source)
            return Right(float(s))  #692 (line in Coconut source)
        _coconut_case_item_14 = origin  #693 (line in Coconut source)
        if _coconut.bool():  #693 (line in Coconut source)
            _coconut_case_v_3 = _coconut_sentinel  #693 (line in Coconut source)
            return _mismatch("Double", "Number", _coconut_case_v_3)  #693 (line in Coconut source)
        _coconut_case_item_15 = origin  #694 (line in Coconut source)
        if _coconut.isinstance(v, String) and _coconut.bool():  #694 (line in Coconut source)
            text = v.text  #694 (line in Coconut source)
            return Right(text)  #694 (line in Coconut source)
        _coconut_case_item_16 = origin  #695 (line in Coconut source)
        if _coconut.bool():  #695 (line in Coconut source)
            _coconut_case_v_4 = _coconut_sentinel  #695 (line in Coconut source)
            return _mismatch("Text", "String", _coconut_case_v_4)  #695 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_v_5 = _coconut_sentinel  #696 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_5, int):  #696 (line in Coconut source)
            return _parse_int_type(_coconut_case_origin_5, _coconut_case_v_5)  #696 (line in Coconut source)
        if _coconut.bool():  #697 (line in Coconut source)
            _coconut_case_v_6 = _coconut_sentinel  #697 (line in Coconut source)
            return _parse_union(tp, args, _coconut_case_v_6)  #697 (line in Coconut source)
        if _coconut.isinstance(v, Null):  #698 (line in Coconut source)
            _coconut_case_origin_6 = _coconut_sentinel  #698 (line in Coconut source)
            if _coconut_case_origin_6 is Maybe or _coconut_case_origin_6 is Just:  #698 (line in Coconut source)
                return Right(nothing)  #698 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_v_7 = _coconut_sentinel  #699 (line in Coconut source)
        if _coconut_case_origin_7 is Maybe or _coconut_case_origin_7 is Just:  #704 (line in Coconut source)
            return (fmap)(Just, _parse(args[0] if args else T.Any, _coconut_case_v_7))  #705 (line in Coconut source)
        _coconut_case_item_17 = origin  #708 (line in Coconut source)
        if _coconut.isinstance(v, Object) and _coconut.bool():  #712 (line in Coconut source)
            _coconut_case_items_0 = v.items  #713 (line in Coconut source)
            if len(_coconut_case_items_0) == 1 and ("Left" in _coconut_case_items_0 or "Right" in _coconut_case_items_0):  #713 (line in Coconut source)
                return (_parse_either(args, _coconut_case_items_0))  #715 (line in Coconut source)
        _coconut_case_item_18 = origin  #717 (line in Coconut source)
        if _coconut.bool():  #717 (line in Coconut source)
            return Left(  #717 (line in Coconut source)
                'parsing Either failed, expected an object with a single property "Left" or "Right"')  #718 (line in Coconut source)
        _coconut_case_item_19 = origin  #720 (line in Coconut source)
        if _coconut.isinstance(v, Array) and _coconut.bool():  #724 (line in Coconut source)
            _coconut_case_origin_8 = _coconut_sentinel  #720 (line in Coconut source)
            _coconut_case_elems_0 = v.elems  #725 (line in Coconut source)
            return _parse_array(tp, _coconut_case_origin_8, args, _coconut_case_elems_0)  #725 (line in Coconut source)
        _coconut_case_item_20 = origin  #726 (line in Coconut source)
        if _coconut.bool():  #726 (line in Coconut source)
            _coconut_case_origin_9 = _coconut_case_v_8 = _coconut_sentinel  #726 (line in Coconut source)
            return _mismatch(_type_name(tp), "Array", _coconut_case_v_8)  #726 (line in Coconut source)
        if _coconut.isinstance(v, Object):  #731 (line in Coconut source)
            _coconut_case_origin_10 = _coconut_case_items_1 = _coconut_sentinel  #727 (line in Coconut source)
            if _coconut_case_origin_10 in _MAPPINGS:  #732 (line in Coconut source)
                return _parse_mapping(args, _coconut_case_items_1)  #733 (line in Coconut source)
        # (keys that aren't text are written as an Array of pairs)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #735 (line in Coconut source)
        _coconut_case_item_21 = args  #735 (line in Coconut source)
        if _coconut.isinstance(v, Array) and _coconut.bool():  #739 (line in Coconut source)
            _coconut_case_origin_11 = _coconut_sentinel  #735 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #735 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 2  #735 (line in Coconut source)
            key_tp = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #735 (line in Coconut source)
            value_tp = _coconut_case_item_21[1]  # pyright: ignore[reportGeneralTypeIssues]  #735 (line in Coconut source)
            _coconut_case_elems_1 = v.elems  #739 (line in Coconut source)
            if _coconut_case_origin_11 in _MAPPINGS and key_tp not in (str, int):  #740 (line in Coconut source)
                return (fmap)(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(_coconut_case_elems_1)))  #742 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_case_v_9 = _coconut_sentinel  #743 (line in Coconut source)
        _coconut_case_tp_2 = tp  #743 (line in Coconut source)
        if _coconut_case_origin_12 in _MAPPINGS:  #748 (line in Coconut source)
            return _mismatch(_type_name(_coconut_case_tp_2), "Object", _coconut_case_v_9)  #749 (line in Coconut source)
        _coconut_case_origin_13 = _coconut_case_args_0 = _coconut_case_v_10 = _coconut_sentinel  #750 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_13, Wrapper):  #755 (line in Coconut source)
            return (fmap)(_coconut_case_origin_13, _parse(_wrapped(_coconut_case_origin_13, _coconut_case_args_0), _coconut_case_v_10))  #756 (line in Coconut source)
        _coconut_case_v_11 = _coconut_sentinel  #757 (line in Coconut source)
        _coconut_case_tp_3 = tp  #757 (line in Coconut source)
        if _is_data(_coconut_case_tp_3):  #757 (line in Coconut source)
            return genericParseJSON(defaultOptions, _coconut_case_tp_3, _coconut_case_v_11)  #757 (line in Coconut source)
        _coconut_case_tp_4 = _coconut_sentinel  #758 (line in Coconut source)
        raise TypeError("no FromJSON instance for " + _type_name(_coconut_case_tp_4))  #759 (line in Coconut source)


else:  #651 (line in Coconut source)
    @_coconut_tco  #651 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp, v', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "v": 'Value', "return": 'Either'})  #651 (line in Coconut source)
    def _parse_as(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #651 (line in Coconut source)
        """_parse, given tp's origin and args."""  #651 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #651 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #651 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #651 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #651 (line in Coconut source)
        if not _coconut_match_check_9:  #654 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #654 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #654 (line in Coconut source)
                if (_is_value_type)(_coconut_match_args[0]):  #654 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #654 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #654 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_78  #654 (line in Coconut source)
                    if not _coconut_match_kwargs:  #654 (line in Coconut source)
                        _coconut_match_check_9 = True  #654 (line in Coconut source)
            if _coconut_match_check_9:  #654 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #654 (line in Coconut source)
                v = _coconut_match_set_name_v  #654 (line in Coconut source)

                if (isinstance)(v, origin):  #656 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(v)  #655 (line in Coconut source)
                return _coconut_tail_call_of(_mismatch)(_type_name(origin), origin.__name__, v)  #657 (line in Coconut source)

        if not _coconut_match_check_9:  #659 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #659 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #659 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #659 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #659 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #659 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_79  #659 (line in Coconut source)
                if not _coconut_match_kwargs:  #659 (line in Coconut source)
                    _coconut_match_check_9 = True  #659 (line in Coconut source)
            if _coconut_match_check_9:  #659 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #659 (line in Coconut source)
                args = _coconut_match_set_name_args  #659 (line in Coconut source)
                v = _coconut_match_set_name_v  #659 (line in Coconut source)
                if (defines)(origin, "__parseJSON__"):  #664 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseJSON__"))(v, *args)  #665 (line in Coconut source)
                else:  #664 (line in Coconut source)
                    _coconut_match_check_9 = False  #659 (line in Coconut source)

        if not _coconut_match_check_9:  #666 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #666 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #666 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #666 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #666 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_80  #666 (line in Coconut source)
                if not _coconut_match_kwargs:  #666 (line in Coconut source)
                    _coconut_match_check_9 = True  #666 (line in Coconut source)
            if _coconut_match_check_9:  #666 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #666 (line in Coconut source)
                v = _coconut_match_set_name_v  #666 (line in Coconut source)
                if origin is T.Any or origin is object:  #666 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_plain(v))  #666 (line in Coconut source)
                else:  #666 (line in Coconut source)
                    _coconut_match_check_9 = False  #666 (line in Coconut source)

        if not _coconut_match_check_9:  #667 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #667 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #667 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #667 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #667 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[3]  #667 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, Null):  #667 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_data_fields(_coconut_match_temp_81, Null, 'Null', 0)  #667 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #667 (line in Coconut source)
                        if not _coconut_match_kwargs:  #667 (line in Coconut source)
                            _coconut_match_check_9 = True  #667 (line in Coconut source)
            if _coconut_match_check_9:  #667 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #667 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #667 (line in Coconut source)
                if origin is type(None) or tp is None:  #667 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #667 (line in Coconut source)
                else:  #667 (line in Coconut source)
                    _coconut_match_check_9 = False  #667 (line in Coconut source)

        if not _coconut_match_check_9:  #668 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #668 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #668 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #668 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #668 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #668 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_83  #668 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_84  #668 (line in Coconut source)
                if not _coconut_match_kwargs:  #668 (line in Coconut source)
                    _coconut_match_check_9 = True  #668 (line in Coconut source)
            if _coconut_match_check_9:  #668 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #668 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #668 (line in Coconut source)
                v = _coconut_match_set_name_v  #668 (line in Coconut source)
                if origin is type(None) or tp is None:  #673 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)("()", "Null", v)  #674 (line in Coconut source)
                else:  #673 (line in Coconut source)
                    _coconut_match_check_9 = False  #668 (line in Coconut source)

        if not _coconut_match_check_9:  #675 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #675 (line in Coconut source)
            if _coconut_match_args_len == 4:  #675 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #675 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_args[3]  #675 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_85, Bool):  #675 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_data_fields(_coconut_match_temp_85, Bool, 'Bool', 1)  #675 (line in Coconut source)
                        if _coconut_match_temp_86 is not None:  #675 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_86[0]  #675 (line in Coconut source)
                            if not _coconut_match_kwargs:  #675 (line in Coconut source)
                                _coconut_match_check_9 = True  #675 (line in Coconut source)
            if _coconut_match_check_9:  #675 (line in Coconut source)
                b = _coconut_match_set_name_b  #675 (line in Coconut source)

                return _coconut_tail_call_of(Right)(b)  #675 (line in Coconut source)

        if not _coconut_match_check_9:  #676 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #676 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #676 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #676 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #676 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_87  #676 (line in Coconut source)
                    if not _coconut_match_kwargs:  #676 (line in Coconut source)
                        _coconut_match_check_9 = True  #676 (line in Coconut source)
            if _coconut_match_check_9:  #676 (line in Coconut source)
                v = _coconut_match_set_name_v  #676 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Bool", "Bool", v)  #676 (line in Coconut source)

        if not _coconut_match_check_9:  #677 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #677 (line in Coconut source)
            if _coconut_match_args_len == 4:  #677 (line in Coconut source)
                if _coconut_match_args[0] == int:  #677 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_match_args[3]  #677 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_88, Number):  #677 (line in Coconut source)
                        _coconut_match_temp_89 = _coconut_match_data_fields(_coconut_match_temp_88, Number, 'Number', 1)  #677 (line in Coconut source)
                        if _coconut_match_temp_89 is not None:  #677 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_89[0]  #677 (line in Coconut source)
                            if not _coconut_match_kwargs:  #677 (line in Coconut source)
                                _coconut_match_check_9 = True  #677 (line in Coconut source)
            if _coconut_match_check_9:  #677 (line in Coconut source)
                n = _coconut_match_set_name_n  #677 (line in Coconut source)
                if (isinstance)(n, Scientific):  #682 (line in Coconut source)

                    return _coconut_tail_call_of(_bounded(n).__bind__)(_parse_integral)  #683 (line in Coconut source)
                else:  #682 (line in Coconut source)
                    _coconut_match_check_9 = False  #677 (line in Coconut source)

        if not _coconut_match_check_9:  #684 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #684 (line in Coconut source)
            if _coconut_match_args_len == 4:  #684 (line in Coconut source)
                if _coconut_match_args[0] == int:  #684 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_args[3]  #684 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_90, Number):  #684 (line in Coconut source)
                        _coconut_match_temp_91 = _coconut_match_data_fields(_coconut_match_temp_90, Number, 'Number', 1)  #684 (line in Coconut source)
                        if _coconut_match_temp_91 is not None:  #684 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_91[0]  #684 (line in Coconut source)
                            if not _coconut_match_kwargs:  #684 (line in Coconut source)
                                _coconut_match_check_9 = True  #684 (line in Coconut source)
            if _coconut_match_check_9:  #684 (line in Coconut source)
                n = _coconut_match_set_name_n  #684 (line in Coconut source)
                if (_coconut.isinstance)(n, int) or n.is_integer():  #684 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(int(n))  #684 (line in Coconut source)
                else:  #684 (line in Coconut source)
                    _coconut_match_check_9 = False  #684 (line in Coconut source)

        if not _coconut_match_check_9:  #685 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #685 (line in Coconut source)
            if _coconut_match_args_len == 4:  #685 (line in Coconut source)
                if _coconut_match_args[0] == int:  #685 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_args[3]  #685 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_92, Number):  #685 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_match_data_fields(_coconut_match_temp_92, Number, 'Number', 1)  #685 (line in Coconut source)
                        if _coconut_match_temp_93 is not None:  #685 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_93[0]  #685 (line in Coconut source)
                            if not _coconut_match_kwargs:  #685 (line in Coconut source)
                                _coconut_match_check_9 = True  #685 (line in Coconut source)
            if _coconut_match_check_9:  #685 (line in Coconut source)
                m = _coconut_match_set_name_m  #685 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #685 (line in Coconut source)
                    f"parsing Int failed, unexpected floating number {m}")  #686 (line in Coconut source)

        if not _coconut_match_check_9:  #688 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #688 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #688 (line in Coconut source)
                if _coconut_match_args[0] == int:  #688 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #688 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_94  #688 (line in Coconut source)
                    if not _coconut_match_kwargs:  #688 (line in Coconut source)
                        _coconut_match_check_9 = True  #688 (line in Coconut source)
            if _coconut_match_check_9:  #688 (line in Coconut source)
                v = _coconut_match_set_name_v  #688 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Int", "Number", v)  #688 (line in Coconut source)

        if not _coconut_match_check_9:  #689 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #689 (line in Coconut source)
            if _coconut_match_args_len == 4:  #689 (line in Coconut source)
                if _coconut_match_args[0] == float:  #689 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_args[3]  #689 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_95, Number):  #689 (line in Coconut source)
                        _coconut_match_temp_96 = _coconut_match_data_fields(_coconut_match_temp_95, Number, 'Number', 1)  #689 (line in Coconut source)
                        if _coconut_match_temp_96 is not None:  #689 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_96[0]  #689 (line in Coconut source)
                            if not _coconut_match_kwargs:  #689 (line in Coconut source)
                                _coconut_match_check_9 = True  #689 (line in Coconut source)
            if _coconut_match_check_9:  #689 (line in Coconut source)
                f = _coconut_match_set_name_f  #689 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(f))  #689 (line in Coconut source)


        if not _coconut_match_check_9:  #691 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #691 (line in Coconut source)
            if _coconut_match_args_len == 4:  #691 (line in Coconut source)
                if _coconut_match_args[0] == float:  #691 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_args[3]  #691 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_97, Null):  #691 (line in Coconut source)
                        _coconut_match_temp_98 = _coconut_match_data_fields(_coconut_match_temp_97, Null, 'Null', 0)  #691 (line in Coconut source)
                        if _coconut_match_temp_98 is not None:  #691 (line in Coconut source)
                            if not _coconut_match_kwargs:  #691 (line in Coconut source)
                                _coconut_match_check_9 = True  #691 (line in Coconut source)
            if _coconut_match_check_9:  #691 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float("nan"))  #691 (line in Coconut source)

        if not _coconut_match_check_9:  #692 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #692 (line in Coconut source)
            if _coconut_match_args_len == 4:  #692 (line in Coconut source)
                if _coconut_match_args[0] == float:  #692 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_args[3]  #692 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_99, String):  #692 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut_match_data_fields(_coconut_match_temp_99, String, 'String', 1)  #692 (line in Coconut source)
                        if _coconut_match_temp_100 is not None:  #692 (line in Coconut source)
                            _coconut_match_set_name_s = _coconut_match_temp_100[0]  #692 (line in Coconut source)
                            _coconut_match_temp_101 = _coconut_match_temp_100[0]  #692 (line in Coconut source)
                            if not _coconut_match_kwargs:  #692 (line in Coconut source)
                                _coconut_match_check_9 = True  #692 (line in Coconut source)
            if _coconut_match_check_9:  #692 (line in Coconut source)
                _coconut_match_check_9 = False  #692 (line in Coconut source)
                if not _coconut_match_check_9:  #692 (line in Coconut source)
                    if _coconut_match_temp_101 == "+inf":  #692 (line in Coconut source)
                        _coconut_match_check_9 = True  #692 (line in Coconut source)

                if not _coconut_match_check_9:  #692 (line in Coconut source)
                    if _coconut_match_temp_101 == "-inf":  #692 (line in Coconut source)
                        _coconut_match_check_9 = True  #692 (line in Coconut source)

            if _coconut_match_check_9:  #692 (line in Coconut source)
                s = _coconut_match_set_name_s  #692 (line in Coconut source)

                return _coconut_tail_call_of(Right)(float(s))  #692 (line in Coconut source)

        if not _coconut_match_check_9:  #693 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #693 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #693 (line in Coconut source)
                if _coconut_match_args[0] == float:  #693 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #693 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_102  #693 (line in Coconut source)
                    if not _coconut_match_kwargs:  #693 (line in Coconut source)
                        _coconut_match_check_9 = True  #693 (line in Coconut source)
            if _coconut_match_check_9:  #693 (line in Coconut source)
                v = _coconut_match_set_name_v  #693 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Double", "Number", v)  #693 (line in Coconut source)

        if not _coconut_match_check_9:  #694 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #694 (line in Coconut source)
            if _coconut_match_args_len == 4:  #694 (line in Coconut source)
                if _coconut_match_args[0] == str:  #694 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_args[3]  #694 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_103, String):  #694 (line in Coconut source)
                        _coconut_match_temp_104 = _coconut_match_data_fields(_coconut_match_temp_103, String, 'String', 1)  #694 (line in Coconut source)
                        if _coconut_match_temp_104 is not None:  #694 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_104[0]  #694 (line in Coconut source)
                            if not _coconut_match_kwargs:  #694 (line in Coconut source)
                                _coconut_match_check_9 = True  #694 (line in Coconut source)
            if _coconut_match_check_9:  #694 (line in Coconut source)
                text = _coconut_match_set_name_text  #694 (line in Coconut source)

                return _coconut_tail_call_of(Right)(text)  #694 (line in Coconut source)

        if not _coconut_match_check_9:  #695 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #695 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #695 (line in Coconut source)
                if _coconut_match_args[0] == str:  #695 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #695 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_105  #695 (line in Coconut source)
                    if not _coconut_match_kwargs:  #695 (line in Coconut source)
                        _coconut_match_check_9 = True  #695 (line in Coconut source)
            if _coconut_match_check_9:  #695 (line in Coconut source)
                v = _coconut_match_set_name_v  #695 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)("Text", "String", v)  #695 (line in Coconut source)

        if not _coconut_match_check_9:  #696 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #696 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #696 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #696 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #696 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_106  #696 (line in Coconut source)
                if not _coconut_match_kwargs:  #696 (line in Coconut source)
                    _coconut_match_check_9 = True  #696 (line in Coconut source)
            if _coconut_match_check_9:  #696 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #696 (line in Coconut source)
                v = _coconut_match_set_name_v  #696 (line in Coconut source)
                if (_is_subclass)(origin, int):  #696 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_int_type)(origin, v)  #696 (line in Coconut source)
                else:  #696 (line in Coconut source)
                    _coconut_match_check_9 = False  #696 (line in Coconut source)

        if not _coconut_match_check_9:  #697 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #697 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #697 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #697 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #697 (line in Coconut source)
                    _coconut_match_temp_108 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #697 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #697 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_107  #697 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_108  #697 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_109  #697 (line in Coconut source)
                    if not _coconut_match_kwargs:  #697 (line in Coconut source)
                        _coconut_match_check_9 = True  #697 (line in Coconut source)
            if _coconut_match_check_9:  #697 (line in Coconut source)
                args = _coconut_match_set_name_args  #697 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #697 (line in Coconut source)
                v = _coconut_match_set_name_v  #697 (line in Coconut source)

                return _coconut_tail_call_of(_parse_union)(tp, args, v)  #697 (line in Coconut source)

        if not _coconut_match_check_9:  #698 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #698 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #698 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #698 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[3]  #698 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_110, Null):  #698 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_data_fields(_coconut_match_temp_110, Null, 'Null', 0)  #698 (line in Coconut source)
                    if _coconut_match_temp_111 is not None:  #698 (line in Coconut source)
                        if not _coconut_match_kwargs:  #698 (line in Coconut source)
                            _coconut_match_check_9 = True  #698 (line in Coconut source)
            if _coconut_match_check_9:  #698 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #698 (line in Coconut source)
                if origin is Maybe or origin is Just:  #698 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #698 (line in Coconut source)
                else:  #698 (line in Coconut source)
                    _coconut_match_check_9 = False  #698 (line in Coconut source)

        if not _coconut_match_check_9:  #699 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #699 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #699 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #699 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #699 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #699 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_112  #699 (line in Coconut source)
                if not _coconut_match_kwargs:  #699 (line in Coconut source)
                    _coconut_match_check_9 = True  #699 (line in Coconut source)
            if _coconut_match_check_9:  #699 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #699 (line in Coconut source)
                args = _coconut_match_set_name_args  #699 (line in Coconut source)
                v = _coconut_match_set_name_v  #699 (line in Coconut source)
                if origin is Maybe or origin is Just:  #704 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Just, _parse(args[0] if args else T.Any, v))  #705 (line in Coconut source)
                else:  #704 (line in Coconut source)
                    _coconut_match_check_9 = False  #699 (line in Coconut source)

        if not _coconut_match_check_9:  #708 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #708 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("args" not in _coconut_match_kwargs):  #708 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #708 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #708 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[3]  #708 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_113, Object):  #708 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_data_fields(_coconut_match_temp_113, Object, 'Object', 1)  #708 (line in Coconut source)
                        if _coconut_match_temp_114 is not None:  #708 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_114[0]  #708 (line in Coconut source)
                            if not _coconut_match_kwargs:  #708 (line in Coconut source)
                                _coconut_match_check_9 = True  #708 (line in Coconut source)
            if _coconut_match_check_9:  #708 (line in Coconut source)
                args = _coconut_match_set_name_args  #708 (line in Coconut source)
                items = _coconut_match_set_name_items  #708 (line in Coconut source)
                if len(items) == 1 and ("Left" in items or "Right" in items):  #713 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_either)(args, items)  #715 (line in Coconut source)
                else:  #713 (line in Coconut source)
                    _coconut_match_check_9 = False  #708 (line in Coconut source)

        if not _coconut_match_check_9:  #717 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #717 (line in Coconut source)
            if _coconut_match_args_len == 4:  #717 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #717 (line in Coconut source)
                    if not _coconut_match_kwargs:  #717 (line in Coconut source)
                        _coconut_match_check_9 = True  #717 (line in Coconut source)
            if _coconut_match_check_9:  #717 (line in Coconut source)

                return _coconut_tail_call_of(Left)(  #717 (line in Coconut source)
                    'parsing Either failed, expected an object with a single property "Left" or "Right"')  #718 (line in Coconut source)

        if not _coconut_match_check_9:  #720 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #720 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("tp" not in _coconut_match_kwargs):  #720 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #720 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #720 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #720 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[2]  #720 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[3]  #720 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_115, Array):  #720 (line in Coconut source)
                        _coconut_match_temp_116 = _coconut_match_data_fields(_coconut_match_temp_115, Array, 'Array', 1)  #720 (line in Coconut source)
                        if _coconut_match_temp_116 is not None:  #720 (line in Coconut source)
                            _coconut_match_set_name_elems = _coconut_match_temp_116[0]  #720 (line in Coconut source)
                            if not _coconut_match_kwargs:  #720 (line in Coconut source)
                                _coconut_match_check_9 = True  #720 (line in Coconut source)
            if _coconut_match_check_9:  #720 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #720 (line in Coconut source)
                args = _coconut_match_set_name_args  #720 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #720 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #720 (line in Coconut source)

                return _coconut_tail_call_of(_parse_array)(tp, origin, args, elems)  #725 (line in Coconut source)

        if not _coconut_match_check_9:  #726 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #726 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #726 (line in Coconut source)
                if (_is_array_type)(_coconut_match_args[0]):  #726 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #726 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #726 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #726 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_117  #726 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_118  #726 (line in Coconut source)
                    if not _coconut_match_kwargs:  #726 (line in Coconut source)
                        _coconut_match_check_9 = True  #726 (line in Coconut source)
            if _coconut_match_check_9:  #726 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #726 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #726 (line in Coconut source)
                v = _coconut_match_set_name_v  #726 (line in Coconut source)

                return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Array", v)  #726 (line in Coconut source)

        if not _coconut_match_check_9:  #727 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #727 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #727 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #727 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #727 (line in Coconut source)
                _coconut_match_temp_119 = _coconut_match_args[3]  #727 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_119, Object):  #727 (line in Coconut source)
                    _coconut_match_temp_120 = _coconut_match_data_fields(_coconut_match_temp_119, Object, 'Object', 1)  #727 (line in Coconut source)
                    if _coconut_match_temp_120 is not None:  #727 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_120[0]  #727 (line in Coconut source)
                        if not _coconut_match_kwargs:  #727 (line in Coconut source)
                            _coconut_match_check_9 = True  #727 (line in Coconut source)
            if _coconut_match_check_9:  #727 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #727 (line in Coconut source)
                args = _coconut_match_set_name_args  #727 (line in Coconut source)
                items = _coconut_match_set_name_items  #727 (line in Coconut source)
                if origin in _MAPPINGS:  #732 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_mapping)(args, items)  #733 (line in Coconut source)

                else:  #732 (line in Coconut source)
                    _coconut_match_check_9 = False  #727 (line in Coconut source)

        if not _coconut_match_check_9:  #735 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #735 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("origin" not in _coconut_match_kwargs):  #735 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #735 (line in Coconut source)
                _coconut_match_temp_121 = _coconut_match_args[1]  #735 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[3]  #735 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_121, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_121, _coconut.list) or _coconut.isinstance(_coconut_match_temp_121, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_121, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_121) == 2) and (  #735 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_122, Array)):  #738 (line in Coconut source)
                    _coconut_match_set_name_key_tp = _coconut_match_temp_121[0]  #735 (line in Coconut source)
                    _coconut_match_set_name_value_tp = _coconut_match_temp_121[1]  #735 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_data_fields(_coconut_match_temp_122, Array, 'Array', 1)  #735 (line in Coconut source)
                    if _coconut_match_temp_123 is not None:  #735 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_123[0]  #735 (line in Coconut source)
                        if not _coconut_match_kwargs:  #735 (line in Coconut source)
                            _coconut_match_check_9 = True  #735 (line in Coconut source)
            if _coconut_match_check_9:  #735 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #735 (line in Coconut source)
                key_tp = _coconut_match_set_name_key_tp  #735 (line in Coconut source)
                value_tp = _coconut_match_set_name_value_tp  #735 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #735 (line in Coconut source)
                if origin in _MAPPINGS and key_tp not in (str, int):  #740 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_121, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_121, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_121, _coconut.str_like_types)):  #735 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (key_tp, value_tp), _, Array(elems), if origin in _MAPPINGS and key_tp not in (str, int))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #735 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(dict, _parse(T.List[T.Tuple[key_tp, value_tp]], Array(elems)))  #742 (line in Coconut source)
                else:  #740 (line in Coconut source)
                    _coconut_match_check_9 = False  #735 (line in Coconut source)

        if not _coconut_match_check_9:  #743 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #743 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #743 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #743 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #743 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #743 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_124  #743 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_125  #743 (line in Coconut source)
                if not _coconut_match_kwargs:  #743 (line in Coconut source)
                    _coconut_match_check_9 = True  #743 (line in Coconut source)
            if _coconut_match_check_9:  #743 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #743 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #743 (line in Coconut source)
                v = _coconut_match_set_name_v  #743 (line in Coconut source)
                if origin in _MAPPINGS:  #748 (line in Coconut source)

                    return _coconut_tail_call_of(_mismatch)(_type_name(tp), "Object", v)  #749 (line in Coconut source)
                else:  #748 (line in Coconut source)
                    _coconut_match_check_9 = False  #743 (line in Coconut source)

        if not _coconut_match_check_9:  #750 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #750 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #750 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #750 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #750 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #750 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_126  #750 (line in Coconut source)
                if not _coconut_match_kwargs:  #750 (line in Coconut source)
                    _coconut_match_check_9 = True  #750 (line in Coconut source)
            if _coconut_match_check_9:  #750 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #750 (line in Coconut source)
                args = _coconut_match_set_name_args  #750 (line in Coconut source)
                v = _coconut_match_set_name_v  #750 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #755 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin, _parse(_wrapped(origin, args), v))  #756 (line in Coconut source)
                else:  #755 (line in Coconut source)
                    _coconut_match_check_9 = False  #750 (line in Coconut source)

        if not _coconut_match_check_9:  #757 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #757 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("v" in _coconut_match_kwargs)):  #757 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #757 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("v")  #757 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_127  #757 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_128  #757 (line in Coconut source)
                if not _coconut_match_kwargs:  #757 (line in Coconut source)
                    _coconut_match_check_9 = True  #757 (line in Coconut source)
            if _coconut_match_check_9:  #757 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #757 (line in Coconut source)
                v = _coconut_match_set_name_v  #757 (line in Coconut source)
                if _is_data(tp):  #757 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseJSON)(defaultOptions, tp, v)  #757 (line in Coconut source)
                else:  #757 (line in Coconut source)
                    _coconut_match_check_9 = False  #757 (line in Coconut source)

        if not _coconut_match_check_9:  #758 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #758 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("tp" not in _coconut_match_kwargs):  #758 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[2]  #758 (line in Coconut source)
                if not _coconut_match_kwargs:  #758 (line in Coconut source)
                    _coconut_match_check_9 = True  #758 (line in Coconut source)
            if _coconut_match_check_9:  #758 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #758 (line in Coconut source)

                raise TypeError("no FromJSON instance for " + _type_name(tp))  #759 (line in Coconut source)



        if _coconut_match_check_9 is False:  #651 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_as', _coconut_match_args, _coconut_match_kwargs)  #651 (line in Coconut source)




def _is_subclass(origin: T.Any, cls: type) -> bool:  #762 (line in Coconut source)
    return ((_coconut.isinstance)(origin, type) and (issubclass)(origin, cls))  #763 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #762 (line in Coconut source)


def _wrapped(newtype: T.Any, args: T.Tuple[T.Any, ...]) -> T.Any:  #767 (line in Coconut source)
    """The type that a newtype wraps."""  #768 (line in Coconut source)
    return (  #769 (line in Coconut source)
        (next)(  #772 (line in Coconut source)
        (iter)(  #771 (line in Coconut source)
        field_types(newtype, args).values())))  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #767 (line in Coconut source)


def _is_data(tp: T.Any) -> bool:  #776 (line in Coconut source)
    """Whether tp is a data type or a union."""  #777 (line in Coconut source)
    _coconut_where_origin_2 = type_parts(tp)[0]  #781 (line in Coconut source)


    return (  #778 (line in Coconut source)
        (hasattr)(_coconut_where_origin_2, "_fields") or (_coconut.isinstance)(_coconut_where_origin_2, type) and bool(_cases(_coconut_where_origin_2)))  #779 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_data)  #776 (line in Coconut source)


if TYPE_CHECKING:  #784 (line in Coconut source)
    @_coconut_tco  #784 (line in Coconut source)
    def _bounded(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _coconut.Union[int, float, Scientific]]:  #784 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #784 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #787 (line in Coconut source)
        if _coconut.isinstance(n, Scientific):  #787 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Scientific)(n))[1]  #787 (line in Coconut source)
            if abs(e) > 1024:  #787 (line in Coconut source)
                return Left(  #787 (line in Coconut source)
                    f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #788 (line in Coconut source)
        return Right(n)  #790 (line in Coconut source)


else:  #784 (line in Coconut source)
    @_coconut_tco  #784 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _coconut.Union[int, float, Scientific]]'})  #784 (line in Coconut source)
    def _bounded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #784 (line in Coconut source)
        """n, unless it's one that would take up a lot of memory as an int or a Fraction."""  #784 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #784 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #784 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #784 (line in Coconut source)
        if not _coconut_match_check_10:  #787 (line in Coconut source)
            if _coconut_match_args_len == 1:  #787 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[0]  #787 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_129, Scientific if TYPE_CHECKING or _coconut_type(Scientific) is _coconut_type else _coconut_checkable(Scientific)):  #787 (line in Coconut source)
                    _coconut_match_temp_130 = _coconut_match_fields(_coconut_match_temp_129, Scientific, 'Scientific', 2)  # type: _coconut_matched_fields  #787 (line in Coconut source)
                    if _coconut_match_temp_130 is not None:  #787 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_130[1]  #787 (line in Coconut source)
                        if not _coconut_match_kwargs:  #787 (line in Coconut source)
                            _coconut_match_check_10 = True  #787 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_130 is None:  #787 (line in Coconut source)
                        _coconut_match_check_10 = None  #787 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_129, Scientific, 'Scientific', 2, ())  #787 (line in Coconut source)
            if _coconut_match_check_10:  #787 (line in Coconut source)
                e = _coconut_match_set_name_e  #787 (line in Coconut source)
                if abs(e) > 1024:  #787 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #787 (line in Coconut source)
                        f"found a number with exponent {e}, but it must not be greater than 1024 (or less than -1024)")  #788 (line in Coconut source)
                else:  #787 (line in Coconut source)
                    _coconut_match_check_10 = False  #787 (line in Coconut source)

        if not _coconut_match_check_10:  #790 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #790 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #790 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_131  #790 (line in Coconut source)
                if not _coconut_match_kwargs:  #790 (line in Coconut source)
                    _coconut_match_check_10 = True  #790 (line in Coconut source)
            if _coconut_match_check_10:  #790 (line in Coconut source)
                n = _coconut_match_set_name_n  #790 (line in Coconut source)

                return _coconut_tail_call_of(Right)(n)  #790 (line in Coconut source)



        if not _coconut_match_check_10:  #784 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bounded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_2)  #784 (line in Coconut source)




@_coconut_tco  #793 (line in Coconut source)
def _parse_integral(n: T.Any) -> Either:  #793 (line in Coconut source)
    if isInteger(n):  #795 (line in Coconut source)
        return _coconut_tail_call_of(Right)(int(n))  #794 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"parsing Int failed, unexpected floating number {n}")  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_integral)  #793 (line in Coconut source)


if TYPE_CHECKING:  #800 (line in Coconut source)
    @_coconut_tco  #800 (line in Coconut source)
    def _exact(n: _coconut.typing.Union[int, float, Scientific]) -> Either[str, _Fraction]:  #800 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #800 (line in Coconut source)

        _coconut_case_instance_6 = _coconut.instance_of(Scientific, _coconut.typing.cast(Scientific, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #803 (line in Coconut source)
        if _coconut.is_instance(n, _coconut_case_instance_6):  #803 (line in Coconut source)
            _coconut_case_n_4 = n  #803 (line in Coconut source)
            return (fmap)(_Fraction, _bounded(_coconut_case_n_4))  #803 (line in Coconut source)
        return Right(_Fraction(str(n)))  #804 (line in Coconut source)


else:  #800 (line in Coconut source)
    @_coconut_tco  #800 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": '_coconut.typing.Union[int, float, Scientific]', "return": 'Either[str, _Fraction]'})  #800 (line in Coconut source)
    def _exact(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #800 (line in Coconut source)
        """n as it's written, so that 0.1 is a tenth."""  #800 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #800 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #800 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #800 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #800 (line in Coconut source)
        if not _coconut_match_check_11:  #803 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #803 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #803 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #803 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_132, Scientific):  #803 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_132  #803 (line in Coconut source)
                    if not _coconut_match_kwargs:  #803 (line in Coconut source)
                        _coconut_match_check_11 = True  #803 (line in Coconut source)
            if _coconut_match_check_11:  #803 (line in Coconut source)
                n = _coconut_match_set_name_n  #803 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_Fraction, _bounded(n))  #803 (line in Coconut source)

        if not _coconut_match_check_11:  #804 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #804 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #804 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #804 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_133  #804 (line in Coconut source)
                if not _coconut_match_kwargs:  #804 (line in Coconut source)
                    _coconut_match_check_11 = True  #804 (line in Coconut source)
            if _coconut_match_check_11:  #804 (line in Coconut source)
                n = _coconut_match_set_name_n  #804 (line in Coconut source)

                return _coconut_tail_call_of(Right)(_Fraction(str(n)))  #804 (line in Coconut source)



        if _coconut_match_check_11 is False:  #800 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _exact', _coconut_match_args, _coconut_match_kwargs)  #800 (line in Coconut source)




@_coconut_tco  #807 (line in Coconut source)
def _parse_int_type(tp: T.Any, v: Value) -> Either:  #807 (line in Coconut source)
    """Natural, or one of the sized integers of Data.Int and Data.Word."""  #808 (line in Coconut source)
    return _coconut_tail_call_of(_parse(int, v).__bind__)(lambda n:  #809 (line in Coconut source)
        (lambda x: (  #810 (line in Coconut source)
            Right(x) if x is not None and int(x) == n  #811 (line in Coconut source)
            else Left(f"parsing {tp.__name__} failed, value is out of range: {n}")))(  #812 (line in Coconut source)
        (safe_call(tp, n)).result_or(None)))  #810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_int_type)  #807 (line in Coconut source)


@_coconut_tco  #817 (line in Coconut source)
def _parse_union(tp: T.Any, args: T.Tuple[T.Any, ...], v: Value) -> Either:  #817 (line in Coconut source)
    """The first type that v can be, or else the error of the one that got the furthest into it."""  #818 (line in Coconut source)
    _coconut_where_results_0 = reiterable((_parse(a, v) for a in args))  #828 (line in Coconut source)
    _coconut_where_others_0 = [a for a in args if a is not type(None)]  #829 (line in Coconut source)


    if (__coconut_none_coalesce_2__ := next((r for r in _coconut_where_results_0 if (isinstance)(r, Right)), None)) is None:  #819 (line in Coconut source)
        return _coconut_tail_call_of(Left)(max(  #819 (line in Coconut source)
            (r.x for r in _coconut_where_results_0 if r.x.startswith((".", "["))),  #820 (line in Coconut source)
            key=lambda msg: len(_split_path(msg)[0]),  #821 (line in Coconut source)
            default=(  #822 (line in Coconut source)
                # (of an A?, A's error says more)
                _parse(_coconut_where_others_0[0], v).x if len(_coconut_where_others_0) == 1  #824 (line in Coconut source)
                else f"parsing {_type_name(tp)} failed, no alternative matched {_value_type_name(v)}")))  #825 (line in Coconut source)
    return __coconut_none_coalesce_2__  #819 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_union)  #817 (line in Coconut source)


@_coconut_tco  #832 (line in Coconut source)
def _parse_either(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #832 (line in Coconut source)
    if "Left" in items:  #834 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Left, _at('.Left', _parse(args[0] if args else T.Any, items["Left"])))  #833 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Right,  #837 (line in Coconut source)
        _at(  #835 (line in Coconut source)
            '.Right', _parse(args[1] if len(args) > 1 else T.Any, items["Right"])))  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_either)  #832 (line in Coconut source)


_SEQUENCES = (list, _abc.Sequence, _abc.Iterable)  #841 (line in Coconut source)
_SETS = (frozenset, set, _abc.Set)  #842 (line in Coconut source)
_MAPPINGS = (dict, _abc.Mapping, frozendict)  #843 (line in Coconut source)


if TYPE_CHECKING:  #846 (line in Coconut source)
    @_coconut_tco  #846 (line in Coconut source)
    def _parse_array(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...], elems: T.Tuple[Value, ...]) -> Either:  #846 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #846 (line in Coconut source)

        _coconut_case_item_22 = origin  #855 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #855 (line in Coconut source)
        _coconut_case_item_23 = args  #855 (line in Coconut source)
        if _coconut.bool():  #855 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, _coconut.abc.Sequence)  #855 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_23) == 2  #855 (line in Coconut source)
            _coconut_case_item_24 = _coconut_case_item_23[1]  # pyright: ignore[reportGeneralTypeIssues]  #855 (line in Coconut source)
            elem_tp = _coconut_case_item_23[0]  # pyright: ignore[reportGeneralTypeIssues]  #855 (line in Coconut source)
            return ((fmap)(tuple, _parse_elems([elem_tp,] * len(elems), elems)))  #856 (line in Coconut source)
        _coconut_case_item_25 = origin  #858 (line in Coconut source)
        if _coconut.bool():  #858 (line in Coconut source)
            if args and len(args) != len(elems):  #858 (line in Coconut source)
                return Left(  #858 (line in Coconut source)
                    f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #859 (line in Coconut source)
        _coconut_case_item_26 = origin  #861 (line in Coconut source)
        if _coconut.bool():  #862 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #861 (line in Coconut source)
            return ((fmap)(tuple, _parse_elems(list(_coconut_case_args_1) or [T.Any,] * len(elems), elems)))  #862 (line in Coconut source)
        return (fmap)(  #864 (line in Coconut source)
            origin  #870 (line in Coconut source)
            if origin in (list, frozenset, set)  #871 (line in Coconut source)
            else list  #872 (line in Coconut source)
            if origin in _SEQUENCES  #873 (line in Coconut source)
            else frozenset,  #874 (line in Coconut source)
            _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #869 (line in Coconut source)


else:  #846 (line in Coconut source)
    @_coconut_tco  #846 (line in Coconut source)
    @_coconut_match_params('1 tp, origin, args, elems', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "elems": 'T.Tuple[Value, ...]', "return": 'Either'})  #846 (line in Coconut source)
    def _parse_array(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #846 (line in Coconut source)
        """Parse the elements of an Array at tp, whose origin and args are given."""  #846 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #846 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #846 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #846 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #846 (line in Coconut source)
        # a homogeneous tuple, T.Tuple[A, ...]
        if not _coconut_match_check_12:  #855 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #855 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #855 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #855 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_match_args[2]  #855 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #855 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_134, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_134, _coconut.list) or _coconut.isinstance(_coconut_match_temp_134, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_134, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_134) == 2) and (_coconut_match_temp_134[1] == Ellipsis):  #855 (line in Coconut source)
                        _coconut_match_set_name_elem_tp = _coconut_match_temp_134[0]  #855 (line in Coconut source)
                        _coconut_match_set_name_elems = _coconut_match_temp_135  #855 (line in Coconut source)
                        if not _coconut_match_kwargs:  #855 (line in Coconut source)
                            _coconut_match_check_12 = True  #855 (line in Coconut source)
            if _coconut_match_check_12:  #855 (line in Coconut source)
                elem_tp = _coconut_match_set_name_elem_tp  #855 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #855 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_134, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_134, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_134, _coconut.str_like_types)):  #855 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, ==tuple, (elem_tp, ==Ellipsis), elems)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #855 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems([elem_tp,] * len(elems), elems))  #856 (line in Coconut source)

        if not _coconut_match_check_12:  #858 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #858 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #858 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #858 (line in Coconut source)
                    _coconut_match_temp_136 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #858 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #858 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_136  #858 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_137  #858 (line in Coconut source)
                    if not _coconut_match_kwargs:  #858 (line in Coconut source)
                        _coconut_match_check_12 = True  #858 (line in Coconut source)
            if _coconut_match_check_12:  #858 (line in Coconut source)
                args = _coconut_match_set_name_args  #858 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #858 (line in Coconut source)
                if args and len(args) != len(elems):  #858 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #858 (line in Coconut source)
                        f"parsing {len(args)}-tuple failed, expected an array of length {len(args)}, but encountered an array of length {len(elems)}")  #859 (line in Coconut source)
                else:  #858 (line in Coconut source)
                    _coconut_match_check_12 = False  #858 (line in Coconut source)

        if not _coconut_match_check_12:  #861 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #861 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #861 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #861 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #861 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #861 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_138  #861 (line in Coconut source)
                    _coconut_match_set_name_elems = _coconut_match_temp_139  #861 (line in Coconut source)
                    if not _coconut_match_kwargs:  #861 (line in Coconut source)
                        _coconut_match_check_12 = True  #861 (line in Coconut source)
            if _coconut_match_check_12:  #861 (line in Coconut source)
                args = _coconut_match_set_name_args  #861 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #861 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_elems(list(args) or [T.Any,] * len(elems), elems))  #862 (line in Coconut source)

        if not _coconut_match_check_12:  #864 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #864 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("elems" in _coconut_match_kwargs)):  #864 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #864 (line in Coconut source)
                _coconut_match_temp_141 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #864 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("elems")  #864 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_140  #864 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_141  #864 (line in Coconut source)
                _coconut_match_set_name_elems = _coconut_match_temp_142  #864 (line in Coconut source)
                if not _coconut_match_kwargs:  #864 (line in Coconut source)
                    _coconut_match_check_12 = True  #864 (line in Coconut source)
            if _coconut_match_check_12:  #864 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #864 (line in Coconut source)
                args = _coconut_match_set_name_args  #864 (line in Coconut source)
                elems = _coconut_match_set_name_elems  #864 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #869 (line in Coconut source)
                    origin  #870 (line in Coconut source)
                    if origin in (list, frozenset, set)  #871 (line in Coconut source)
                    else list  #872 (line in Coconut source)
                    if origin in _SEQUENCES  #873 (line in Coconut source)
                    else frozenset,  #874 (line in Coconut source)
                    _parse_elems([args[0] if args else T.Any,] * len(elems), elems))  #869 (line in Coconut source)



        if _coconut_match_check_12 is False:  #846 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_array', _coconut_match_args, _coconut_match_kwargs)  #846 (line in Coconut source)




@_coconut_tco  #878 (line in Coconut source)
def _parse_elems(tps: T.List[T.Any], elems: _coconut.typing.Sequence[Value]) -> Either:  #878 (line in Coconut source)
    return _coconut_tail_call_of(_sequence)((_at(f"[{i}]", _parse(tp, e)) for i, (tp, e) in enumerate(zip(tps, elems))))  #879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_elems)  #878 (line in Coconut source)


if TYPE_CHECKING:  #882 (line in Coconut source)
    @_coconut_tco  #882 (line in Coconut source)
    def fromJSONKey(tp: T.Any, key: str) -> Either:  #882 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #882 (line in Coconut source)

        _coconut_case_tp_5 = tp  #890 (line in Coconut source)
        if (defines)(type_parts(_coconut_case_tp_5)[0], "__parseJSONKey__"):  #893 (line in Coconut source)
            return method(type_parts(_coconut_case_tp_5)[0], "__parseJSONKey__")(key)  #894 (line in Coconut source)
        _coconut_case_item_27 = tp  #895 (line in Coconut source)
        if _coconut.bool():  #895 (line in Coconut source)
            return {"true": Right(True), "false": Right(False)}.get(  #895 (line in Coconut source)
                key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #896 (line in Coconut source)
        _coconut_case_tp_6 = _coconut_sentinel  #898 (line in Coconut source)
        if (_is_subclass)(_coconut_case_tp_6, int) or _coconut_case_tp_6 is float:  #898 (line in Coconut source)
            return (((fmap)(Right,  #900 (line in Coconut source)
                safe_call(_coconut_case_tp_6, key)))  #899 (line in Coconut source)
                .result_or(  #901 (line in Coconut source)
                    Left(  #902 (line in Coconut source)
                        f"parsing {_haskell_names.get(_coconut_case_tp_6, _coconut_case_tp_6.__name__)} failed, could not parse key {key!r}")))  #903 (line in Coconut source)
        _coconut_case_tp_7 = _coconut_sentinel  #907 (line in Coconut source)
        if (_is_subclass)(type_parts(_coconut_case_tp_7)[0], Wrapper):  #907 (line in Coconut source)
            return ((fmap)(type_parts(_coconut_case_tp_7)[0], fromJSONKey(_wrapped(*type_parts(_coconut_case_tp_7)), key)))  #908 (line in Coconut source)
        _coconut_case_tp_8 = _coconut_sentinel  #910 (line in Coconut source)
        if _is_data(_coconut_case_tp_8):  #910 (line in Coconut source)
            return _parse(_coconut_case_tp_8, String(key))  #910 (line in Coconut source)
        return Right(key)  #911 (line in Coconut source)


else:  #882 (line in Coconut source)
    @_coconut_tco  #882 (line in Coconut source)
    @_coconut_match_params('0 tp, key', {"tp": 'T.Any', "key": 'str', "return": 'Either'})  #882 (line in Coconut source)
    def fromJSONKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #882 (line in Coconut source)
        """
    fromJSONKey :: FromJSONKey a => FromJSONKeyFunction a
    -- here, parses the text of an Object's key at type tp, giving Right(the
    --  key) or Left(an error message). A type can parse its own with a
    --  static __parseJSONKey__.
    """  #882 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #882 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #882 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #882 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #882 (line in Coconut source)
        if not _coconut_match_check_13:  #890 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #890 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #890 (line in Coconut source)
                _coconut_match_temp_143 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #890 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #890 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_143  #890 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_144  #890 (line in Coconut source)
                if not _coconut_match_kwargs:  #890 (line in Coconut source)
                    _coconut_match_check_13 = True  #890 (line in Coconut source)
            if _coconut_match_check_13:  #890 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #890 (line in Coconut source)
                key = _coconut_match_set_name_key  #890 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__parseJSONKey__"):  #893 (line in Coconut source)

                    return _coconut_tail_call_of(method(type_parts(tp)[0], "__parseJSONKey__"))(key)  #894 (line in Coconut source)
                else:  #893 (line in Coconut source)
                    _coconut_match_check_13 = False  #890 (line in Coconut source)

        if not _coconut_match_check_13:  #895 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #895 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #895 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #895 (line in Coconut source)
                    _coconut_match_temp_145 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #895 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_145  #895 (line in Coconut source)
                    if not _coconut_match_kwargs:  #895 (line in Coconut source)
                        _coconut_match_check_13 = True  #895 (line in Coconut source)
            if _coconut_match_check_13:  #895 (line in Coconut source)
                key = _coconut_match_set_name_key  #895 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(  #895 (line in Coconut source)
                    key, Left(f"parsing Bool failed, cannot parse key {key!r} into Bool"))  #896 (line in Coconut source)

        if not _coconut_match_check_13:  #898 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #898 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #898 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #898 (line in Coconut source)
                _coconut_match_temp_147 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #898 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_146  #898 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_147  #898 (line in Coconut source)
                if not _coconut_match_kwargs:  #898 (line in Coconut source)
                    _coconut_match_check_13 = True  #898 (line in Coconut source)
            if _coconut_match_check_13:  #898 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #898 (line in Coconut source)
                key = _coconut_match_set_name_key  #898 (line in Coconut source)
                if (_is_subclass)(tp, int) or tp is float:  #898 (line in Coconut source)

                    return _coconut_tail_call_of(((fmap)(Right,  #900 (line in Coconut source)
                        safe_call(tp, key)))  #899 (line in Coconut source)
                        .result_or)(  #901 (line in Coconut source)
                            Left(  #902 (line in Coconut source)
                                f"parsing {_haskell_names.get(tp, tp.__name__)} failed, could not parse key {key!r}"))  #903 (line in Coconut source)
                else:  #898 (line in Coconut source)
                    _coconut_match_check_13 = False  #898 (line in Coconut source)

        if not _coconut_match_check_13:  #907 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #907 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #907 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #907 (line in Coconut source)
                _coconut_match_temp_149 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #907 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_148  #907 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_149  #907 (line in Coconut source)
                if not _coconut_match_kwargs:  #907 (line in Coconut source)
                    _coconut_match_check_13 = True  #907 (line in Coconut source)
            if _coconut_match_check_13:  #907 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #907 (line in Coconut source)
                key = _coconut_match_set_name_key  #907 (line in Coconut source)
                if (_is_subclass)(type_parts(tp)[0], Wrapper):  #907 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(type_parts(tp)[0], fromJSONKey(_wrapped(*type_parts(tp)), key))  #908 (line in Coconut source)
                else:  #907 (line in Coconut source)
                    _coconut_match_check_13 = False  #907 (line in Coconut source)

        if not _coconut_match_check_13:  #910 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #910 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #910 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #910 (line in Coconut source)
                _coconut_match_temp_151 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #910 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_150  #910 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_151  #910 (line in Coconut source)
                if not _coconut_match_kwargs:  #910 (line in Coconut source)
                    _coconut_match_check_13 = True  #910 (line in Coconut source)
            if _coconut_match_check_13:  #910 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #910 (line in Coconut source)
                key = _coconut_match_set_name_key  #910 (line in Coconut source)
                if _is_data(tp):  #910 (line in Coconut source)

                    return _coconut_tail_call_of(_parse)(tp, String(key))  #910 (line in Coconut source)
                else:  #910 (line in Coconut source)
                    _coconut_match_check_13 = False  #910 (line in Coconut source)

        if not _coconut_match_check_13:  #911 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #911 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("key" in _coconut_match_kwargs)):  #911 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("key")  #911 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_152  #911 (line in Coconut source)
                if not _coconut_match_kwargs:  #911 (line in Coconut source)
                    _coconut_match_check_13 = True  #911 (line in Coconut source)
            if _coconut_match_check_13:  #911 (line in Coconut source)
                key = _coconut_match_set_name_key  #911 (line in Coconut source)

                return _coconut_tail_call_of(Right)(key)  #911 (line in Coconut source)



        if _coconut_match_check_13 is False:  #882 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromJSONKey', _coconut_match_args, _coconut_match_kwargs)  #882 (line in Coconut source)




_haskell_names = {int: "Int", float: "Double"}  #914 (line in Coconut source)


@_coconut_tco  #917 (line in Coconut source)
def _parse_mapping(args: T.Tuple[T.Any, ...], items: T.Mapping[str, Value]) -> Either:  #917 (line in Coconut source)
    _coconut_where_key_tp_0 = args[0] if args else str  #922 (line in Coconut source)
    _coconut_where_value_tp_0 = args[1] if len(args) > 1 else T.Any  #923 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(dict, _sequence(  #918 (line in Coconut source)
        (_at(_key_path(k), (_both)(fromJSONKey(_coconut_where_key_tp_0, k), _parse(_coconut_where_value_tp_0, item)))  #919 (line in Coconut source)
        for k, item in items.items())))  #920 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_mapping)  #917 (line in Coconut source)


@_coconut_tco  #926 (line in Coconut source)
def _both(a: Either, b: Either) -> Either:  #926 (line in Coconut source)
    if (isinstance)(a, Left):  #927 (line in Coconut source)
        return a  #927 (line in Coconut source)
    if (isinstance)(b, Left):  #927 (line in Coconut source)
        return b  #927 (line in Coconut source)
    return _coconut_tail_call_of(Right)((a.x, b.x))  #927 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #926 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #930 (line in Coconut source)

@_coconut_tco  #934 (line in Coconut source)
def genericParseJSON(opts: Options, tp: TypeForm[_coconut_typevar_A_1], v: Value) -> Either[str, _coconut_typevar_A_1]:  #930 (line in Coconut source)
    """
    genericParseJSON :: (Generic a, GFromJSON (Rep a)) => Options -> Value -> Parser a
    -- parses a data type, or a union, as opts say
    """  #934 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_1 = type_parts(tp)  #940 (line in Coconut source)


    if (hasattr)(_coconut_where_origin_3, "_fields") and not opts.tagSingleConstructors:  #937 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(opts, _coconut_where_origin_3, _coconut_where_args_1, _coconut_where_origin_3, v)  #936 (line in Coconut source)
    return _coconut_tail_call_of(_parse_variant)(opts, _coconut_where_origin_3, _coconut_where_args_1, _cases(_coconut_where_origin_3) or (_coconut_where_origin_3,), v)  #938 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseJSON)  #930 (line in Coconut source)


@_coconut_tco  #943 (line in Coconut source)
def _parse_data(  #943 (line in Coconut source)
    opts: Options,  #944 (line in Coconut source)
    cls: T.Any,  #945 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #946 (line in Coconut source)
    owner: T.Any,  #947 (line in Coconut source)
    v: Value  #948 (line in Coconut source)
    ) -> Either:  #949 (line in Coconut source)
    """A data type (or a variant of the union owner) from an Object of its fields."""  #950 (line in Coconut source)
    types = field_types(cls, args, owner)  #951 (line in Coconut source)
    if opts.unwrapUnaryRecords and len(types) == 1 and _variant_base(cls) is None:  #952 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls, _parse(types[cls._fields[0]], v))  #953 (line in Coconut source)
    if not (_coconut.isinstance)(v, Object):  #954 (line in Coconut source)
        return _coconut_tail_call_of(_mismatch)(cls.__name__, "Object", v)  #955 (line in Coconut source)
    unknown = v.items.keys() - {  #956 (line in Coconut source)
        *map(opts.fieldLabelModifier, types), _tag_field(opts.sumEncoding)}  #957 (line in Coconut source)
    if opts.rejectUnknownFields and unknown:  #959 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #960 (line in Coconut source)
            f"parsing {cls.__name__} failed, unknown fields: {sorted(unknown)!r}")  #961 (line in Coconut source)
    fields = (_parse_field(opts, cls, tp, v.items, name) for name, tp in types.items())  #963 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda values: cls(*values), _sequence(fields))  #964 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_data)  #943 (line in Coconut source)


def _tag_field(encoding: SumEncoding) -> _coconut.typing.Optional[str]:  #967 (line in Coconut source)
    return (encoding.tagFieldName if (_coconut.isinstance)(encoding, TaggedObject) else None)  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag_field)  #967 (line in Coconut source)


@_coconut_tco  #972 (line in Coconut source)
def _parse_field(  #972 (line in Coconut source)
    opts: Options,  #973 (line in Coconut source)
    cls: T.Any,  #974 (line in Coconut source)
    tp: T.Any,  #975 (line in Coconut source)
    items: T.Mapping[str, Value],  #976 (line in Coconut source)
    name: str  #977 (line in Coconut source)
    ) -> Either:  #978 (line in Coconut source)
    """The field called name (of type tp) of a cls, from the items of an Object."""  #979 (line in Coconut source)
    label = opts.fieldLabelModifier(name)  #980 (line in Coconut source)
    if label in items:  #981 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(label), _parse(tp, items[label]))  #982 (line in Coconut source)
    if name in cls._field_defaults:  #983 (line in Coconut source)
        return _coconut_tail_call_of(Right)(cls._field_defaults[name])  #984 (line in Coconut source)
    if opts.allowOmittedFields and _is_optional(tp):  #985 (line in Coconut source)
        return _coconut_tail_call_of(Right)(T.cast(T.Any, omittedField(tp)).x)  #986 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'parsing {cls.__name__} failed, key "{label}" not found')  #987 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_field)  #972 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #990 (line in Coconut source)

@_coconut_tco  #994 (line in Coconut source)
def omittedField(tp: TypeForm[_coconut_typevar_A_2]) -> Maybe[_coconut_typevar_A_2]:  #990 (line in Coconut source)
    """
    omittedField :: FromJSON a => Maybe a
    -- what a missing field of type tp is, if it can be missing
    """  #994 (line in Coconut source)
    if not _is_optional(tp):  #997 (line in Coconut source)
        return nothing  #997 (line in Coconut source)
    return _coconut_tail_call_of(Just)(T.cast(T.Any, nothing if type_parts(tp)[0] in (Maybe, Just) else None))  #998 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(omittedField)  #990 (line in Coconut source)


@_coconut_tco  #1002 (line in Coconut source)
def _parse_variant(  #1002 (line in Coconut source)
    opts: Options,  #1003 (line in Coconut source)
    base: T.Any,  #1004 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #1005 (line in Coconut source)
    classes: T.Tuple[T.Any, ...],  #1006 (line in Coconut source)
    v: Value  #1007 (line in Coconut source)
    ) -> Either:  #1008 (line in Coconut source)
    """A union, by the name of its variant, however opts say that's written."""  #1009 (line in Coconut source)
    variants = {opts.constructorTagModifier(cls.__name__): cls for cls in classes}  #1010 (line in Coconut source)
    if (  #1011 (line in Coconut source)
        opts.allNullaryToStringTag  #1012 (line in Coconut source)
        and _all_nullary(base)  #1013 (line in Coconut source)
        and (_coconut.isinstance)(v, String)  #1014 (line in Coconut source)
        and v.text in variants):  #1015 (line in Coconut source)
        return _coconut_tail_call_of(Right)(variants[v.text]())  #1017 (line in Coconut source)
    if (_coconut.isinstance)(opts.sumEncoding, UntaggedValue):  #1018 (line in Coconut source)
        return _coconut_tail_call_of(_parse_untagged)(opts, base, args, variants, v)  #1019 (line in Coconut source)
    _coconut_case_match_to_4 = _untag(opts.sumEncoding, v)  #1020 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #1021 (line in Coconut source)
    if TYPE_CHECKING:  #1021 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #1021 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #1021 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut.unmatched  #1021 (line in Coconut source)
        name = _coconut.unmatched  #1021 (line in Coconut source)
        contents = _coconut.unmatched  #1021 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 2):  #1021 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_case_match_to_4[0]  #1021 (line in Coconut source)
        _coconut_match_set_name_contents = _coconut_case_match_to_4[1]  #1021 (line in Coconut source)
        _coconut_case_match_check_4 = True  #1021 (line in Coconut source)
    if _coconut_case_match_check_4:  #1021 (line in Coconut source)
        name = _coconut_match_set_name_name  #1021 (line in Coconut source)
        contents = _coconut_match_set_name_contents  #1021 (line in Coconut source)
    if _coconut_case_match_check_4 and not (name in variants):  #1021 (line in Coconut source)
        _coconut_case_match_check_4 = False  #1021 (line in Coconut source)

    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #1021 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (name, contents)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1021 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #1021 (line in Coconut source)
        if TYPE_CHECKING:  #1021 (line in Coconut source)
            assert name in variants  #1021 (line in Coconut source)
        return _coconut_tail_call_of(_parse_data)(  #1022 (line in Coconut source)
            opts,  #1023 (line in Coconut source)
            variants[name],  #1024 (line in Coconut source)
            args,  #1025 (line in Coconut source)
            base,  #1026 (line in Coconut source)
            contents if variants[name]._fields else emptyObject)  #1027 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #1029 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #1030 (line in Coconut source)
            f"parsing {base.__name__} failed, expected one of the tags {sorted(variants)!r}")  #1031 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_variant)  #1002 (line in Coconut source)


if TYPE_CHECKING:  #1035 (line in Coconut source)
    def _untag(encoding: SumEncoding, v: Value) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]:  #1035 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #1035 (line in Coconut source)

        if _coconut.isinstance(encoding, TaggedObject) and _coconut.isinstance(v,  #1039 (line in Coconut source)
            Object):  #1040 (line in Coconut source)
            tag = encoding.tagFieldName  #1041 (line in Coconut source)
            _coconut_case_items_2 = v.items  #1041 (line in Coconut source)
            if tag in _coconut_case_items_2 and (_coconut.isinstance)(_coconut_case_items_2[tag], String):  #1041 (line in Coconut source)
                _coconut_case_name_0 = T.cast(String, _coconut_case_items_2[tag])  #1043 (line in Coconut source)
                return (_coconut_case_name_0.text, Object(_coconut_case_items_2))  #1044 (line in Coconut source)
        if _coconut.isinstance(encoding, ObjectWithSingleField) and _coconut.isinstance(v,  #1046 (line in Coconut source)
            Object):  #1047 (line in Coconut source)
            _coconut_case_items_3 = v.items  #1048 (line in Coconut source)
            if len(_coconut_case_items_3) == 1:  #1048 (line in Coconut source)
                return tuple(_coconut_case_items_3.items())[0]  #1049 (line in Coconut source)
        if _coconut.isinstance(encoding, TwoElemArray) and _coconut.isinstance(v, Array) and _coconut.isinstance(v.elems, _coconut.abc.Sequence) and not _coconut.isinstance(v.elems, (_coconut.str, _coconut.bytes)) and _coconut.len(v.elems) == 2 and _coconut.bool():  #1050 (line in Coconut source)
            _coconut_case_item_28 = v.elems[0]  # pyright: ignore[reportGeneralTypeIssues]  #1050 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, String)  #1050 (line in Coconut source)
            _coconut_case_name_1 = _coconut_case_item_28.text  #1050 (line in Coconut source)
            contents = v.elems[1]  # pyright: ignore[reportGeneralTypeIssues]  #1050 (line in Coconut source)
            return (_coconut_case_name_1, contents)  #1050 (line in Coconut source)
        return None  #1051 (line in Coconut source)


else:  #1035 (line in Coconut source)
    @_coconut_match_params('2 encoding, v', {"encoding": 'SumEncoding', "v": 'Value', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Value])]'})  #1035 (line in Coconut source)
    def _untag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1035 (line in Coconut source)
        """The name of the variant that v says it is, and the Value holding its fields, if v has the form for it."""  #1035 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #1035 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1035 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1035 (line in Coconut source)
        if not _coconut_match_check_14:  #1038 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1038 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_args[0]  #1038 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[1]  #1038 (line in Coconut source)
                if (  #1038 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_153, TaggedObject)) and (_coconut.isinstance(_coconut_match_temp_154, Object)):  #1039 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_match_temp_153 if _coconut_type(_coconut_match_temp_153) is TaggedObject and _coconut.len(_coconut_match_temp_153) == 2 else _coconut_match_data_fields(_coconut_match_temp_153, TaggedObject, 'TaggedObject', 2)  #1038 (line in Coconut source)
                    _coconut_match_temp_156 = _coconut_match_data_fields(_coconut_match_temp_154, Object, 'Object', 1)  #1038 (line in Coconut source)
                    if (_coconut_match_temp_155 is not None) and (_coconut_match_temp_156 is not None):  #1038 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_155[0]  #1038 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_156[0]  #1038 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1038 (line in Coconut source)
                            _coconut_match_check_14 = True  #1038 (line in Coconut source)
            if _coconut_match_check_14:  #1038 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #1038 (line in Coconut source)
                items = _coconut_match_set_name_items  #1038 (line in Coconut source)
                if tag in items and (_coconut.isinstance)(items[tag], String):  #1041 (line in Coconut source)

                    name = T.cast(String, items[tag])  #1043 (line in Coconut source)
                    return (name.text, Object(items))  #1044 (line in Coconut source)
                else:  #1041 (line in Coconut source)
                    _coconut_match_check_14 = False  #1038 (line in Coconut source)

        if not _coconut_match_check_14:  #1045 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1045 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_args[0]  #1045 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[1]  #1045 (line in Coconut source)
                if (  #1045 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_157, ObjectWithSingleField)) and (_coconut.isinstance(_coconut_match_temp_158, Object)):  #1046 (line in Coconut source)
                    _coconut_match_temp_159 = _coconut_match_temp_157 if _coconut_type(_coconut_match_temp_157) is ObjectWithSingleField and _coconut.len(_coconut_match_temp_157) == 0 else _coconut_match_data_fields(_coconut_match_temp_157, ObjectWithSingleField, 'ObjectWithSingleField', 0)  #1045 (line in Coconut source)
                    _coconut_match_temp_160 = _coconut_match_data_fields(_coconut_match_temp_158, Object, 'Object', 1)  #1045 (line in Coconut source)
                    if (_coconut_match_temp_159 is not None) and (_coconut_match_temp_160 is not None):  #1045 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_160[0]  #1045 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1045 (line in Coconut source)
                            _coconut_match_check_14 = True  #1045 (line in Coconut source)
            if _coconut_match_check_14:  #1045 (line in Coconut source)
                items = _coconut_match_set_name_items  #1045 (line in Coconut source)
                if len(items) == 1:  #1048 (line in Coconut source)

                    return tuple(items.items())[0]  #1049 (line in Coconut source)
                else:  #1048 (line in Coconut source)
                    _coconut_match_check_14 = False  #1045 (line in Coconut source)

        if not _coconut_match_check_14:  #1050 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1050 (line in Coconut source)
                _coconut_match_temp_161 = _coconut_match_args[0]  #1050 (line in Coconut source)
                _coconut_match_temp_162 = _coconut_match_args[1]  #1050 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_161, TwoElemArray)) and (_coconut.isinstance(_coconut_match_temp_162, Array)):  #1050 (line in Coconut source)
                    _coconut_match_temp_163 = _coconut_match_temp_161 if _coconut_type(_coconut_match_temp_161) is TwoElemArray and _coconut.len(_coconut_match_temp_161) == 0 else _coconut_match_data_fields(_coconut_match_temp_161, TwoElemArray, 'TwoElemArray', 0)  #1050 (line in Coconut source)
                    _coconut_match_temp_164 = _coconut_match_data_fields(_coconut_match_temp_162, Array, 'Array', 1)  #1050 (line in Coconut source)
                    if (_coconut_match_temp_163 is not None) and (_coconut_match_temp_164 is not None):  #1050 (line in Coconut source)
                        _coconut_match_temp_165 = _coconut_match_temp_164[0]  #1050 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_165, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_165, _coconut.list) or _coconut.isinstance(_coconut_match_temp_165, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_165, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_165) == 2):  #1050 (line in Coconut source)
                            _coconut_match_temp_166 = _coconut_match_temp_165[0]  #1050 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_165[1]  #1050 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_166, String):  #1050 (line in Coconut source)
                                _coconut_match_temp_167 = _coconut_match_data_fields(_coconut_match_temp_166, String, 'String', 1)  #1050 (line in Coconut source)
                                if _coconut_match_temp_167 is not None:  #1050 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_167[0]  #1050 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #1050 (line in Coconut source)
                                        _coconut_match_check_14 = True  #1050 (line in Coconut source)
            if _coconut_match_check_14:  #1050 (line in Coconut source)
                name = _coconut_match_set_name_name  #1050 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #1050 (line in Coconut source)
                if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_165, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_165, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_165, _coconut.str_like_types)):  #1050 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TwoElemArray(), Array((String(name), contents)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1050 (line in Coconut source)

                return (name, contents)  #1050 (line in Coconut source)

        if not _coconut_match_check_14:  #1051 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1051 (line in Coconut source)
                if not _coconut_match_kwargs:  #1051 (line in Coconut source)
                    _coconut_match_check_14 = True  #1051 (line in Coconut source)
            if _coconut_match_check_14:  #1051 (line in Coconut source)

                return None  #1051 (line in Coconut source)



        if _coconut_match_check_14 is False:  #1035 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _untag', _coconut_match_args, _coconut_match_kwargs)  #1035 (line in Coconut source)




@_coconut_tco  #1054 (line in Coconut source)
def _parse_untagged(  #1054 (line in Coconut source)
    opts: Options,  #1055 (line in Coconut source)
    base: T.Any,  #1056 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #1057 (line in Coconut source)
    variants: T.Mapping[str, T.Any],  #1058 (line in Coconut source)
    v: Value  #1059 (line in Coconut source)
    ) -> Either:  #1060 (line in Coconut source)
    """The first variant that v can be."""  #1061 (line in Coconut source)
    _coconut_where_results_1 = (  #1065 (line in Coconut source)
        _parse_data(opts, cls, args, base, v) if cls._fields  #1066 (line in Coconut source)
        else Right(cls()) if v == String(name) else Left(name)  #1067 (line in Coconut source)
        for name, cls in variants.items())  #1068 (line in Coconut source)
    _coconut_where_successes_0 = (result for result in _coconut_where_results_1 if (isinstance)(result, Right))  #1070 (line in Coconut source)


    if (__coconut_none_coalesce_3__ := next(_coconut_where_successes_0, None)) is None:  #1062 (line in Coconut source)
        return _coconut_tail_call_of(Left)(  #1062 (line in Coconut source)
            f"parsing {base.__name__} failed, no variant matched {_value_type_name(v)}")  #1063 (line in Coconut source)
    return __coconut_none_coalesce_3__  #1062 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_untagged)  #1054 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #1076 (line in Coconut source)
class _Deriver(T.Protocol):  #1073 (line in Coconut source)
    """A decorator that returns the type it's given."""  #1074 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_3, /) -> _coconut_typevar_A_3:  #1076 (line in Coconut source)
        ...  #1076 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #1076 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1076 (line in Coconut source)

def deriveJSON(opts: Options) -> _Deriver:  #1079 (line in Coconut source)
    """
    deriveJSON :: Options -> Name -> Q [Dec]
    -- (from Data.Aeson.TH) a decorator for a data type, or a function to
    --  call on a union, that makes it convert to and from JSON as opts say:
    --      instance ToJSON a where toJSON = genericToJSON opts
    --      instance FromJSON a where parseJSON = genericParseJSON opts
    """  #1086 (line in Coconut source)
    return _coconut_partial(_derive_json, opts)  #1087 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveJSON)  #1079 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #1090 (line in Coconut source)

def _derive_json(opts: Options, tp: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #1090 (line in Coconut source)
    @instance(tp)  #1091 (line in Coconut source)
    class _Derived():  #1092 (line in Coconut source)
        @_coconut_tco  #1093 (line in Coconut source)
        def __toJSON__(self) -> Value:  #1093 (line in Coconut source)
            return _coconut_tail_call_of(genericToJSON)(opts, self)  #1093 (line in Coconut source)

        # (for whatever else follows from them, such as a schema)

        @staticmethod  #1096 (line in Coconut source)
        def __jsonOptions__() -> Options:  #1097 (line in Coconut source)
            return opts  #1097 (line in Coconut source)


        @classmethod  #1099 (line in Coconut source)
        @_coconut_tco  #1100 (line in Coconut source)
        def __parseJSON__(cls, v: Value, *args: T.Any) -> Either:  #1100 (line in Coconut source)
            return _coconut_tail_call_of(genericParseJSON)(opts, T.cast(T.Any, cls)[args] if args else cls, v)  #1101 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Value": lambda: Value, "Options": lambda: Options, "T": lambda: T, "Either": lambda: Either})  #1101 (line in Coconut source)

    return tp  #1103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_json)  #1090 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #1106 (line in Coconut source)

@_coconut_tco  #1109 (line in Coconut source)
def fromJSON(tp: TypeForm[_coconut_typevar_A_5], v: Value) -> Result[_coconut_typevar_A_5]:  #1106 (line in Coconut source)
    """
    fromJSON :: FromJSON a => Value -> Result a
    """  #1109 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Success(r.x) if (isinstance)(r, Right) else Error(r.x))))(_parse(tp, v))  #1110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromJSON)  #1106 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #1113 (line in Coconut source)

@_coconut_tco  #1117 (line in Coconut source)
def parseJSON(tp: TypeForm[_coconut_typevar_A_6], v: Value) -> Either[str, _coconut_typevar_A_6]:  #1113 (line in Coconut source)
    """
    parseJSON :: FromJSON a => Value -> Parser a
    -- here, Right(the result) or Left(an error message)
    """  #1117 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(tp, v)  #1118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseJSON)  #1113 (line in Coconut source)


@_coconut_tco  #1121 (line in Coconut source)
def _float_or_exact(s: str) -> _coconut.typing.Union[float, Scientific]:  #1121 (line in Coconut source)
    """The number that s is, as a float if that has the same digits."""  #1122 (line in Coconut source)
    near = float(s)  #1123 (line in Coconut source)
    # (every number of up to 15 digits does)
    if len(s) <= 16 and 1e-300 < abs(near) < 1e300:  #1125 (line in Coconut source)
        return near  #1126 (line in Coconut source)
    exact = T.cast(Just[Scientific], _from_text(s)).x  #1127 (line in Coconut source)
    if near == 0 and not exact:  #1128 (line in Coconut source)
        return near  #1128 (line in Coconut source)
    return _coconut_tail_call_of(_simplest)(exact)  #1128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float_or_exact)  #1121 (line in Coconut source)


@_coconut_tco  #1131 (line in Coconut source)
def _loads(s: _coconut.typing.Union[bytes, str]) -> Either[str, Value]:  #1131 (line in Coconut source)
    """The Value for some JSON, or what's wrong with it."""  #1132 (line in Coconut source)
    try:  #1133 (line in Coconut source)
        plain = _json.loads(s, parse_constant=_no_constant, parse_float=_float_or_exact)  #1134 (line in Coconut source)
    except ValueError as err:  #1135 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(err))  #1136 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_from_plain(plain))  #1137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loads)  #1131 (line in Coconut source)


def _no_constant(name: str) -> T.NoReturn:  #1140 (line in Coconut source)
    raise ValueError(f"{name} isn't JSON")  #1141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_constant)  #1140 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #1144 (line in Coconut source)

@_coconut_tco  #1147 (line in Coconut source)
def eitherDecode(tp: TypeForm[_coconut_typevar_A_7], s: _coconut.typing.Union[bytes, str]) -> Either[str, _coconut_typevar_A_7]:  #1144 (line in Coconut source)
    """
    eitherDecode :: FromJSON a => ByteString -> Either String a
    """  #1147 (line in Coconut source)
    return _coconut_tail_call_of((_with_path_prefix))(_loads(s).__bind__(_coconut_partial(_parse, tp)))  #1148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecode)  #1144 (line in Coconut source)


@_coconut_tco  #1151 (line in Coconut source)
def _with_path_prefix(result: Either) -> Either:  #1151 (line in Coconut source)
    # aeson's messages read "Error in $.path: message"
    if (isinstance)(result, Left):  #1153 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Error in $" + _path_sep(result.x))  #1153 (line in Coconut source)
    return result  #1153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_path_prefix)  #1151 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #1156 (line in Coconut source)

@_coconut_tco  #1159 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_8], s: _coconut.typing.Union[bytes, str]) -> Maybe[_coconut_typevar_A_8]:  #1156 (line in Coconut source)
    """
    decode :: FromJSON a => ByteString -> Maybe a
    """  #1159 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(eitherDecode(tp, s))  #1160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #1156 (line in Coconut source)


decodeStrict = decode  #1163 (line in Coconut source)
eitherDecodeStrict = eitherDecode  #1164 (line in Coconut source)
decodeStrictText = decode  #1165 (line in Coconut source)
eitherDecodeStrictText = eitherDecode  #1166 (line in Coconut source)
# (the versions with a prime parse eagerly, as these always do)
decode_ = decode  #1168 (line in Coconut source)
eitherDecode_ = eitherDecode  #1169 (line in Coconut source)
decodeStrict_ = decode  #1170 (line in Coconut source)
eitherDecodeStrict_ = eitherDecode  #1171 (line in Coconut source)


class AesonException(Exception):  #1174 (line in Coconut source)
    """
    newtype AesonException = AesonException String
    -- what throwDecode throws
    """  #1178 (line in Coconut source)


@_coconut_tco  #1181 (line in Coconut source)
def throwDecode(tp: T.Any, s: _coconut.typing.Union[bytes, str]) -> T.Any:  #1181 (line in Coconut source)
    """
    throwDecode :: (FromJSON a, MonadThrow m) => ByteString -> m a
    """  #1184 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: pure(r.x) if (isinstance)(r, Right) else throwM(AesonException(r.x)))))(eitherDecode(tp, s))  #1185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwDecode)  #1181 (line in Coconut source)


throwDecodeStrict = throwDecode  #1190 (line in Coconut source)
throwDecodeStrictText = throwDecode  #1191 (line in Coconut source)


@_coconut_tco  #1194 (line in Coconut source)
def encodeFile(path: str, x: T.Any) -> IO[Unit]:  #1194 (line in Coconut source)
    """
    encodeFile :: ToJSON a => FilePath -> a -> IO ()
    """  #1197 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write_file(path, encode(x)))  #1198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeFile)  #1194 (line in Coconut source)


def _write_file(path: str, contents: bytes) -> Unit:  #1201 (line in Coconut source)
    with open(path, "wb") as handle:  #1202 (line in Coconut source)
        handle.write(contents)  #1203 (line in Coconut source)
    return ()  #1204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_file)  #1201 (line in Coconut source)


def _read_file(path: str) -> bytes:  #1207 (line in Coconut source)
    with open(path, "rb") as handle:  #1208 (line in Coconut source)
        return handle.read()  #1209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_file)  #1207 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #1212 (line in Coconut source)

@_coconut_tco  #1215 (line in Coconut source)
def decodeFileStrict(tp: TypeForm[_coconut_typevar_A_9], path: str) -> IO[Maybe[_coconut_typevar_A_9]]:  #1212 (line in Coconut source)
    """
    decodeFileStrict :: FromJSON a => FilePath -> IO (Maybe a)
    """  #1215 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: decode(tp, _read_file(path)))  #1216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeFileStrict)  #1212 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #1219 (line in Coconut source)

@_coconut_tco  #1222 (line in Coconut source)
def eitherDecodeFileStrict(tp: TypeForm[_coconut_typevar_A_10], path: str) -> IO[Either[str, _coconut_typevar_A_10]]:  #1219 (line in Coconut source)
    """
    eitherDecodeFileStrict :: FromJSON a => FilePath -> IO (Either String a)
    """  #1222 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: eitherDecode(tp, _read_file(path)))  #1223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherDecodeFileStrict)  #1219 (line in Coconut source)


decodeFileStrict_ = decodeFileStrict  #1226 (line in Coconut source)
eitherDecodeFileStrict_ = eitherDecodeFileStrict  #1227 (line in Coconut source)


# Parsers for writing __parseJSON__:


@_coconut_tco  #1233 (line in Coconut source)
def parseEither(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Either:  #1233 (line in Coconut source)
    """
    parseEither :: (a -> Parser b) -> a -> Either String b
    """  #1236 (line in Coconut source)
    return _coconut_tail_call_of(func)(x)  #1237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEither)  #1233 (line in Coconut source)


@_coconut_tco  #1240 (line in Coconut source)
def parseMaybe(func: _coconut.typing.Callable[[T.Any], Either], x: T.Any) -> Maybe:  #1240 (line in Coconut source)
    """
    parseMaybe :: (a -> Parser b) -> a -> Maybe b
    """  #1243 (line in Coconut source)
    return _coconut_tail_call_of(((lambda r: Just(r.x) if (isinstance)(r, Right) else nothing)))(func(x))  #1244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseMaybe)  #1240 (line in Coconut source)


@_coconut_tco  #1247 (line in Coconut source)
def _with(name: str, kind: type, func: _coconut.typing.Callable[[T.Any], Either], v: T.Any) -> Either:  #1247 (line in Coconut source)
    if (isinstance)(v, kind):  #1248 (line in Coconut source)
        return _coconut_tail_call_of(func)(v[0])  #1248 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #1248 (line in Coconut source)
        f"parsing {name} failed, expected {kind.__name__}, but encountered {_value_type_name(v)}")  #1249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #1247 (line in Coconut source)


@_coconut_tco  #1253 (line in Coconut source)
def withObject(name: str, func: _coconut.typing.Callable[[T.Mapping[str, Value]], Either], v: Value) -> Either:  #1253 (line in Coconut source)
    """
    withObject :: String -> (Object -> Parser a) -> Value -> Parser a
    """  #1256 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Object, func, v)  #1257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withObject)  #1253 (line in Coconut source)


@_coconut_tco  #1260 (line in Coconut source)
def withArray(name: str, func: _coconut.typing.Callable[[T.Tuple[Value, ...]], Either], v: Value) -> Either:  #1260 (line in Coconut source)
    """
    withArray :: String -> (Array -> Parser a) -> Value -> Parser a
    """  #1263 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Array, func, v)  #1264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withArray)  #1260 (line in Coconut source)


@_coconut_tco  #1267 (line in Coconut source)
def withText(name: str, func: _coconut.typing.Callable[[str], Either], v: Value) -> Either:  #1267 (line in Coconut source)
    """
    withText :: String -> (Text -> Parser a) -> Value -> Parser a
    """  #1270 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, String, func, v)  #1271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withText)  #1267 (line in Coconut source)


@_coconut_tco  #1274 (line in Coconut source)
def withScientific(  #1274 (line in Coconut source)
    name: str,  #1275 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.Union[int, float, Scientific]], Either],  #1276 (line in Coconut source)
    v: Value  #1277 (line in Coconut source)
    ) -> Either:  #1278 (line in Coconut source)
    """
    withScientific :: String -> (Scientific -> Parser a) -> Value -> Parser a
    """  #1281 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Number, func, v)  #1282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withScientific)  #1274 (line in Coconut source)


@_coconut_tco  #1285 (line in Coconut source)
def withBool(name: str, func: _coconut.typing.Callable[[bool], Either], v: Value) -> Either:  #1285 (line in Coconut source)
    """
    withBool :: String -> (Bool -> Parser a) -> Value -> Parser a
    """  #1288 (line in Coconut source)
    return _coconut_tail_call_of(_with)(name, Bool, func, v)  #1289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBool)  #1285 (line in Coconut source)


@_coconut_tco  #1292 (line in Coconut source)
def withEmbeddedJSON(name: str, func: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1292 (line in Coconut source)
    """
    withEmbeddedJSON :: String -> (Value -> Parser a) -> Value -> Parser a
    -- for a String that itself holds JSON
    """  #1296 (line in Coconut source)
    return _coconut_tail_call_of(withText)(name, lambda s: _loads(s).__bind__(func), v)  #1297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withEmbeddedJSON)  #1292 (line in Coconut source)


@_coconut_tco  #1300 (line in Coconut source)
def typeMismatch(expected: str, v: Value) -> Either:  #1300 (line in Coconut source)
    """
    typeMismatch :: String -> Value -> Parser a
    -- fails, saying what kind of JSON value was expected instead of v
    """  #1304 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"expected {expected}, but encountered {_value_type_name(v)}")  #1305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typeMismatch)  #1300 (line in Coconut source)


@_coconut_tco  #1308 (line in Coconut source)
def unexpected(v: Value) -> Either:  #1308 (line in Coconut source)
    """
    unexpected :: Value -> Parser a
    """  #1311 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"unexpected {_value_type_name(v)}")  #1312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unexpected)  #1308 (line in Coconut source)


@_coconut_tco  #1315 (line in Coconut source)
def parseFail(msg: str) -> Either:  #1315 (line in Coconut source)
    """
    parseFail :: String -> Parser a
    """  #1318 (line in Coconut source)
    return _coconut_tail_call_of(Left)(msg)  #1319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFail)  #1315 (line in Coconut source)


@_coconut_tco  #1322 (line in Coconut source)
def modifyFailure(func: _coconut.typing.Callable[[str], str], parser: Either) -> Either:  #1322 (line in Coconut source)
    """
    modifyFailure :: (String -> String) -> Parser a -> Parser a
    -- changes the message of a failure (but not where it happened)
    """  #1326 (line in Coconut source)
    _coconut_where_path_0, _coconut_where_msg_0 = _split_path(parser.x) if (isinstance)(parser, Left) else ("", "")  #1332 (line in Coconut source)


    if (isinstance)(parser, Left):  #1329 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_path_0 + (": " if _coconut_where_path_0 else "") + func(_coconut_where_msg_0))  #1328 (line in Coconut source)
    return parser  #1329 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyFailure)  #1322 (line in Coconut source)


def _split_path(msg: str) -> (_coconut.typing.Tuple[str, str]):  #1335 (line in Coconut source)
    """Where a failure happened, and its message."""  #1336 (line in Coconut source)
    _coconut_where_found_0 = _re.match(r"((?:\.\w+|\[\d+\]|\['.*?'\])+): (.*)", msg, _re.DOTALL)  #1338 (line in Coconut source)


    return (_coconut_where_found_0.group(1), _coconut_where_found_0.group(2)) if _coconut_where_found_0 else ("", msg)  #1337 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path)  #1335 (line in Coconut source)


@_coconut_tco  #1341 (line in Coconut source)
def prependFailure(prefix: str, parser: Either) -> Either:  #1341 (line in Coconut source)
    """
    prependFailure :: String -> Parser a -> Parser a
    """  #1344 (line in Coconut source)
    return _coconut_tail_call_of(modifyFailure)((_coconut_left_section(_coconut.operator.add, prefix)), parser)  #1345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prependFailure)  #1341 (line in Coconut source)


@_coconut_tco  #1348 (line in Coconut source)
def withPath(parser: Either, elem: JSONPathElement) -> Either:  #1348 (line in Coconut source)
    """
    (<?>) :: Parser a -> JSONPathElement -> Parser a
    -- adds where in a value parser was parsing to its error message
    """  #1352 (line in Coconut source)
    return _coconut_tail_call_of(_at)(_element_path(elem), parser)  #1353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withPath)  #1348 (line in Coconut source)


_coconut_op_U3c_U3f_U3e = withPath  #1357 (line in Coconut source)


@_coconut_tco  #1360 (line in Coconut source)
def explicitParseField(  #1360 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1361 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1362 (line in Coconut source)
    key: str  #1363 (line in Coconut source)
    ) -> Either:  #1364 (line in Coconut source)
    """
    explicitParseField :: (Value -> Parser a) -> Object -> Key -> Parser a
    -- the key's value, parsed with parser
    """  #1368 (line in Coconut source)
    if key in obj:  #1371 (line in Coconut source)
        return _coconut_tail_call_of(_at)(_key_path(key), parser(obj[key]))  #1370 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'key "{key}" not found')  #1372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseField)  #1360 (line in Coconut source)


@_coconut_tco  #1376 (line in Coconut source)
def explicitParseFieldMaybe(  #1376 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1377 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1378 (line in Coconut source)
    key: str  #1379 (line in Coconut source)
    ) -> Either:  #1380 (line in Coconut source)
    """
    explicitParseFieldMaybe :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1384 (line in Coconut source)
    if (_coconut.isinstance)(obj.get(key), Null):  #1387 (line in Coconut source)
        return _coconut_tail_call_of(Right)(nothing)  #1386 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(parser, obj, key)  #1388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe)  #1376 (line in Coconut source)


@_coconut_tco  #1392 (line in Coconut source)
def explicitParseFieldMaybe_(  #1392 (line in Coconut source)
    parser: _coconut.typing.Callable[[Value], Either],  #1393 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1394 (line in Coconut source)
    key: str  #1395 (line in Coconut source)
    ) -> Either:  #1396 (line in Coconut source)
    """
    explicitParseFieldMaybe' :: (Value -> Parser a) -> Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing
    """  #1400 (line in Coconut source)
    if key in obj:  #1401 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Just, explicitParseField(parser, obj, key))  #1401 (line in Coconut source)
    return _coconut_tail_call_of(Right)(nothing)  #1401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(explicitParseFieldMaybe_)  #1392 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #1404 (line in Coconut source)

@_coconut_tco  #1412 (line in Coconut source)
def field(  #1404 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1405 (line in Coconut source)
    key: str,  #1406 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_11]=T.Any  #1407 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_11]:  #1408 (line in Coconut source)
    """
    (.:) :: FromJSON a => Object -> Key -> Parser a
    -- the key's value, parsed at tp (plain Python by default)
    """  #1412 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseField)(_coconut_partial(_parse, tp), obj, key)  #1413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #1404 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #1416 (line in Coconut source)

@_coconut_tco  #1424 (line in Coconut source)
def fieldMaybe(  #1416 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1417 (line in Coconut source)
    key: str,  #1418 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_12]=T.Any  #1419 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_12]]:  #1420 (line in Coconut source)
    """
    (.:?) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing or null
    """  #1424 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe)(_coconut_partial(_parse, tp), obj, key)  #1425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe)  #1416 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1428 (line in Coconut source)

@_coconut_tco  #1436 (line in Coconut source)
def fieldMaybe_(  #1428 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1429 (line in Coconut source)
    key: str,  #1430 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_13]=T.Any  #1431 (line in Coconut source)
    ) -> Either[str, Maybe[_coconut_typevar_A_13]]:  #1432 (line in Coconut source)
    """
    (.:!) :: FromJSON a => Object -> Key -> Parser (Maybe a)
    -- Nothing if the key is missing (a null has to parse as a tp)
    """  #1436 (line in Coconut source)
    return _coconut_tail_call_of(explicitParseFieldMaybe_)(_coconut_partial(_parse, tp), obj, key)  #1437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldMaybe_)  #1428 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1440 (line in Coconut source)

@_coconut_tco  #1448 (line in Coconut source)
def fieldOmit(  #1440 (line in Coconut source)
    obj: T.Mapping[str, Value],  #1441 (line in Coconut source)
    key: str,  #1442 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_14]  #1443 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_14]:  #1444 (line in Coconut source)
    """
    (.:?=) :: FromJSON a => Object -> Key -> Parser a
    -- the omittedField of tp if the key is missing or null
    """  #1448 (line in Coconut source)
    _coconut_case_match_to_5 = omittedField(tp)  #1449 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #1450 (line in Coconut source)
    if TYPE_CHECKING:  #1450 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #1450 (line in Coconut source)
        _coconut_match_set_name_default = _coconut.unmatched  #1450 (line in Coconut source)
        default = _coconut.unmatched  #1450 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1450 (line in Coconut source)
        _coconut_match_temp_168 = _coconut_match_fields(_coconut_case_match_to_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #1450 (line in Coconut source)
        if _coconut_match_temp_168 is not None:  #1450 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_match_temp_168[0]  #1450 (line in Coconut source)
            _coconut_case_match_check_5 = True  #1450 (line in Coconut source)
    if _coconut_case_match_check_5:  #1450 (line in Coconut source)
        default = _coconut_match_set_name_default  #1450 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #1450 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #1450 (line in Coconut source)
            lambda m: m.x if (isinstance)(m, Just) else default,  #1451 (line in Coconut source)
            fieldMaybe(obj, key, tp))  #1450 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #1453 (line in Coconut source)
        if TYPE_CHECKING:  #1453 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1453 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1453 (line in Coconut source)
            _coconut_match_temp_169 = _coconut_match_fields(_coconut_case_match_to_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1453 (line in Coconut source)
            if _coconut_match_temp_169 is not None:  #1453 (line in Coconut source)
                _coconut_case_match_check_5 = True  #1453 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #1453 (line in Coconut source)
            return _coconut_tail_call_of(field)(obj, key, tp)  #1453 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #1449 (line in Coconut source)
        if TYPE_CHECKING:  #1449 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #1449 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1449 (line in Coconut source)
                _coconut.match_already_handled()  #1449 (line in Coconut source)
            else:  #1449 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #1449 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #1449 (line in Coconut source)

    raise _coconut_MatchError('match omittedField(tp):', _coconut_case_match_to_5)  #1449 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldOmit)  #1440 (line in Coconut source)


parseField = field  #1456 (line in Coconut source)
parseFieldMaybe = fieldMaybe  #1457 (line in Coconut source)
parseFieldMaybe_ = fieldMaybe_  #1458 (line in Coconut source)
parseFieldOmit = fieldOmit  #1459 (line in Coconut source)


@_coconut_tco  #1462 (line in Coconut source)
def parseIndexedJSON(parser: _coconut.typing.Callable[[Value], Either], i: int, v: Value) -> Either:  #1462 (line in Coconut source)
    """
    parseIndexedJSON :: (Value -> Parser a) -> Int -> Value -> Parser a
    -- parses an element of an Array, adding its index to an error
    """  #1466 (line in Coconut source)
    return _coconut_tail_call_of(_at)(f"[{i}]", parser(v))  #1467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIndexedJSON)  #1462 (line in Coconut source)


@_coconut_tco  #1470 (line in Coconut source)
def listParser(parser: _coconut.typing.Callable[[Value], Either], v: Value) -> Either:  #1470 (line in Coconut source)
    """
    listParser :: (Value -> Parser a) -> Value -> Parser [a]
    """  #1473 (line in Coconut source)
    return _coconut_tail_call_of(withArray)(  #1474 (line in Coconut source)
        "[]",  #1475 (line in Coconut source)
        lambda xs: _sequence((parseIndexedJSON(parser, i, x) for i, x in enumerate(xs))),  #1476 (line in Coconut source)
        v)  #1477 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(listParser)  #1470 (line in Coconut source)


@_coconut_tco  #1484 (line in Coconut source)
def _coconut_op_U2e_U21_U3d(parser: Either, default: T.Any) -> Either:  #1484 (line in Coconut source)
    """
    (.!=) :: Parser (Maybe a) -> a -> Parser a
    -- replaces a Nothing result with default
    """  #1488 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda m: m.x if (isinstance)(m, Just) else default, parser)  #1489 (line in Coconut source)


# Instances for the prelude's own types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U21_U3d)  #1484 (line in Coconut source)


@_coconut_tco  #1495 (line in Coconut source)
def _parse_text(name: str, parser: _coconut.typing.Callable[[str], Maybe[T.Any]], text: str) -> Either:  #1495 (line in Coconut source)
    _coconut_case_match_to_6 = parser(text)  #1496 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #1497 (line in Coconut source)
    if TYPE_CHECKING:  #1497 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #1497 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #1497 (line in Coconut source)
        x = _coconut.unmatched  #1497 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #1497 (line in Coconut source)
        _coconut_match_temp_170 = _coconut_match_fields(_coconut_case_match_to_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #1497 (line in Coconut source)
        if _coconut_match_temp_170 is not None:  #1497 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_170[0]  #1497 (line in Coconut source)
            _coconut_case_match_check_6 = True  #1497 (line in Coconut source)
    if _coconut_case_match_check_6:  #1497 (line in Coconut source)
        x = _coconut_match_set_name_x  #1497 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #1497 (line in Coconut source)
        return _coconut_tail_call_of(Right)(x)  #1497 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #1498 (line in Coconut source)
        if TYPE_CHECKING:  #1498 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1498 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #1498 (line in Coconut source)
            _coconut_match_temp_171 = _coconut_match_fields(_coconut_case_match_to_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #1498 (line in Coconut source)
            if _coconut_match_temp_171 is not None:  #1498 (line in Coconut source)
                _coconut_case_match_check_6 = True  #1498 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #1498 (line in Coconut source)
            return _coconut_tail_call_of(Left)(f"could not parse {name}: {text!r}")  #1498 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #1496 (line in Coconut source)
        if TYPE_CHECKING:  #1496 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #1496 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_6, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #1496 (line in Coconut source)
                _coconut.match_already_handled()  #1496 (line in Coconut source)
            else:  #1496 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #1496 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #1496 (line in Coconut source)

    raise _coconut_MatchError('match parser(text):', _coconut_case_match_to_6)  #1496 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_text)  #1495 (line in Coconut source)


@_coconut_tco  #1501 (line in Coconut source)
def _parse_iso(tp: T.Any, text: str) -> Maybe[T.Any]:  #1501 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(iso8601ParseM(tp, text), nothing)  #1502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_iso)  #1501 (line in Coconut source)


@instance(Day, TimeOfDay, LocalTime, Month, CalendarDiffDays, CalendarDiffTime)  #1506 (line in Coconut source)
class _ISO8601JSON():  #1507 (line in Coconut source)
    """The types that are written in their ISO 8601 formats."""  #1508 (line in Coconut source)

    @_coconut_tco  #1510 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1510 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1510 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1512 (line in Coconut source)
        return String(iso8601Show(self))  #1512 (line in Coconut source)


    @classmethod  #1514 (line in Coconut source)
    @_coconut_tco  #1515 (line in Coconut source)
    def __parseJSONKey__(cls, text: str) -> Either:  #1515 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1515 (line in Coconut source)
            cls.__name__, _coconut_partial(_parse_iso, cls), text)  #1516 (line in Coconut source)


    @classmethod  #1519 (line in Coconut source)
    @_coconut_tco  #1520 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1520 (line in Coconut source)
        return _coconut_tail_call_of(withText)(  #1520 (line in Coconut source)
            cls.__name__, _coconut_partial(fromJSONKey, cls), v)  #1521 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1520 (line in Coconut source)

@_coconut_tco  #1525 (line in Coconut source)
def _parse_zoned(text: str) -> Maybe[ZonedTime]:  #1525 (line in Coconut source)
    """A time with an offset, which can be Z, and with a space for the T."""  #1526 (line in Coconut source)
    return _coconut_tail_call_of(_parse_iso)(ZonedTime, _re.sub("Z$", "+00:00", text.replace(" ", "T", 1)))  #1527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_zoned)  #1525 (line in Coconut source)


@instance(ZonedTime)  #1530 (line in Coconut source)
class _ZonedTimeJSON():  #1531 (line in Coconut source)
    @_coconut_tco  #1532 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1532 (line in Coconut source)
        return _coconut_tail_call_of((_re.sub))(r"\+00:00$", "Z", iso8601Show(self))  #1532 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1534 (line in Coconut source)
        return String(_ZonedTimeJSON.__toJSONKey__(self))  #1534 (line in Coconut source)


    @staticmethod  #1536 (line in Coconut source)
    @_coconut_tco  #1537 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1537 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1537 (line in Coconut source)
            "ZonedTime", _parse_zoned, text)  #1538 (line in Coconut source)


    @staticmethod  #1541 (line in Coconut source)
    @_coconut_tco  #1542 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1542 (line in Coconut source)
        return _coconut_tail_call_of(withText)(  #1542 (line in Coconut source)
            "ZonedTime", _coconut_partial(fromJSONKey, ZonedTime), v)  #1543 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1542 (line in Coconut source)

@instance(UTCTime)  #1547 (line in Coconut source)
class _UTCTimeJSON():  #1548 (line in Coconut source)
    @_coconut_tco  #1549 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1549 (line in Coconut source)
        return _coconut_tail_call_of(iso8601Show)(self)  #1549 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1551 (line in Coconut source)
        return String(iso8601Show(self))  #1551 (line in Coconut source)


    @staticmethod  #1553 (line in Coconut source)
    @_coconut_tco  #1554 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1554 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)("UTCTime", lambda s: (fmap)(zonedTimeToUTC, _parse_zoned(s)), text)  #1555 (line in Coconut source)


    @staticmethod  #1557 (line in Coconut source)
    @_coconut_tco  #1558 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1558 (line in Coconut source)
        return _coconut_tail_call_of(withText)("UTCTime", _coconut_partial(fromJSONKey, UTCTime), v)  #1558 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1558 (line in Coconut source)

def _number(x: _Fraction) -> Value:  #1561 (line in Coconut source)
    """The Number for x, or the nearest one to it if its digits never end."""  #1562 (line in Coconut source)
    return Number(  #1563 (line in Coconut source)
        x.numerator  #1564 (line in Coconut source)
        if x.denominator == 1  #1565 (line in Coconut source)
        else maybe(float(x), _simplest, _terminating(x)))  #1566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #1561 (line in Coconut source)


@instance(Scientific)  #1570 (line in Coconut source)
class _ScientificJSON():  #1571 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1572 (line in Coconut source)
        return str(self)  #1572 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1574 (line in Coconut source)
        return Number(_plainest(T.cast(Scientific, self)))  #1574 (line in Coconut source)


    @staticmethod  #1576 (line in Coconut source)
    @_coconut_tco  #1577 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1577 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1577 (line in Coconut source)
            "Scientific", _from_text, text)  #1578 (line in Coconut source)


    @staticmethod  #1581 (line in Coconut source)
    @_coconut_tco  #1582 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1582 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(  #1582 (line in Coconut source)
            "Scientific", _coconut_base_compose(_as_scientific, (Right, 0, False)), v)  #1583 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1582 (line in Coconut source)

@instance(DiffTime, NominalDiffTime)  #1587 (line in Coconut source)
class _DiffTimeJSON():  #1588 (line in Coconut source)
    """Lengths of time, as numbers of seconds."""  #1589 (line in Coconut source)

    @_coconut_tco  #1591 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1591 (line in Coconut source)
        return _coconut_tail_call_of(_number)(T.cast(DiffTime, self).seconds())  #1591 (line in Coconut source)


    @classmethod  #1593 (line in Coconut source)
    @_coconut_tco  #1594 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1594 (line in Coconut source)
        _coconut_where_to_diff_time_0: T.Any = (  #1596 (line in Coconut source)
            secondsToDiffTime  #1597 (line in Coconut source)
            if (issubclass)(cls, DiffTime)  #1598 (line in Coconut source)
            else secondsToNominalDiffTime)  #1599 (line in Coconut source)


        return _coconut_tail_call_of(withScientific)(cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, _coconut_where_to_diff_time_0), 0, False)), v)  #1595 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1596 (line in Coconut source)

deriveJSON(defaultOptions._replace(constructorTagModifier=((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))))(DayOfWeek)  #1603 (line in Coconut source)


@instance(Fixed)  #1606 (line in Coconut source)
class _FixedJSON():  #1607 (line in Coconut source)
    @_coconut_tco  #1608 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1608 (line in Coconut source)
        return _coconut_tail_call_of(_number)(_Fraction(T.cast(Fixed, self)))  #1608 (line in Coconut source)


    @classmethod  #1610 (line in Coconut source)
    @_coconut_tco  #1611 (line in Coconut source)
    def __parseJSON__(cls, v: Value) -> Either:  #1611 (line in Coconut source)
        return _coconut_tail_call_of(withScientific)(  #1611 (line in Coconut source)
            cls.__name__, _coconut_base_compose(_exact, (_coconut_partial(fmap, cls), 0, False)), v)  #1612 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1611 (line in Coconut source)

@instance(_Fraction)  #1616 (line in Coconut source)
class _RatioJSON():  #1617 (line in Coconut source)
    @_coconut_tco  #1618 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1618 (line in Coconut source)
        return _coconut_tail_call_of(object)(  #1619 (line in Coconut source)
            numerator=T.cast(_Fraction, self).numerator,  #1620 (line in Coconut source)
            denominator=T.cast(_Fraction, self).denominator)  #1621 (line in Coconut source)


    @staticmethod  #1624 (line in Coconut source)
    @_coconut_tco  #1625 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1625 (line in Coconut source)
        return _coconut_tail_call_of(withObject("Rational", lambda o: (_both)(field(o, "numerator", int), field(o, "denominator", int)), v).__bind__)(  #1626 (line in Coconut source)
            _ratio)  #1627 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1626 (line in Coconut source)

if TYPE_CHECKING:  #1631 (line in Coconut source)
    @_coconut_tco  #1631 (line in Coconut source)
    def _ratio(parts: (_coconut.typing.Tuple[int, int])) -> Either:  #1631 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #1631 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #1631 (line in Coconut source)
                pass  #1631 (line in Coconut source)
            else:  #1631 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #1631 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #1633 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2 and _coconut.bool():  #1633 (line in Coconut source)
            _coconut_case_item_29 = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #1633 (line in Coconut source)
            assert _coconut_case_item_29 == 0  #1633 (line in Coconut source)
            return Left("Ratio has zero denominator")  #1633 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #1634 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #1634 (line in Coconut source)
            n = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #1634 (line in Coconut source)
            d = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #1634 (line in Coconut source)
            return Right(_Fraction(n, d))  #1634 (line in Coconut source)


        raise _coconut.NotImplementedError  #1631 (line in Coconut source)
else:  #1631 (line in Coconut source)
    @_coconut_tco  #1631 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[int, int])', "return": 'Either'})  #1631 (line in Coconut source)
    def _ratio(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1631 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #1631 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1631 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1631 (line in Coconut source)
        if not _coconut_match_check_15:  #1633 (line in Coconut source)
            if not TYPE_CHECKING:  #1633 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #1633 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #1633 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1633 (line in Coconut source)
                    _coconut_match_temp_172 = _coconut_match_args[0]  #1633 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_172, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_172, _coconut.list) or _coconut.isinstance(_coconut_match_temp_172, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_172, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_172) == 2) and (_coconut_match_temp_172[1] == 0):  #1633 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1633 (line in Coconut source)
                            _coconut_match_check_15 = True  #1633 (line in Coconut source)
                if _coconut_match_check_15:  #1633 (line in Coconut source)
                    if _coconut_match_check_15 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_172, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_172, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_172, _coconut.str_like_types)):  #1633 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, 0))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1633 (line in Coconut source)

                    return _coconut_tail_call_of(Left)("Ratio has zero denominator")  #1633 (line in Coconut source)

        if not _coconut_match_check_15:  #1634 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #1634 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1634 (line in Coconut source)
                    _coconut_match_temp_173 = _coconut_match_args[0]  #1634 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_173, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_173, _coconut.list) or _coconut.isinstance(_coconut_match_temp_173, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_173, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_173) == 2):  #1634 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_173[0]  #1634 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_173[1]  #1634 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1634 (line in Coconut source)
                            _coconut_match_check_15 = True  #1634 (line in Coconut source)
                if _coconut_match_check_15:  #1634 (line in Coconut source)
                    n = _coconut_match_set_name_n  #1634 (line in Coconut source)
                    d = _coconut_match_set_name_d  #1634 (line in Coconut source)
                    if _coconut_match_check_15 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_173, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_173, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_173, _coconut.str_like_types)):  #1634 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1634 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(_Fraction(n, d))  #1634 (line in Coconut source)



        if _coconut_match_check_15 is False:  #1631 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ratio', _coconut_match_args, _coconut_match_kwargs)  #1631 (line in Coconut source)




@instance(NonEmpty)  #1637 (line in Coconut source)
class _NonEmptyJSON():  #1638 (line in Coconut source)
    @_coconut_tco  # type: ignore  #1639 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1639 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)([self.head, *self.tail])  # type: ignore  #1639 (line in Coconut source)


    @staticmethod  #1641 (line in Coconut source)
    @_coconut_tco  #1642 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1642 (line in Coconut source)
        return _coconut_tail_call_of(_parse(  #1642 (line in Coconut source)
            T.List[tp], v  #1643 (line in Coconut source)
            ).__bind__)(_nonempty)  #1644 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1642 (line in Coconut source)

if TYPE_CHECKING:  #1647 (line in Coconut source)
    @_coconut_tco  #1647 (line in Coconut source)
    def _nonempty(xs: T.List[T.Any]) -> Either:  #1647 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #1649 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) >= 1:  #1649 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #1649 (line in Coconut source)
            _coconut_case_xs_0 = _coconut.list(xs)[1:]  #1649 (line in Coconut source)
            return Right(NonEmpty(x, _coconut_case_xs_0))  #1649 (line in Coconut source)
        return Left("parsing NonEmpty failed, unexpected empty list")  #1650 (line in Coconut source)


else:  #1647 (line in Coconut source)
    @_coconut_tco  #1647 (line in Coconut source)
    @_coconut_match_params('1 xs', {"xs": 'T.List[T.Any]', "return": 'Either'})  #1647 (line in Coconut source)
    def _nonempty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1647 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #1647 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1647 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1647 (line in Coconut source)
        if not _coconut_match_check_16:  #1649 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1649 (line in Coconut source)
                _coconut_match_temp_174 = _coconut_match_args[0]  #1649 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_174, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_174, _coconut.list) or _coconut.isinstance(_coconut_match_temp_174, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_174, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_174) >= 1):  #1649 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_174[0]  #1649 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut.list(_coconut_match_temp_174)[1:]  #1649 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_175  #1649 (line in Coconut source)
                    if not _coconut_match_kwargs:  #1649 (line in Coconut source)
                        _coconut_match_check_16 = True  #1649 (line in Coconut source)
            if _coconut_match_check_16:  #1649 (line in Coconut source)
                x = _coconut_match_set_name_x  #1649 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #1649 (line in Coconut source)
                if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_174, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_174, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_174, _coconut.str_like_types)):  #1649 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x] + xs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1649 (line in Coconut source)

                return _coconut_tail_call_of(Right)(NonEmpty(x, xs))  #1649 (line in Coconut source)

        if not _coconut_match_check_16:  #1650 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1650 (line in Coconut source)
                if not _coconut_match_kwargs:  #1650 (line in Coconut source)
                    _coconut_match_check_16 = True  #1650 (line in Coconut source)
            if _coconut_match_check_16:  #1650 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parsing NonEmpty failed, unexpected empty list")  #1650 (line in Coconut source)



        if _coconut_match_check_16 is False:  #1647 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonempty', _coconut_match_args, _coconut_match_kwargs)  #1647 (line in Coconut source)




@instance(Seq)  #1653 (line in Coconut source)
class _SeqJSON():  #1654 (line in Coconut source)
    @_coconut_tco  #1655 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1655 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)(tuple(T.cast(T.Any, self)))  #1655 (line in Coconut source)


    @staticmethod  #1657 (line in Coconut source)
    @_coconut_tco  #1658 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1658 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: Seq(*xs), _parse(T.List[tp], v))  #1659 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1658 (line in Coconut source)

@instance(Node)  #1663 (line in Coconut source)
class _TreeJSON():  #1664 (line in Coconut source)
    """A Tree, as [its label, [its subtrees]]."""  #1665 (line in Coconut source)

    @_coconut_tco  # type: ignore  #1667 (line in Coconut source)
    def __toJSON__(self) -> Value:  # type: ignore  #1667 (line in Coconut source)
        return _coconut_tail_call_of(toJSON)((self.rootLabel, self.subForest))  # type: ignore  #1667 (line in Coconut source)


    @staticmethod  #1669 (line in Coconut source)
    @_coconut_tco  #1670 (line in Coconut source)
    def __parseJSON__(v: Value, tp: T.Any=T.Any) -> Either:  #1670 (line in Coconut source)
        if TYPE_CHECKING:  #1671 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1672 (line in Coconut source)
        else:  #1671 (line in Coconut source)
            @_coconut_tco  #1671 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #1671 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1671 (line in Coconut source)
                if TYPE_CHECKING:  #1671 (line in Coconut source)
                    _coconut_match_set_name_label = _coconut.unmatched  #1671 (line in Coconut source)
                    _coconut_match_set_name_forest = _coconut.unmatched  #1671 (line in Coconut source)
                    label = _coconut.unmatched  #1672 (line in Coconut source)
                    forest = _coconut.unmatched  #1672 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1671 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #1671 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #1671 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1671 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #1671 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1671 (line in Coconut source)
                _coconut_match_temp_176 = _coconut_match_args[0]  #1671 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_176, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_176, _coconut.list) or _coconut.isinstance(_coconut_match_temp_176, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_176, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_176) == 2)):  #1671 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1671 (line in Coconut source)
                _coconut_match_set_name_label = _coconut_match_temp_176[0]  #1671 (line in Coconut source)
                _coconut_match_set_name_forest = _coconut_match_temp_176[1]  #1671 (line in Coconut source)
                if _coconut_match_kwargs:  #1671 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((label, forest))', _coconut_match_args, _coconut_match_kwargs)  #1671 (line in Coconut source)
                label = _coconut_match_set_name_label  #1671 (line in Coconut source)
                forest = _coconut_match_set_name_forest  #1671 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_176, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_176, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_176, _coconut.str_like_types)):  #1671 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((label, forest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1671 (line in Coconut source)
                return _coconut_tail_call_of(Node)(label, forest)  #1672 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(  #1671 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(Node(label, forest)) for [label, forest] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #1672 (line in Coconut source)
            _parse(T.Tuple[tp, T.List[Node[tp]]], v))  #1671 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1671 (line in Coconut source)

@instance(These_)  #1676 (line in Coconut source)
class _TheseJSON():  #1677 (line in Coconut source)
    """{"This": x}, {"That": y}, or both."""  #1678 (line in Coconut source)

    @_coconut_tco  #1680 (line in Coconut source)
    def __toJSON__(self) -> Value:  #1680 (line in Coconut source)
        _coconut_case_match_to_7 = T.cast(These_[T.Any, T.Any], self)  #1681 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #1682 (line in Coconut source)
        if TYPE_CHECKING:  #1682 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #1682 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #1682 (line in Coconut source)
            x = _coconut.unmatched  #1682 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, This if TYPE_CHECKING or _coconut_type(This) is _coconut_type else _coconut_checkable(This)):  #1682 (line in Coconut source)
            _coconut_match_temp_177 = _coconut_match_fields(_coconut_case_match_to_7, This, 'This', 1)  # type: _coconut_matched_fields  #1682 (line in Coconut source)
            if _coconut_match_temp_177 is not None:  #1682 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_177[0]  #1682 (line in Coconut source)
                _coconut_case_match_check_7 = True  #1682 (line in Coconut source)
        if _coconut_case_match_check_7:  #1682 (line in Coconut source)
            x = _coconut_match_set_name_x  #1682 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #1682 (line in Coconut source)
            return _coconut_tail_call_of(object)(This=x)  #1682 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1683 (line in Coconut source)
            if TYPE_CHECKING:  #1683 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1683 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #1683 (line in Coconut source)
                y = _coconut.unmatched  #1683 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, That if TYPE_CHECKING or _coconut_type(That) is _coconut_type else _coconut_checkable(That)):  #1683 (line in Coconut source)
                _coconut_match_temp_178 = _coconut_match_fields(_coconut_case_match_to_7, That, 'That', 1)  # type: _coconut_matched_fields  #1683 (line in Coconut source)
                if _coconut_match_temp_178 is not None:  #1683 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_178[0]  #1683 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1683 (line in Coconut source)
            if _coconut_case_match_check_7:  #1683 (line in Coconut source)
                y = _coconut_match_set_name_y  #1683 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1683 (line in Coconut source)
                return _coconut_tail_call_of(object)(That=y)  #1683 (line in Coconut source)
        if _coconut_case_match_check_7 is False:  #1684 (line in Coconut source)
            if TYPE_CHECKING:  #1684 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1684 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #1684 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #1684 (line in Coconut source)
                x = _coconut.unmatched  #1684 (line in Coconut source)
                y = _coconut.unmatched  #1684 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, These if TYPE_CHECKING or _coconut_type(These) is _coconut_type else _coconut_checkable(These)):  #1684 (line in Coconut source)
                _coconut_match_temp_179 = _coconut_match_fields(_coconut_case_match_to_7, These, 'These', 2)  # type: _coconut_matched_fields  #1684 (line in Coconut source)
                if _coconut_match_temp_179 is not None:  #1684 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_179[0]  #1684 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_179[1]  #1684 (line in Coconut source)
                    _coconut_case_match_check_7 = True  #1684 (line in Coconut source)
            if _coconut_case_match_check_7:  #1684 (line in Coconut source)
                x = _coconut_match_set_name_x  #1684 (line in Coconut source)
                y = _coconut_match_set_name_y  #1684 (line in Coconut source)
            if _coconut_case_match_check_7 is True:  #1684 (line in Coconut source)
                return _coconut_tail_call_of(object)(This=x, That=y)  #1684 (line in Coconut source)

        if _coconut_case_match_check_7 is False:  #1681 (line in Coconut source)
            if TYPE_CHECKING:  #1681 (line in Coconut source)
                _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #1681 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(This, 1)[0] or This) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(That, 1)[0] or That) or _coconut.isinstance(_coconut_case_match_to_7, _coconut.unhandled_data_type(These, 2)[0] or These):  #1681 (line in Coconut source)
                    _coconut.match_already_handled()  #1681 (line in Coconut source)
                else:  #1681 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_7)  #1681 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_7)  #1681 (line in Coconut source)

        raise _coconut_MatchError('match T.cast(These_[T.Any, T.Any], self):', _coconut_case_match_to_7)  #1681 (line in Coconut source)


    @staticmethod  #1686 (line in Coconut source)
    @_coconut_tco  #1687 (line in Coconut source)
    def __parseJSON__(v: Value, a: T.Any=T.Any, b: T.Any=T.Any) -> Either:  #1687 (line in Coconut source)
        return _coconut_tail_call_of(withObject)("These", _coconut_partial(_parse_these, a, b), v)  #1688 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1688 (line in Coconut source)

@_coconut_tco  #1691 (line in Coconut source)
def _parse_these(a: T.Any, b: T.Any, obj: T.Mapping[str, Value]) -> Either:  #1691 (line in Coconut source)
    _coconut_case_match_to_8 = (set(obj), field(obj, "This", a), field(obj, "That", b))  #1692 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #1693 (line in Coconut source)
    if not TYPE_CHECKING:  #1693 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_8) if (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0)) else -1  #1693 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #1693 (line in Coconut source)
        if TYPE_CHECKING:  #1693 (line in Coconut source)
            _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #1693 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1693 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #1693 (line in Coconut source)
            x = _coconut.unmatched  #1693 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("This" in _coconut_case_match_to_8[0]):  #1693 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1693 (line in Coconut source)
            _coconut_case_match_check_8 = True  #1693 (line in Coconut source)
        if _coconut_case_match_check_8:  #1693 (line in Coconut source)
            x = _coconut_match_set_name_x  #1693 (line in Coconut source)
        if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1693 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", *()}, x, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1693 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #1693 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(This, x)  #1693 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1694 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #1694 (line in Coconut source)
            if TYPE_CHECKING:  #1694 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1694 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1694 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #1694 (line in Coconut source)
                y = _coconut.unmatched  #1694 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 1) and ("That" in _coconut_case_match_to_8[0]):  #1694 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1694 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1694 (line in Coconut source)
            if _coconut_case_match_check_8:  #1694 (line in Coconut source)
                y = _coconut_match_set_name_y  #1694 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1694 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"That", *()}, _, y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1694 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1694 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(That, y)  #1694 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #1695 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #1695 (line in Coconut source)
            if TYPE_CHECKING:  #1695 (line in Coconut source)
                _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #1695 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_8,)))  #1695 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #1695 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #1695 (line in Coconut source)
                x = _coconut.unmatched  #1695 (line in Coconut source)
                y = _coconut.unmatched  #1695 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_8) == 3) and (_coconut.isinstance(_coconut_case_match_to_8[0], _coconut.abc.Set)) and (_coconut.len(_coconut_case_match_to_8[0]) == 2) and ("This" in _coconut_case_match_to_8[0]) and ("That" in _coconut_case_match_to_8[0]):  #1695 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_case_match_to_8[1]  #1695 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_case_match_to_8[2]  #1695 (line in Coconut source)
                _coconut_case_match_check_8 = True  #1695 (line in Coconut source)
            if _coconut_case_match_check_8:  #1695 (line in Coconut source)
                x = _coconut_match_set_name_x  #1695 (line in Coconut source)
                y = _coconut_match_set_name_y  #1695 (line in Coconut source)
            if _coconut_case_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_8, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_8, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_8, _coconut.str_like_types)):  #1695 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ({"This", "That", *()}, x, y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1695 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #1695 (line in Coconut source)
            if TYPE_CHECKING:  #1695 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #1696 (line in Coconut source)
            else:  #1695 (line in Coconut source)
                @_coconut_tco  #1695 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #1695 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1695 (line in Coconut source)
                    if TYPE_CHECKING:  #1695 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #1695 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #1695 (line in Coconut source)
                        x = _coconut.unmatched  #1695 (line in Coconut source)
                        y = _coconut.unmatched  #1695 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1696 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1695 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #1695 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1695 (line in Coconut source)
                    _coconut_match_temp_180 = _coconut_match_args[0]  #1695 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_180, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_180, _coconut.list) or _coconut.isinstance(_coconut_match_temp_180, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_180, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_180) == 2)):  #1695 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1695 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_180[0]  #1695 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_180[1]  #1695 (line in Coconut source)
                    if _coconut_match_kwargs:  #1695 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #1695 (line in Coconut source)
                    x = _coconut_match_set_name_x  #1695 (line in Coconut source)
                    y = _coconut_match_set_name_y  #1695 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_180, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_180, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_180, _coconut.str_like_types)):  #1695 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1695 (line in Coconut source)
                    return _coconut_tail_call_of(These)(x, y)  #1696 (line in Coconut source)

            return _coconut_tail_call_of((fmap))(  #1695 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([(These(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), (_both)(x, y))  #1696 (line in Coconut source)
    return _coconut_tail_call_of(Left)("parsing These failed, expected 'This' or 'That' or both")  #1698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_these)  #1691 (line in Coconut source)


def _parse_version(text: str) -> Maybe[Version]:  #1701 (line in Coconut source)
    return ((nothing if  #1710 (line in Coconut source)
        (__coconut_none_coalesce_4__ := next((  #1702 (line in Coconut source)
                Just(version)  #1704 (line in Coconut source)
                for version, rest in readP_to_S(parseVersion, text)  #1705 (line in Coconut source)
                if not rest),  #1706 (line in Coconut source)
            None)) is None else __coconut_none_coalesce_4__))  #1708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_version)  #1701 (line in Coconut source)


@instance(Version)  #1714 (line in Coconut source)
class _VersionJSON():  #1715 (line in Coconut source)
    @_coconut_tco  #1716 (line in Coconut source)
    def __toJSONKey__(self) -> str:  #1716 (line in Coconut source)
        return _coconut_tail_call_of(showVersion)(T.cast(Version, self))  #1716 (line in Coconut source)


    def __toJSON__(self) -> Value:  #1718 (line in Coconut source)
        return String(showVersion(T.cast(Version, self)))  #1718 (line in Coconut source)


    @staticmethod  #1720 (line in Coconut source)
    @_coconut_tco  #1721 (line in Coconut source)
    def __parseJSONKey__(text: str) -> Either:  #1721 (line in Coconut source)
        return _coconut_tail_call_of(_parse_text)(  #1721 (line in Coconut source)
            "Version", _parse_version, text)  #1722 (line in Coconut source)


    @staticmethod  #1725 (line in Coconut source)
    @_coconut_tco  #1726 (line in Coconut source)
    def __parseJSON__(v: Value) -> Either:  #1726 (line in Coconut source)
        return _coconut_tail_call_of(withText)("Version", _coconut_partial(fromJSONKey, Version), v)  #1726 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #1726 (line in Coconut source)

__all__ = [  #1729 (line in Coconut source)
    "Value",  #1730 (line in Coconut source)
    "Object",  #1731 (line in Coconut source)
    "Array",  #1732 (line in Coconut source)
    "String",  #1733 (line in Coconut source)
    "Number",  #1734 (line in Coconut source)
    "Bool",  #1735 (line in Coconut source)
    "Null",  #1736 (line in Coconut source)
    "object",  #1737 (line in Coconut source)
    "pair",  #1738 (line in Coconut source)
    "emptyObject",  #1739 (line in Coconut source)
    "emptyArray",  #1740 (line in Coconut source)
    "toJSON",  #1741 (line in Coconut source)
    "encode",  #1742 (line in Coconut source)
    "encodePretty",  #1743 (line in Coconut source)
    "Result",  #1744 (line in Coconut source)
    "Error",  #1745 (line in Coconut source)
    "Success",  #1746 (line in Coconut source)
    "fromJSON",  #1747 (line in Coconut source)
    "parseJSON",  #1748 (line in Coconut source)
    "eitherDecode",  #1749 (line in Coconut source)
    "eitherDecodeStrict",  #1750 (line in Coconut source)
    "decode",  #1751 (line in Coconut source)
    "decodeStrict",  #1752 (line in Coconut source)
    "parseEither",  #1753 (line in Coconut source)
    "parseMaybe",  #1754 (line in Coconut source)
    "withObject",  #1755 (line in Coconut source)
    "withArray",  #1756 (line in Coconut source)
    "withText",  #1757 (line in Coconut source)
    "withScientific",  #1758 (line in Coconut source)
    "withBool",  #1759 (line in Coconut source)
    "field",  #1760 (line in Coconut source)
    "fieldMaybe", "_coconut_op_U2e_U21_U3d",  #1761 (line in Coconut source)
    "pairOmit",  #1763 (line in Coconut source)
    "explicitToField",  #1764 (line in Coconut source)
    "isEmptyArray",  #1765 (line in Coconut source)
    "SumEncoding",  #1766 (line in Coconut source)
    "TaggedObject",  #1767 (line in Coconut source)
    "UntaggedValue",  #1768 (line in Coconut source)
    "ObjectWithSingleField",  #1769 (line in Coconut source)
    "TwoElemArray",  #1770 (line in Coconut source)
    "defaultTaggedObject",  #1771 (line in Coconut source)
    "Options",  #1772 (line in Coconut source)
    "defaultOptions",  #1773 (line in Coconut source)
    "camelTo2",  #1774 (line in Coconut source)
    "omitField",  #1775 (line in Coconut source)
    "genericToJSON",  #1776 (line in Coconut source)
    "toJSONKey",  #1777 (line in Coconut source)
    "fromJSONKey",  #1778 (line in Coconut source)
    "genericParseJSON",  #1779 (line in Coconut source)
    "omittedField",  #1780 (line in Coconut source)
    "deriveJSON",  #1781 (line in Coconut source)
    "decodeStrictText",  #1782 (line in Coconut source)
    "eitherDecodeStrictText",  #1783 (line in Coconut source)
    "decode_",  #1784 (line in Coconut source)
    "eitherDecode_",  #1785 (line in Coconut source)
    "decodeStrict_",  #1786 (line in Coconut source)
    "eitherDecodeStrict_",  #1787 (line in Coconut source)
    "AesonException",  #1788 (line in Coconut source)
    "throwDecode",  #1789 (line in Coconut source)
    "throwDecodeStrict",  #1790 (line in Coconut source)
    "throwDecodeStrictText",  #1791 (line in Coconut source)
    "encodeFile",  #1792 (line in Coconut source)
    "decodeFileStrict",  #1793 (line in Coconut source)
    "eitherDecodeFileStrict",  #1794 (line in Coconut source)
    "decodeFileStrict_",  #1795 (line in Coconut source)
    "eitherDecodeFileStrict_",  #1796 (line in Coconut source)
    "withEmbeddedJSON",  #1797 (line in Coconut source)
    "typeMismatch",  #1798 (line in Coconut source)
    "unexpected",  #1799 (line in Coconut source)
    "parseFail",  #1800 (line in Coconut source)
    "modifyFailure",  #1801 (line in Coconut source)
    "prependFailure",  #1802 (line in Coconut source)
    "withPath", "_coconut_op_U3c_U3f_U3e",  #1803 (line in Coconut source)
    "explicitParseField",  #1805 (line in Coconut source)
    "explicitParseFieldMaybe",  #1806 (line in Coconut source)
    "explicitParseFieldMaybe_",  #1807 (line in Coconut source)
    "fieldMaybe_",  #1808 (line in Coconut source)
    "fieldOmit",  #1809 (line in Coconut source)
    "parseField",  #1810 (line in Coconut source)
    "parseFieldMaybe",  #1811 (line in Coconut source)
    "parseFieldMaybe_",  #1812 (line in Coconut source)
    "parseFieldOmit",  #1813 (line in Coconut source)
    "parseIndexedJSON",  #1814 (line in Coconut source)
    "listParser"]  #1815 (line in Coconut source)
