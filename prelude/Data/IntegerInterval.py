#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x15d8838f

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../prelude-source/Data/IntegerInterval.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.IntegerInterval (from the data-interval package): intervals of integers,
whose finite ends are always closed.

    from prelude.Data.IntegerInterval import operator <=..<, operator <..<, operator <=..<=

    0 <=..< 10                          # 0 <=..<= 9
    memberCount(0 <=..< 10)             # Just(10)
    (1 <..< 2) == empty
    fromIntervalUnder(I.closed(0.5, 3.5)) == (1 <=..<= 3)

Everything else is the same as for the intervals of Data.Interval, whose
functions these are (see there for what the operators mean). A function that
gives something other than integers, as division and sqrt do, gives one of those.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import math as _math  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.deriving import deriving  #21 (line in Coconut source)
from prelude.base.deriving import Ord  #21 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.Data.Interval import allEQ  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import allGE  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import allGT  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import allLE  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import allLT  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import allNE  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import AnyInterval  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import Bound  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import Boundary  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import Closed  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import extended  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import Extended  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import extractSingleton  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import findEQ  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import findGE  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import findGT  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import findLE  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import findLT  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import findNE  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import Finite  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import hull  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import inf  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import intersection  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import Interval  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import isConnected  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import isFinite  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import isInfinite  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import isProperSubsetOf  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import isSingleton  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import isSubsetOf  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import lowerBound  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import lowerBound_  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import mapAntiMonotonic  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import mapMonotonic  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import member  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import NegInf  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import notMember  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import null  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import Open  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import pickup  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import pointwiseMax  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import pointwiseMin  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import PosInf  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import relate  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import someEQ  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import someGE  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import someGT  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import someLE  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import someLT  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import someNE  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import upperBound  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import upperBound_  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import width  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U21  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3d_U21  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3d_U3d_U21  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U2f_U3d_U21  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U3d_U21  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U21  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3f  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3d_U3f  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3d_U3d_U3f  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U2f_U3d_U3f  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U3d_U3f  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U3f  # NOQA (re-exported)  #79 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3f_U3f  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3c_U3d_U3f_U3f  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3d_U3d_U3f_U3f  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U2f_U3d_U3f_U3f  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U3d_U3f_U3f  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Data.Interval import _coconut_op_U3e_U3f_U3f  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Data.Interval import _python  #81 (line in Coconut source)
from prelude.Data.Interval import empty as _empty_interval  #81 (line in Coconut source)
from prelude.Data.Interval import interval as _interval  #81 (line in Coconut source)
from prelude.Data.Interval import singleton as _singleton  #81 (line in Coconut source)




if TYPE_CHECKING:  # type: ignore  #96 (line in Coconut source)
    class _coconut_data_fields_IntegerInterval(_coconut.data_own.contains, _coconut.NamedTuple("IntegerInterval", [("lower", 'Bound[int]'), ("upper", 'Bound[int]')])):  # type: ignore  #96 (line in Coconut source)
        pass  # type: ignore  #96 (line in Coconut source)
else:  # type: ignore  #96 (line in Coconut source)
    _coconut_data_fields_IntegerInterval = _coconut.NamedTuple("IntegerInterval", [("lower", 'Bound[int]'), ("upper", 'Bound[int]')])  # type: ignore  #96 (line in Coconut source)
@deriving(Ord)  #95 (line in Coconut source)
class IntegerInterval(_coconut_data_fields_IntegerInterval, AnyInterval[int]):  # type: ignore  #96 (line in Coconut source)
    """
    An interval of integers, made by interval, the operators, whole, empty,
    singleton, or the functions from Intervals.
    """  #100 (line in Coconut source)

    __slots__ = ()  # type: ignore  #96 (line in Coconut source)
    _coconut_is_data = True  # type: ignore  #96 (line in Coconut source)
    __match_args__ = ('lower', 'upper')  # type: ignore  #96 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  # type: ignore  #96 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  # type: ignore  #96 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  # type: ignore  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # type: ignore  #96 (line in Coconut source)
    def __eq__(self, other):  # type: ignore  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # type: ignore  #96 (line in Coconut source)
    def __hash__(self):  # type: ignore  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # type: ignore  #96 (line in Coconut source)
    if not TYPE_CHECKING:  # type: ignore  #96 (line in Coconut source)
        lower: Bound[int]  # type: ignore  #96 (line in Coconut source)
        upper: Bound[int]  # type: ignore  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # type: ignore  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # type: ignore  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # type: ignore  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # type: ignore  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lower, upper,) = _coconut.data_field_getters(2)  # type: ignore  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # type: ignore  #96 (line in Coconut source)

    @_coconut_tco  #102 (line in Coconut source)
    def __contains__(self, x: T.Any) -> bool:  #102 (line in Coconut source)
        return _coconut_tail_call_of(member)(x, self)  #102 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __repr__(self) -> str:  #104 (line in Coconut source)
        return _coconut_tail_call_of(_python)(self)  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def _with(self, lower: (_coconut.typing.Tuple[T.Any, Boundary]), upper: (_coconut.typing.Tuple[T.Any, Boundary])) -> T.Self:  #106 (line in Coconut source)
        return _coconut_tail_call_of(interval)(lower, upper)  # type: ignore  #107 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def _point(self, x: T.Any) -> AnyInterval[T.Any]:  #109 (line in Coconut source)
        if (isinstance)(x, int):  #110 (line in Coconut source)
            return _coconut_tail_call_of(singleton)(x)  #110 (line in Coconut source)
        return _coconut_tail_call_of(_singleton)(x)  #110 (line in Coconut source)


    if TYPE_CHECKING:  #112 (line in Coconut source)
        @_coconut_tco  #112 (line in Coconut source)
        def _pickup(self) -> Maybe[int]:  #112 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, IntegerInterval, 'IntegerInterval', 2)  # type: _coconut_matched_fields  #115 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, IntegerInterval, 'IntegerInterval', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
            if null(self):  #114 (line in Coconut source)
                return Nothing()  #114 (line in Coconut source)
            if _coconut.isinstance(self, IntegerInterval) and _coconut.bool():  #115 (line in Coconut source)
                x = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(IntegerInterval)(self))[0]  #115 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #115 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_0) == 2  #115 (line in Coconut source)
                _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #115 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Finite)  #115 (line in Coconut source)
                return Just(x)  #115 (line in Coconut source)
            if _coconut.isinstance(self, IntegerInterval) and _coconut.bool():  #116 (line in Coconut source)
                y = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(IntegerInterval)(self))[1]  #116 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #116 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_2) == 2  #116 (line in Coconut source)
                _coconut_case_item_3 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, Finite)  #116 (line in Coconut source)
                return Just(y)  #116 (line in Coconut source)
            return Just(0)  #117 (line in Coconut source)

    else:  #112 (line in Coconut source)
        @_coconut_tco  #112 (line in Coconut source)
        @_coconut_match_params('0 self', {"return": 'Maybe[int]'}, classdict=_coconut.locals())  #112 (line in Coconut source)
        def _pickup(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #112 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #112 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #112 (line in Coconut source)
            if not _coconut_match_check_0:  #114 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #114 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_0  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    self = _coconut_match_set_name_self  #114 (line in Coconut source)
                    if null(self):  #114 (line in Coconut source)

                        return _coconut_tail_call_of(Nothing)()  #114 (line in Coconut source)
                    else:  #114 (line in Coconut source)
                        _coconut_match_check_0 = False  #114 (line in Coconut source)

            if not _coconut_match_check_0:  #115 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
                if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #115 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, IntegerInterval):  #115 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, IntegerInterval, 'IntegerInterval', 2)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #115 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #115 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #115 (line in Coconut source)
                                _coconut_match_temp_4 = _coconut_match_temp_3[0]  #115 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_4, Finite):  #115 (line in Coconut source)
                                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                                    if _coconut_match_temp_5 is not None:  #115 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #115 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                            _coconut_match_check_0 = True  #115 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #115 (line in Coconut source)
                                        _coconut_match_check_0 = None  #115 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Finite, 'Finite', 1, ())  #115 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #115 (line in Coconut source)
                            _coconut_match_check_0 = None  #115 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, IntegerInterval, 'IntegerInterval', 2, ())  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    x = _coconut_match_set_name_x  #115 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #115 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(IntegerInterval((Finite(x), _), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #115 (line in Coconut source)

            if not _coconut_match_check_0:  #116 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
                if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, IntegerInterval):  #116 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, IntegerInterval, 'IntegerInterval', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #116 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[1]  #116 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #116 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut_match_temp_8[0]  #116 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_9, Finite):  #116 (line in Coconut source)
                                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                                    if _coconut_match_temp_10 is not None:  #116 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_10[0]  #116 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                            _coconut_match_check_0 = True  #116 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #116 (line in Coconut source)
                                        _coconut_match_check_0 = None  #116 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Finite, 'Finite', 1, ())  #116 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #116 (line in Coconut source)
                            _coconut_match_check_0 = None  #116 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, IntegerInterval, 'IntegerInterval', 2, ())  #116 (line in Coconut source)
                if _coconut_match_check_0:  #116 (line in Coconut source)
                    y = _coconut_match_set_name_y  #116 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #116 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(IntegerInterval(_, (Finite(y), _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(y)  #116 (line in Coconut source)

            if not _coconut_match_check_0:  #117 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #117 (line in Coconut source)
                if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_0 = True  #117 (line in Coconut source)
                if _coconut_match_check_0:  #117 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(0)  #117 (line in Coconut source)


            if not _coconut_match_check_0:  #112 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _pickup', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #112 (line in Coconut source)




    def _touches(self, other: AnyInterval[int]) -> bool:  #119 (line in Coconut source)
        return (self.upper[0] + 1 == other.lower[0] or other.upper[0] + 1 == self.lower[0])  #120 (line in Coconut source)


    @staticmethod  #123 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[IntegerInterval, str])]:  #124 (line in Coconut source)
        return [(interval(*tuple.__iter__(i)), rest)  #126 (line in Coconut source)
            for i, rest in Interval.__readsPrec__(d, s)]  #127 (line in Coconut source)


    #: whole :: IntegerInterval

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lower', 'upper'))  #125 (line in Coconut source)

whole: IntegerInterval = IntegerInterval((NegInf(), Open()), (PosInf(), Open()))  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)

#: empty :: IntegerInterval
empty: IntegerInterval = IntegerInterval((PosInf(), Open()), (NegInf(), Open()))  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def interval(  #138 (line in Coconut source)
    lower: (_coconut.typing.Tuple[_coconut.typing.Union[Extended[int], int], Boundary]),  #139 (line in Coconut source)
    upper: (_coconut.typing.Tuple[_coconut.typing.Union[Extended[int], int], Boundary])  #140 (line in Coconut source)
    ) -> IntegerInterval:  #141 (line in Coconut source)
    """
    interval :: (Extended Integer, Boundary)  -- lower bound and whether it is included
             -> (Extended Integer, Boundary)  -- upper bound and whether it is included
             -> IntegerInterval
    """  #146 (line in Coconut source)
    (x, in1), (y, in2) = lower, upper  #147 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))((x if in1 == Closed() else extended(x) + 1), (  #148 (line in Coconut source)
        y if in2 == Closed() else extended(y) - 1))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interval)  #138 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def closed(low: _coconut.typing.Union[Extended[int], int], high: _coconut.typing.Union[Extended[int], int]) -> IntegerInterval:  #153 (line in Coconut source)
    """
    closed, (<=..<=) :: Extended Integer -> Extended Integer -> IntegerInterval
    """  #156 (line in Coconut source)
    x, y = extended(low), extended(high)  #157 (line in Coconut source)
    if x < y or (x == y and isFinite(x)):  #163 (line in Coconut source)
        return _coconut_tail_call_of(IntegerInterval)(  #159 (line in Coconut source)
                (x, Closed() if isFinite(x) else Open()),  #160 (line in Coconut source)
                (y, Closed() if isFinite(y) else Open()))  #161 (line in Coconut source)
    return empty  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closed)  #153 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def closedOpen(low: _coconut.typing.Union[Extended[int], int], high: _coconut.typing.Union[Extended[int], int]) -> IntegerInterval:  #168 (line in Coconut source)
    """
    closedOpen, (<=..<) :: Extended Integer -> Extended Integer -> IntegerInterval
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(low, (extended(high) - 1))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closedOpen)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def openClosed(low: _coconut.typing.Union[Extended[int], int], high: _coconut.typing.Union[Extended[int], int]) -> IntegerInterval:  #175 (line in Coconut source)
    """
    openClosed, (<..<=) :: Extended Integer -> Extended Integer -> IntegerInterval
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))((extended(low) + 1), high)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(openClosed)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def open(low: _coconut.typing.Union[Extended[int], int], high: _coconut.typing.Union[Extended[int], int]) -> IntegerInterval:  #182 (line in Coconut source)
    """
    open, (<..<) :: Extended Integer -> Extended Integer -> IntegerInterval
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))((extended(low) + 1), (extended(high) - 1))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(open)  #182 (line in Coconut source)


_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d = closed  #189 (line in Coconut source)
_coconut_op_U3c_U3d_U2e_U2e_U3c = closedOpen  #190 (line in Coconut source)
_coconut_op_U3c_U2e_U2e_U3c_U3d = openClosed  #191 (line in Coconut source)
_coconut_op_U3c_U2e_U2e_U3c = open  #192 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def singleton(x: int) -> IntegerInterval:  #195 (line in Coconut source)
    """
    singleton :: Integer -> IntegerInterval
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(x, x)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #195 (line in Coconut source)


def intersections(intervals: _coconut.typing.Iterable[IntegerInterval]) -> IntegerInterval:  #202 (line in Coconut source)
    """
    intersections :: [IntegerInterval] -> IntegerInterval
    """  #205 (line in Coconut source)
    return reduce(intersection, intervals, whole)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersections)  #202 (line in Coconut source)


def hulls(intervals: _coconut.typing.Iterable[IntegerInterval]) -> IntegerInterval:  #209 (line in Coconut source)
    """
    hulls :: [IntegerInterval] -> IntegerInterval
    """  #212 (line in Coconut source)
    return reduce(hull, intervals, empty)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hulls)  #209 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def memberCount(i: IntegerInterval) -> Maybe[int]:  #216 (line in Coconut source)
        """
    memberCount :: IntegerInterval -> Maybe Integer
    -- how many integers are in it, unless it's unbounded
    """  #216 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        if null(i):  #222 (line in Coconut source)
            return Just(0)  #222 (line in Coconut source)
        if _coconut.isinstance(i, IntegerInterval) and _coconut.isinstance(i.lower, _coconut.abc.Sequence) and not _coconut.isinstance(i.lower, (_coconut.str, _coconut.bytes)) and _coconut.len(i.lower) == 2 and _coconut.isinstance(i.upper, _coconut.abc.Sequence) and not _coconut.isinstance(i.upper, (_coconut.str, _coconut.bytes)) and _coconut.len(i.upper) == 2 and _coconut.bool():  #223 (line in Coconut source)
            x = y = _coconut_sentinel  #223 (line in Coconut source)
            _coconut_case_item_4 = i.lower[0]  # pyright: ignore[reportGeneralTypeIssues]  #223 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Finite)  #223 (line in Coconut source)
            _coconut_case_item_5 = i.upper[0]  # pyright: ignore[reportGeneralTypeIssues]  #223 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Finite)  #223 (line in Coconut source)
            return Just(y - x + 1)  #223 (line in Coconut source)
        return Nothing()  #224 (line in Coconut source)


else:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params('0 i', {"i": 'IntegerInterval', "return": 'Maybe[int]'})  #216 (line in Coconut source)
    def memberCount(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)
        """
    memberCount :: IntegerInterval -> Maybe Integer
    -- how many integers are in it, unless it's unbounded
    """  #216 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #216 (line in Coconut source)
        if not _coconut_match_check_1:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #222 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_11  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_1 = True  #222 (line in Coconut source)
            if _coconut_match_check_1:  #222 (line in Coconut source)
                i = _coconut_match_set_name_i  #222 (line in Coconut source)
                if null(i):  #222 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(0)  #222 (line in Coconut source)
                else:  #222 (line in Coconut source)
                    _coconut_match_check_1 = False  #222 (line in Coconut source)

        if not _coconut_match_check_1:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, IntegerInterval):  #223 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, IntegerInterval, 'IntegerInterval', 2)  #223 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #223 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[0]  #223 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13[1]  #223 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2) and ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #223 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14[0]  #223 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_15[0]  #223 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_16, Finite)) and (_coconut.isinstance(_coconut_match_temp_17, Finite)):  #223 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                                if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #223 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_18[0]  #223 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_19[0]  #223 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #223 (line in Coconut source)
                                        _coconut_match_check_1 = True  #223 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #223 (line in Coconut source)
                                    _coconut_match_check_1 = None  #223 (line in Coconut source)
                                    _coconut_match_left_out_1 = (_coconut_match_temp_16, Finite, 'Finite', 1, ())  #223 (line in Coconut source)
            if _coconut_match_check_1:  #223 (line in Coconut source)
                x = _coconut_match_set_name_x  #223 (line in Coconut source)
                y = _coconut_match_set_name_y  #223 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #223 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(IntegerInterval((Finite(x), _), (Finite(y), _)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #223 (line in Coconut source)

                return _coconut_tail_call_of(Just)(y - x + 1)  #223 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #224 (line in Coconut source)



        if not _coconut_match_check_1:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def memberCount', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #216 (line in Coconut source)




if TYPE_CHECKING:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    def simplestIntegerWithin(i: IntegerInterval) -> Maybe[int]:  #227 (line in Coconut source)
        """
    simplestIntegerWithin :: IntegerInterval -> Maybe Integer
    -- the integer in it that's the nearest to 0
    """  #227 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        if null(i):  #233 (line in Coconut source)
            return Nothing()  #233 (line in Coconut source)
        if _coconut.isinstance(i, IntegerInterval) and _coconut.isinstance(i.lower, _coconut.abc.Sequence) and not _coconut.isinstance(i.lower, (_coconut.str, _coconut.bytes)) and _coconut.len(i.lower) == 2 and _coconut.bool():  #234 (line in Coconut source)
            x = _coconut_sentinel  #234 (line in Coconut source)
            _coconut_case_item_6 = i.lower[0]  # pyright: ignore[reportGeneralTypeIssues]  #234 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Finite)  #234 (line in Coconut source)
            if x > 0:  #234 (line in Coconut source)
                return Just(x)  #234 (line in Coconut source)
        if _coconut.isinstance(i, IntegerInterval) and _coconut.isinstance(i.upper, _coconut.abc.Sequence) and not _coconut.isinstance(i.upper, (_coconut.str, _coconut.bytes)) and _coconut.len(i.upper) == 2 and _coconut.bool():  #235 (line in Coconut source)
            y = _coconut_sentinel  #235 (line in Coconut source)
            _coconut_case_item_7 = i.upper[0]  # pyright: ignore[reportGeneralTypeIssues]  #235 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Finite)  #235 (line in Coconut source)
            if y < 0:  #235 (line in Coconut source)
                return Just(y)  #235 (line in Coconut source)
        return Just(0)  #236 (line in Coconut source)


else:  #227 (line in Coconut source)
    @_coconut_tco  #227 (line in Coconut source)
    @_coconut_match_params('0 i', {"i": 'IntegerInterval', "return": 'Maybe[int]'})  #227 (line in Coconut source)
    def simplestIntegerWithin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
        """
    simplestIntegerWithin :: IntegerInterval -> Maybe Integer
    -- the integer in it that's the nearest to 0
    """  #227 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
        if not _coconut_match_check_2:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("i" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("i")  #233 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_20  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_2 = True  #233 (line in Coconut source)
            if _coconut_match_check_2:  #233 (line in Coconut source)
                i = _coconut_match_set_name_i  #233 (line in Coconut source)
                if null(i):  #233 (line in Coconut source)

                    return _coconut_tail_call_of(Nothing)()  #233 (line in Coconut source)
                else:  #233 (line in Coconut source)
                    _coconut_match_check_2 = False  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, IntegerInterval):  #234 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, IntegerInterval, 'IntegerInterval', 2)  #234 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #234 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22[0]  #234 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 2):  #234 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_23[0]  #234 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_24, Finite):  #234 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                                if _coconut_match_temp_25 is not None:  #234 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_25[0]  #234 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                                        _coconut_match_check_2 = True  #234 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #234 (line in Coconut source)
                                    _coconut_match_check_2 = None  #234 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_24, Finite, 'Finite', 1, ())  #234 (line in Coconut source)
            if _coconut_match_check_2:  #234 (line in Coconut source)
                x = _coconut_match_set_name_x  #234 (line in Coconut source)
                if x > 0:  #234 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #234 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(IntegerInterval((Finite(x), _), _) if x > 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(x)  #234 (line in Coconut source)
                else:  #234 (line in Coconut source)
                    _coconut_match_check_2 = False  #234 (line in Coconut source)

        if not _coconut_match_check_2:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, IntegerInterval):  #235 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, IntegerInterval, 'IntegerInterval', 2)  #235 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #235 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_27[1]  #235 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list) or _coconut.isinstance(_coconut_match_temp_28, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_28) == 2):  #235 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_temp_28[0]  #235 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_29, Finite):  #235 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Finite, 'Finite', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                                if _coconut_match_temp_30 is not None:  #235 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_30[0]  #235 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                                        _coconut_match_check_2 = True  #235 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #235 (line in Coconut source)
                                    _coconut_match_check_2 = None  #235 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_29, Finite, 'Finite', 1, ())  #235 (line in Coconut source)
            if _coconut_match_check_2:  #235 (line in Coconut source)
                y = _coconut_match_set_name_y  #235 (line in Coconut source)
                if y < 0:  #235 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_28, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_28, _coconut.str_like_types)):  #235 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(IntegerInterval(_, (Finite(y), _)) if y < 0)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #235 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(y)  #235 (line in Coconut source)
                else:  #235 (line in Coconut source)
                    _coconut_match_check_2 = False  #235 (line in Coconut source)

        if not _coconut_match_check_2:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 1:  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_2 = True  #236 (line in Coconut source)
            if _coconut_match_check_2:  #236 (line in Coconut source)

                return _coconut_tail_call_of(Just)(0)  #236 (line in Coconut source)



        if not _coconut_match_check_2:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def simplestIntegerWithin', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #227 (line in Coconut source)




@_coconut_tco  #239 (line in Coconut source)
def toInterval(i: IntegerInterval) -> Interval[int]:  #239 (line in Coconut source)
    """
    toInterval :: Real r => IntegerInterval -> Interval r
    -- the interval of all of the numbers between the ends of i
    """  #243 (line in Coconut source)
    if null(i):  #244 (line in Coconut source)
        return _empty_interval  #244 (line in Coconut source)
    return _coconut_tail_call_of(_interval)(i.lower, i.upper)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toInterval)  #239 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def fromInterval(i: Interval[int]) -> IntegerInterval:  #247 (line in Coconut source)
    """
    fromInterval :: Interval Integer -> IntegerInterval
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(interval)(i.lower, i.upper)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromInterval)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def fromIntervalOver(i: Interval[T.Any]) -> IntegerInterval:  #254 (line in Coconut source)
    """
    fromIntervalOver :: RealFrac r => Interval r -> IntegerInterval
    -- the smallest interval of integers that has all of i between its ends
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(fmap(_math.floor, i.lower[0]), fmap(_math.ceil, i.upper[0]))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIntervalOver)  #254 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def fromIntervalUnder(i: Interval[T.Any]) -> IntegerInterval:  #262 (line in Coconut source)
    """
    fromIntervalUnder :: RealFrac r => Interval r -> IntegerInterval
    -- the integers that are in i
    """  #266 (line in Coconut source)
    (x, in1), (y, in2) = i.lower, i.upper  #267 (line in Coconut source)
    low, high = fmap(_math.ceil, x), fmap(_math.floor, y)  #268 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d))(  #269 (line in Coconut source)
        (low + 1 if in1 == Open() and low == x else low),  #270 (line in Coconut source)
        (high - 1 if in2 == Open() and high == y else high))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromIntervalUnder)  #262 (line in Coconut source)


__all__ = ["_coconut_op_U3c_U21", "_coconut_op_U3c_U3d_U21", "_coconut_op_U3d_U3d_U21", "_coconut_op_U2f_U3d_U21", "_coconut_op_U3e_U3d_U21", "_coconut_op_U3e_U21", "_coconut_op_U3c_U3f", "_coconut_op_U3c_U3d_U3f", "_coconut_op_U3d_U3d_U3f", "_coconut_op_U2f_U3d_U3f", "_coconut_op_U3e_U3d_U3f", "_coconut_op_U3e_U3f", "_coconut_op_U3c_U3f_U3f", "_coconut_op_U3c_U3d_U3f_U3f", "_coconut_op_U3d_U3d_U3f_U3f", "_coconut_op_U2f_U3d_U3f_U3f", "_coconut_op_U3e_U3d_U3f_U3f", "_coconut_op_U3e_U3f_U3f", "_coconut_op_U3c_U3d_U2e_U2e_U3c_U3d", "_coconut_op_U3c_U3d_U2e_U2e_U3c", "_coconut_op_U3c_U2e_U2e_U3c_U3d", "_coconut_op_U3c_U2e_U2e_U3c",  #275 (line in Coconut source)
    "allEQ",  #298 (line in Coconut source)
    "allGE",  #299 (line in Coconut source)
    "allGT",  #300 (line in Coconut source)
    "allLE",  #301 (line in Coconut source)
    "allLT",  #302 (line in Coconut source)
    "allNE",  #303 (line in Coconut source)
    "AnyInterval",  #304 (line in Coconut source)
    "Bound",  #305 (line in Coconut source)
    "Boundary",  #306 (line in Coconut source)
    "Closed",  #307 (line in Coconut source)
    "extended",  #308 (line in Coconut source)
    "Extended",  #309 (line in Coconut source)
    "extractSingleton",  #310 (line in Coconut source)
    "findEQ",  #311 (line in Coconut source)
    "findGE",  #312 (line in Coconut source)
    "findGT",  #313 (line in Coconut source)
    "findLE",  #314 (line in Coconut source)
    "findLT",  #315 (line in Coconut source)
    "findNE",  #316 (line in Coconut source)
    "Finite",  #317 (line in Coconut source)
    "hull",  #318 (line in Coconut source)
    "inf",  #319 (line in Coconut source)
    "intersection",  #320 (line in Coconut source)
    "Interval",  #321 (line in Coconut source)
    "isConnected",  #322 (line in Coconut source)
    "isFinite",  #323 (line in Coconut source)
    "isInfinite",  #324 (line in Coconut source)
    "isProperSubsetOf",  #325 (line in Coconut source)
    "isSingleton",  #326 (line in Coconut source)
    "isSubsetOf",  #327 (line in Coconut source)
    "lowerBound",  #328 (line in Coconut source)
    "lowerBound_",  #329 (line in Coconut source)
    "mapAntiMonotonic",  #330 (line in Coconut source)
    "mapMonotonic",  #331 (line in Coconut source)
    "member",  #332 (line in Coconut source)
    "NegInf",  #333 (line in Coconut source)
    "notMember",  #334 (line in Coconut source)
    "null",  #335 (line in Coconut source)
    "Open",  #336 (line in Coconut source)
    "pickup",  #337 (line in Coconut source)
    "pointwiseMax",  #338 (line in Coconut source)
    "pointwiseMin",  #339 (line in Coconut source)
    "PosInf",  #340 (line in Coconut source)
    "relate",  #341 (line in Coconut source)
    "someEQ",  #342 (line in Coconut source)
    "someGE",  #343 (line in Coconut source)
    "someGT",  #344 (line in Coconut source)
    "someLE",  #345 (line in Coconut source)
    "someLT",  #346 (line in Coconut source)
    "someNE",  #347 (line in Coconut source)
    "upperBound",  #348 (line in Coconut source)
    "upperBound_",  #349 (line in Coconut source)
    "width",  #350 (line in Coconut source)
    "IntegerInterval",  #351 (line in Coconut source)
    "whole",  #352 (line in Coconut source)
    "empty",  #353 (line in Coconut source)
    "interval",  #354 (line in Coconut source)
    "closed",  #355 (line in Coconut source)
    "closedOpen",  #356 (line in Coconut source)
    "openClosed",  #357 (line in Coconut source)
    "open",  #358 (line in Coconut source)
    "singleton",  #359 (line in Coconut source)
    "intersections",  #360 (line in Coconut source)
    "hulls",  #361 (line in Coconut source)
    "memberCount",  #362 (line in Coconut source)
    "simplestIntegerWithin",  #363 (line in Coconut source)
    "toInterval",  #364 (line in Coconut source)
    "fromInterval",  #365 (line in Coconut source)
    "fromIntervalOver",  #366 (line in Coconut source)
    "fromIntervalUnder"]  #367 (line in Coconut source)
