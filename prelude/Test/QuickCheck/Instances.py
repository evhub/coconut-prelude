#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d05c13f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Test/QuickCheck/Instances.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.QuickCheck.Instances: arbitrary and shrink for the types of the other
modules whose values can't be made just by filling in their fields: the
instances that QuickCheck itself has for base and containers, and those of
the quickcheck-instances package. arbitrary finds them without this being
imported, and gives

    arbitrary(UTCTime), arbitrary(Word8), arbitrary(Seq[str]), ...
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from fractions import Fraction as _Fraction  #12 (line in Coconut source)

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import liftA2  #14 (line in Coconut source)
from prelude.base.foldable import toList  #15 (line in Coconut source)
from prelude.base.instances import instance  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import maybe  #17 (line in Coconut source)
from prelude.base.types import Nothing  #17 (line in Coconut source)
from prelude.Data.Array import Array  #18 (line in Coconut source)
from prelude.Data.Array import listArray  #18 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #19 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #19 (line in Coconut source)
from prelude.Data.Decimal import Decimal  #20 (line in Coconut source)
from prelude.Data.DList import DList  #21 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #22 (line in Coconut source)
from prelude.Data.Int import FixedInt  #23 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #24 (line in Coconut source)
from prelude.Data.Sequence import Seq  #25 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #26 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #27 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #27 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #27 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #28 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #28 (line in Coconut source)
from prelude.Data.Time.LocalTime import minutesToTimeZone  #28 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToTime  #28 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeToTimeOfDay  #28 (line in Coconut source)
from prelude.Data.UUID import UUID  #35 (line in Coconut source)
from prelude.Data.Version import Version  #36 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #37 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #38 (line in Coconut source)
from prelude.Test.QuickCheck import Positive  #38 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #38 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #38 (line in Coconut source)
from prelude.Test.QuickCheck import oneof  #38 (line in Coconut source)
from prelude.Test.QuickCheck import shrink  #38 (line in Coconut source)
from prelude.Test.QuickCheck import shrinkIntegral  #38 (line in Coconut source)
from prelude.Test.QuickCheck import shrinkList  #38 (line in Coconut source)
from prelude.Test.QuickCheck import shrinkMap  #38 (line in Coconut source)
from prelude.Test.QuickCheck import sized  #38 (line in Coconut source)
import prelude.Data.Bimap as _Bimap  #50 (line in Coconut source)
import prelude.Data.Heap as _Heap  #51 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinVar import binVar as _binVar  #52 (line in Coconut source)
from prelude.Data.Histogram.Bin.BinVar import BinVar as _BinVar  #52 (line in Coconut source)
import prelude.Data.Histogram.Generic as _Histogram  #53 (line in Coconut source)
import prelude.Data.IntegerInterval as _IntegerInterval  #54 (line in Coconut source)
import prelude.Data.Interval as _I  #55 (line in Coconut source)
import prelude.Data.IntervalMap.Lazy as _IntervalMap  #56 (line in Coconut source)
import prelude.Data.IntervalSet as _IntervalSet  #57 (line in Coconut source)
import prelude.Data.MultiSet as _MultiSet  #58 (line in Coconut source)
import prelude.Data.Map.Ordered as _OMap  #59 (line in Coconut source)
import prelude.Data.OrdPSQ as _OrdPSQ  #60 (line in Coconut source)
import prelude.Data.Poly as _Poly  #61 (line in Coconut source)
import prelude.Data.Poly.Laurent as _Laurent  #62 (line in Coconut source)
import prelude.Data.Poly.Multi as _MultiPoly  #63 (line in Coconut source)
import prelude.Data.RTree as _RTree  #64 (line in Coconut source)
import prelude.Data.Set.Ordered as _OSet  #65 (line in Coconut source)
import prelude.Data.SortedList as _SortedList  #66 (line in Coconut source)
import prelude.Money as _Money  #67 (line in Coconut source)


def _via(  #70 (line in Coconut source)
    tp: T.Any,  #71 (line in Coconut source)
    via: _coconut.typing.Callable[..., T.Any],  #72 (line in Coconut source)
    to: _coconut.typing.Callable[[T.Any], T.Any],  #73 (line in Coconut source)
    back: _coconut.typing.Callable[[T.Any], T.Any]  #74 (line in Coconut source)
    ) -> None:  #75 (line in Coconut source)
    """
    Declare the instance of a type whose values to makes from those of the
    type that via gives for its arguments, and that back turns into one again.
    """  #79 (line in Coconut source)

    @instance(tp)  #81 (line in Coconut source)
    class _Via():  #82 (line in Coconut source)
        @staticmethod  #83 (line in Coconut source)
        @_coconut_tco  #84 (line in Coconut source)
        def __arbitrary__(*args: T.Any) -> Gen[T.Any]:  #84 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(  #84 (line in Coconut source)
                to,  #85 (line in Coconut source)
                arbitrary(via(*args)))  #84 (line in Coconut source)


        @_coconut_tco  #88 (line in Coconut source)
        def __shrink__(self, *args: T.Any) -> _coconut.typing.Iterable[T.Any]:  #88 (line in Coconut source)
            return _coconut_tail_call_of(shrinkMap)(  #88 (line in Coconut source)
                to, back, via(*args), self)  #89 (line in Coconut source)


        # Numbers:



        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Gen": lambda: Gen, "_coconut": lambda: _coconut})  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_via)  #70 (line in Coconut source)


@instance(FixedInt)  #96 (line in Coconut source)
class _FixedIntArbitrary(FixedInt):  #97 (line in Coconut source)
    @classmethod  #98 (line in Coconut source)
    @_coconut_tco  #99 (line in Coconut source)
    def __arbitrary__(cls) -> Gen[T.Any]:  #99 (line in Coconut source)
        lo, hi = int(cls.__minBound__()), int(cls.__maxBound__())  #100 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(  #101 (line in Coconut source)
            lambda n, r: cls(  #102 (line in Coconut source)
                r.randint(max(lo, -n), min(hi, n))  #103 (line in Coconut source)
                if r.random() < 0.8  #104 (line in Coconut source)
                else r.randint(lo, hi)))  #105 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #109 (line in Coconut source)
        return (map)(type(self), shrinkIntegral(int(self)))  #109 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #109 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #109 (line in Coconut source)

@instance(Natural)  #112 (line in Coconut source)
class _NaturalArbitrary(Natural):  #113 (line in Coconut source)
    @staticmethod  #114 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def __arbitrary__() -> Gen[T.Any]:  #115 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (Natural, 0, False)), arbitrary(int))  #115 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #117 (line in Coconut source)
        return (map)(Natural, shrinkIntegral(int(self)))  #117 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #117 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #117 (line in Coconut source)

@instance(Fixed)  #120 (line in Coconut source)
class _FixedArbitrary(Fixed):  #121 (line in Coconut source)
    @classmethod  #122 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def __arbitrary__(cls) -> Gen[T.Any]:  #123 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls.MkFixed, arbitrary(int))  #123 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #125 (line in Coconut source)
        return (map)(  #125 (line in Coconut source)
            type(self).MkFixed,  #126 (line in Coconut source)
            shrinkIntegral(self.__fromEnum__()))  #125 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #125 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #125 (line in Coconut source)

if TYPE_CHECKING:  #130 (line in Coconut source)
    _Ratio = _coconut.TypeAliasType("_Ratio", '(_coconut.typing.Tuple[int, Positive[int]])')  # type: _coconut.typing.TypeAlias  #130 (line in Coconut source)
else:  #130 (line in Coconut source)
    _Ratio = _coconut_type_alias('_Ratio', '(_coconut.typing.Tuple[int, Positive[int]])', _coconut.globals())  #130 (line in Coconut source)

if TYPE_CHECKING:  #131 (line in Coconut source)
    _Parts = _coconut.TypeAliasType("_Parts", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    _Parts = _coconut_type_alias('_Parts', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #131 (line in Coconut source)


if TYPE_CHECKING:  #133 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #136 (line in Coconut source)
else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #133 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #133 (line in Coconut source)
            _coconut_match_set_name_d = _coconut.unmatched  #133 (line in Coconut source)
            n = _coconut.unmatched  #136 (line in Coconut source)
            d = _coconut.unmatched  #136 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #133 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_0[0]  #133 (line in Coconut source)
        _coconut_match_set_name_d = _coconut_match_temp_0[1]  #133 (line in Coconut source)
        if _coconut_match_kwargs:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)
        n = _coconut_match_set_name_n  #133 (line in Coconut source)
        d = _coconut_match_set_name_d  #133 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #133 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)
        return _coconut_tail_call_of(_Fraction)(n, d.getPositive)  #136 (line in Coconut source)

_via(  #133 (line in Coconut source)
    _Fraction,  #134 (line in Coconut source)
    lambda: _Ratio,  #135 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #136 (line in Coconut source)
    lambda q: (q.numerator, Positive(q.denominator)))  #137 (line in Coconut source)
if TYPE_CHECKING:  #139 (line in Coconut source)
    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #139 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #139 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #139 (line in Coconut source)
            x = _coconut.unmatched  #139 (line in Coconut source)
            y = _coconut.unmatched  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[0]  #139 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #139 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_1[1]  #139 (line in Coconut source)
        if _coconut_match_kwargs:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)
        x = _coconut_match_set_name_x  #139 (line in Coconut source)
        y = _coconut_match_set_name_y  #139 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #139 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #139 (line in Coconut source)
        return _coconut_tail_call_of(complex)(x, y)  #139 (line in Coconut source)

_via(complex, lambda: _Parts, (((lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), lambda z: (z.real, z.imag))  #139 (line in Coconut source)


@instance(Decimal)  #142 (line in Coconut source)
class _DecimalArbitrary():  #143 (line in Coconut source)
    @staticmethod  #144 (line in Coconut source)
    @_coconut_tco  #145 (line in Coconut source)
    def __arbitrary__() -> Gen[Decimal]:  #145 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #145 (line in Coconut source)
            Decimal, choose((0, 12)), arbitrary(int))  #146 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[Decimal]:  #149 (line in Coconut source)
        _coconut_where_d_0 = T.cast(Decimal, self)  #153 (line in Coconut source)
        _coconut_where_smaller_0 = [Decimal(0, n) for n in (round(_coconut_where_d_0),) if _coconut_where_d_0.decimalPlaces]  #154 (line in Coconut source)


        # Strings:


        return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_smaller_0), lambda: map(  #150 (line in Coconut source)
            _coconut_partial(Decimal, _coconut_where_d_0.decimalPlaces), shrinkIntegral(_coconut_where_d_0.decimalMantissa)))))  #151 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #154 (line in Coconut source)

@instance(bytes)  #160 (line in Coconut source)
class _BytesArbitrary(bytes):  #161 (line in Coconut source)
    @staticmethod  #162 (line in Coconut source)
    @_coconut_tco  #163 (line in Coconut source)
    def __arbitrary__() -> Gen[bytes]:  #163 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(  #163 (line in Coconut source)
            lambda n, r: bytes((r.randrange(256) for _ in range(r.randint(0, n)))))  #164 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[bytes]:  #167 (line in Coconut source)
        return (map)(  #167 (line in Coconut source)
            bytes,  #168 (line in Coconut source)
            shrinkList(shrinkIntegral, list(self)))  #167 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #167 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #167 (line in Coconut source)

_via(CI, lambda a=str: a, mk, ((lambda _coconut_obj: _coconut_obj.original) if TYPE_CHECKING else _coconut.operator.attrgetter("original")))  #172 (line in Coconut source)


# Collections:


def _list_of(a: T.Any=int) -> T.Any:  #178 (line in Coconut source)
    return T.List[a]  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_of)  #178 (line in Coconut source)


_via(Seq, _list_of, lambda xs: Seq(*xs), toList)  #181 (line in Coconut source)
_via(DList, _list_of, _coconut_base_compose(tuple, (DList, 0, False)), toList)  #182 (line in Coconut source)
_via(_MultiSet.MultiSet, _list_of, _MultiSet.fromList, _MultiSet.toList)  #183 (line in Coconut source)
_via(_Heap.Heap, _list_of, _Heap.fromList, toList)  #184 (line in Coconut source)
_via(  #185 (line in Coconut source)
    _Bimap.Bimap, lambda a=int, b=int: T.List[T.Tuple[a, b]], _Bimap.fromList, _Bimap.toList)  #186 (line in Coconut source)
_via(  #188 (line in Coconut source)
    _OrdPSQ.OrdPSQ,  #189 (line in Coconut source)
    lambda k=int, p=int, v=int: T.List[T.Tuple[k, p, v]],  #190 (line in Coconut source)
    _OrdPSQ.fromList,  #191 (line in Coconut source)
    _OrdPSQ.toList)  #192 (line in Coconut source)
if TYPE_CHECKING:  #194 (line in Coconut source)
    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(listArray((lo, lo + len(xs) - 1), xs)) for [lo, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #197 (line in Coconut source)
else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #194 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        if TYPE_CHECKING:  #194 (line in Coconut source)
            _coconut_match_set_name_lo = _coconut.unmatched  #194 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut.unmatched  #194 (line in Coconut source)
            lo = _coconut.unmatched  #197 (line in Coconut source)
            xs = _coconut.unmatched  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, xs))', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_args[0]  #194 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, xs))', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)
        _coconut_match_set_name_lo = _coconut_match_temp_2[0]  #194 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut_match_temp_2[1]  #194 (line in Coconut source)
        if _coconut_match_kwargs:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, xs))', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)
        lo = _coconut_match_set_name_lo  #194 (line in Coconut source)
        xs = _coconut_match_set_name_xs  #194 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #194 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((lo, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #194 (line in Coconut source)
        return _coconut_tail_call_of(listArray)((lo, lo + len(xs) - 1), xs)  #197 (line in Coconut source)

_via(  #194 (line in Coconut source)
    Array,  #195 (line in Coconut source)
    lambda a=int: T.Tuple[int, T.List[a]],  #196 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(listArray((lo, lo + len(xs) - 1), xs)) for [lo, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #197 (line in Coconut source)
    lambda xs: (xs.arrBounds[0], toList(xs)))  #198 (line in Coconut source)


# Intervals:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #205 (line in Coconut source)
if TYPE_CHECKING:  #205 (line in Coconut source)
    _Ends = _coconut.TypeAliasType("_Ends", '(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_0], bool, Maybe[_coconut_typevar_A_0], bool])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    _Ends = _coconut_type_alias('_Ends', '(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_0], bool, Maybe[_coconut_typevar_A_0], bool])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #205 (line in Coconut source)



@_coconut_tco  #208 (line in Coconut source)
def _boundary(is_closed: bool) -> T.Any:  #208 (line in Coconut source)
    if is_closed:  #208 (line in Coconut source)
        return _coconut_tail_call_of(_I.Closed)()  #208 (line in Coconut source)
    return _coconut_tail_call_of(_I.Open)()  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_boundary)  #208 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _between(ends: _Ends[T.Any]) -> _I.Interval[T.Any]:  #211 (line in Coconut source)
    """An interval between two ends in either order, where Nothing is an infinite one."""  #212 (line in Coconut source)
    x, in1, y, in2 = ends  #213 (line in Coconut source)
    return _coconut_tail_call_of(_I.fromUnorderedBounds)(  #214 (line in Coconut source)
        (maybe(_I.NegInf(), _I.extended, x), _boundary(in1)),  #215 (line in Coconut source)
        (maybe(_I.PosInf(), _I.extended, y), _boundary(in2)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #211 (line in Coconut source)


def _ends_of(i: T.Any) -> _Ends[T.Any]:  #220 (line in Coconut source)
    (x, in1), (y, in2) = i.lower, i.upper  #221 (line in Coconut source)
    return (  #222 (line in Coconut source)
        Just(x.x) if _I.isFinite(x) else Nothing(),  #223 (line in Coconut source)
        in1 == _I.Closed(),  #224 (line in Coconut source)
        Just(y.x) if _I.isFinite(y) else Nothing(),  #225 (line in Coconut source)
        in2 == _I.Closed())  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends_of)  #220 (line in Coconut source)


_via(_I.Interval, lambda a=int: _Ends[a], _between, _ends_of)  #230 (line in Coconut source)
_via(  #231 (line in Coconut source)
    _IntegerInterval.IntegerInterval,  #232 (line in Coconut source)
    lambda: _Ends[int],  #233 (line in Coconut source)
    _coconut_base_compose(_between, (_IntegerInterval.fromInterval, 0, False)),  #234 (line in Coconut source)
    _ends_of)  #235 (line in Coconut source)
_via(  #237 (line in Coconut source)
    _IntervalSet.IntervalSet,  #238 (line in Coconut source)
    lambda a=int: T.List[_I.Interval[a]],  #239 (line in Coconut source)
    _IntervalSet.fromList,  #240 (line in Coconut source)
    _IntervalSet.toList)  #241 (line in Coconut source)
_via(  #243 (line in Coconut source)
    _IntervalMap.IntervalMap,  #244 (line in Coconut source)
    lambda k=int, a=int: T.List[T.Tuple[_I.Interval[k], a]],  #245 (line in Coconut source)
    _IntervalMap.fromList,  #246 (line in Coconut source)
    _IntervalMap.toList)  #247 (line in Coconut source)


# Rectangles, and maps from them:


if TYPE_CHECKING:  #254 (line in Coconut source)
    _Corners = _coconut.TypeAliasType("_Corners", '(_coconut.typing.Tuple[float, float, float, float])')  # type: _coconut.typing.TypeAlias  #254 (line in Coconut source)
else:  #254 (line in Coconut source)
    _Corners = _coconut_type_alias('_Corners', '(_coconut.typing.Tuple[float, float, float, float])', _coconut.globals())  #254 (line in Coconut source)



@_coconut_tco  #257 (line in Coconut source)
def _rectangle(corners: _Corners) -> _RTree.MBB:  #257 (line in Coconut source)
    """The rectangle between two corners, whichever of them is first."""  #258 (line in Coconut source)
    _coconut_where_x1_0, _coconut_where_y1_0, _coconut_where_x2_0, _coconut_where_y2_0 = corners  #260 (line in Coconut source)


    return _coconut_tail_call_of(_RTree.mbb)(min(_coconut_where_x1_0, _coconut_where_x2_0), min(_coconut_where_y1_0, _coconut_where_y2_0), max(_coconut_where_x1_0, _coconut_where_x2_0), max(_coconut_where_y1_0, _coconut_where_y2_0))  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rectangle)  #257 (line in Coconut source)


_via(_RTree.MBB, lambda: _Corners, _rectangle, tuple)  #263 (line in Coconut source)
_via(  #264 (line in Coconut source)
    _RTree.RTree,  #265 (line in Coconut source)
    lambda a=int: T.List[T.Tuple[_RTree.MBB, a]],  #266 (line in Coconut source)
    _RTree.fromList,  #267 (line in Coconut source)
    _RTree.toList)  #268 (line in Coconut source)


# Histograms, and their bins:


_coconut_type_expr_0 = lambda: not TYPE_CHECKING and (  #275 (line in Coconut source)
    _coconut.typing.Tuple[int, int])  #277 (line in Coconut source)
if TYPE_CHECKING:  #275 (line in Coconut source)
    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_Histogram.binI(min(x, y), max(x, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #278 (line in Coconut source)
else:  #275 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #275 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)
        if TYPE_CHECKING:  #275 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #275 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #275 (line in Coconut source)
            x = _coconut.unmatched  #278 (line in Coconut source)
            y = _coconut.unmatched  #278 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #278 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_args[0]  #275 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #275 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_3[1]  #275 (line in Coconut source)
        if _coconut_match_kwargs:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)
        x = _coconut_match_set_name_x  #275 (line in Coconut source)
        y = _coconut_match_set_name_y  #275 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #275 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #275 (line in Coconut source)
        return _coconut_tail_call_of(_Histogram.binI)(min(x, y), max(x, y))  #278 (line in Coconut source)

_via(  #275 (line in Coconut source)
    _Histogram.BinI, lambda: _coconut.Annotated['(_coconut.tuple[int, int])', _coconut_type_expr_0],  #276 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Histogram.binI(min(x, y), max(x, y))) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #278 (line in Coconut source)
    tuple)  #279 (line in Coconut source)
_coconut_type_expr_1 = lambda: not TYPE_CHECKING and (  #281 (line in Coconut source)
    _coconut.typing.Tuple[int, int, int])  #283 (line in Coconut source)
if TYPE_CHECKING:  #281 (line in Coconut source)
    _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(_Histogram.binIntStep(lo, abs(step) + 1, abs(n))) for [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #284 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #281 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        if TYPE_CHECKING:  #281 (line in Coconut source)
            _coconut_match_set_name_lo = _coconut.unmatched  #281 (line in Coconut source)
            _coconut_match_set_name_step = _coconut.unmatched  #281 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #281 (line in Coconut source)
            lo = _coconut.unmatched  #281 (line in Coconut source)
            step = _coconut.unmatched  #281 (line in Coconut source)
            n = _coconut.unmatched  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_args[0]  #281 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 3)):  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)
        _coconut_match_set_name_lo = _coconut_match_temp_4[0]  #281 (line in Coconut source)
        _coconut_match_set_name_step = _coconut_match_temp_4[1]  #281 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_4[2]  #281 (line in Coconut source)
        if _coconut_match_kwargs:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)
        lo = _coconut_match_set_name_lo  #281 (line in Coconut source)
        step = _coconut_match_set_name_step  #281 (line in Coconut source)
        n = _coconut_match_set_name_n  #281 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #281 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((lo, step, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #281 (line in Coconut source)
        return _coconut_tail_call_of(_Histogram.binIntStep)(lo, abs(step) + 1, abs(n))  #284 (line in Coconut source)

if TYPE_CHECKING:  #281 (line in Coconut source)
    _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((lo, step - 1, n)) for  #285 (line in Coconut source)
        [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #284 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #281 (line in Coconut source)
    def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        if TYPE_CHECKING:  #281 (line in Coconut source)
            _coconut_match_set_name_lo = _coconut.unmatched  #281 (line in Coconut source)
            _coconut_match_set_name_step = _coconut.unmatched  #281 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #281 (line in Coconut source)
            lo = _coconut.unmatched  #281 (line in Coconut source)
            step = _coconut.unmatched  #281 (line in Coconut source)
            n = _coconut.unmatched  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_args[0]  #281 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 3)):  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)
        _coconut_match_set_name_lo = _coconut_match_temp_5[0]  #281 (line in Coconut source)
        _coconut_match_set_name_step = _coconut_match_temp_5[1]  #281 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_5[2]  #281 (line in Coconut source)
        if _coconut_match_kwargs:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)
        lo = _coconut_match_set_name_lo  #281 (line in Coconut source)
        step = _coconut_match_set_name_step  #281 (line in Coconut source)
        n = _coconut_match_set_name_n  #281 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #281 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((lo, step, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #281 (line in Coconut source)
        return (lo, step - 1, n)  #285 (line in Coconut source)

_via(  #281 (line in Coconut source)
    _Histogram.BinInt, lambda: _coconut.Annotated['(_coconut.tuple[int, int, int])', _coconut_type_expr_1],  #282 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Histogram.binIntStep(lo, abs(step) + 1, abs(n))) for [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)),  #284 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([((lo, step - 1, n)) for [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)))  #285 (line in Coconut source)
_coconut_type_expr_2 = lambda: not TYPE_CHECKING and (  #287 (line in Coconut source)
    _coconut.typing.Tuple[float, float, int])  #289 (line in Coconut source)
if TYPE_CHECKING:  #287 (line in Coconut source)
    _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(_Histogram.binDstep(lo, abs(step) + 1, abs(n) + 1)) for [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #290 (line in Coconut source)
else:  #287 (line in Coconut source)
    @_coconut_tco  #287 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #287 (line in Coconut source)
    def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)
        if TYPE_CHECKING:  #287 (line in Coconut source)
            _coconut_match_set_name_lo = _coconut.unmatched  #287 (line in Coconut source)
            _coconut_match_set_name_step = _coconut.unmatched  #287 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #287 (line in Coconut source)
            lo = _coconut.unmatched  #287 (line in Coconut source)
            step = _coconut.unmatched  #287 (line in Coconut source)
            n = _coconut.unmatched  #287 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #287 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #287 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_args[0]  #287 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 3)):  #287 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #287 (line in Coconut source)
        _coconut_match_set_name_lo = _coconut_match_temp_6[0]  #287 (line in Coconut source)
        _coconut_match_set_name_step = _coconut_match_temp_6[1]  #287 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_6[2]  #287 (line in Coconut source)
        if _coconut_match_kwargs:  #287 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #287 (line in Coconut source)
        lo = _coconut_match_set_name_lo  #287 (line in Coconut source)
        step = _coconut_match_set_name_step  #287 (line in Coconut source)
        n = _coconut_match_set_name_n  #287 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #287 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((lo, step, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #287 (line in Coconut source)
        return _coconut_tail_call_of(_Histogram.binDstep)(lo, abs(step) + 1, abs(n) + 1)  #290 (line in Coconut source)

if TYPE_CHECKING:  #287 (line in Coconut source)
    _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([((lo, step - 1, n - 1)) for  #291 (line in Coconut source)
        [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #290 (line in Coconut source)
else:  #287 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #287 (line in Coconut source)
    def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)
        if TYPE_CHECKING:  #287 (line in Coconut source)
            _coconut_match_set_name_lo = _coconut.unmatched  #287 (line in Coconut source)
            _coconut_match_set_name_step = _coconut.unmatched  #287 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #287 (line in Coconut source)
            lo = _coconut.unmatched  #287 (line in Coconut source)
            step = _coconut.unmatched  #287 (line in Coconut source)
            n = _coconut.unmatched  #287 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #287 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #287 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[0]  #287 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 3)):  #287 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #287 (line in Coconut source)
        _coconut_match_set_name_lo = _coconut_match_temp_7[0]  #287 (line in Coconut source)
        _coconut_match_set_name_step = _coconut_match_temp_7[1]  #287 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_7[2]  #287 (line in Coconut source)
        if _coconut_match_kwargs:  #287 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #287 (line in Coconut source)
        lo = _coconut_match_set_name_lo  #287 (line in Coconut source)
        step = _coconut_match_set_name_step  #287 (line in Coconut source)
        n = _coconut_match_set_name_n  #287 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #287 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((lo, step, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #287 (line in Coconut source)
        return (lo, step - 1, n - 1)  #291 (line in Coconut source)

_via(  #287 (line in Coconut source)
    _Histogram.BinD, lambda: _coconut.Annotated['(_coconut.tuple[float, float, int])', _coconut_type_expr_2],  #288 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Histogram.binDstep(lo, abs(step) + 1, abs(n) + 1)) for [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)),  #290 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([((lo, step - 1, n - 1)) for [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7)))  #291 (line in Coconut source)
_coconut_type_expr_3 = lambda f: not TYPE_CHECKING and (  #293 (line in Coconut source)
    _coconut.typing.Tuple[f, f, int])  #295 (line in Coconut source)
if TYPE_CHECKING:  #293 (line in Coconut source)
    _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(_Histogram.binFstep(lo, abs(step) + 1, abs(n) + 1)) for [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #296 (line in Coconut source)
else:  #293 (line in Coconut source)
    @_coconut_tco  #293 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #293 (line in Coconut source)
    def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #293 (line in Coconut source)
        if TYPE_CHECKING:  #293 (line in Coconut source)
            _coconut_match_set_name_lo = _coconut.unmatched  #293 (line in Coconut source)
            _coconut_match_set_name_step = _coconut.unmatched  #293 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #293 (line in Coconut source)
            lo = _coconut.unmatched  #293 (line in Coconut source)
            step = _coconut.unmatched  #293 (line in Coconut source)
            n = _coconut.unmatched  #293 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #293 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #293 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #293 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #293 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_args[0]  #293 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 3)):  #293 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #293 (line in Coconut source)
        _coconut_match_set_name_lo = _coconut_match_temp_8[0]  #293 (line in Coconut source)
        _coconut_match_set_name_step = _coconut_match_temp_8[1]  #293 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_8[2]  #293 (line in Coconut source)
        if _coconut_match_kwargs:  #293 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #293 (line in Coconut source)
        lo = _coconut_match_set_name_lo  #293 (line in Coconut source)
        step = _coconut_match_set_name_step  #293 (line in Coconut source)
        n = _coconut_match_set_name_n  #293 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #293 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((lo, step, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #293 (line in Coconut source)
        return _coconut_tail_call_of(_Histogram.binFstep)(lo, abs(step) + 1, abs(n) + 1)  #296 (line in Coconut source)

if TYPE_CHECKING:  #293 (line in Coconut source)
    _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([((lo, step - 1, n - 1)) for  #297 (line in Coconut source)
        [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #296 (line in Coconut source)
else:  #293 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #293 (line in Coconut source)
    def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #293 (line in Coconut source)
        if TYPE_CHECKING:  #293 (line in Coconut source)
            _coconut_match_set_name_lo = _coconut.unmatched  #293 (line in Coconut source)
            _coconut_match_set_name_step = _coconut.unmatched  #293 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #293 (line in Coconut source)
            lo = _coconut.unmatched  #293 (line in Coconut source)
            step = _coconut.unmatched  #293 (line in Coconut source)
            n = _coconut.unmatched  #293 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #293 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #293 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #293 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #293 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_args[0]  #293 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 3)):  #293 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #293 (line in Coconut source)
        _coconut_match_set_name_lo = _coconut_match_temp_9[0]  #293 (line in Coconut source)
        _coconut_match_set_name_step = _coconut_match_temp_9[1]  #293 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_9[2]  #293 (line in Coconut source)
        if _coconut_match_kwargs:  #293 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, step, n))', _coconut_match_args, _coconut_match_kwargs)  #293 (line in Coconut source)
        lo = _coconut_match_set_name_lo  #293 (line in Coconut source)
        step = _coconut_match_set_name_step  #293 (line in Coconut source)
        n = _coconut_match_set_name_n  #293 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #293 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((lo, step, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #293 (line in Coconut source)
        return (lo, step - 1, n - 1)  #297 (line in Coconut source)

_via(  #293 (line in Coconut source)
    _Histogram.BinF,  #294 (line in Coconut source)
    lambda f=float: _coconut.Annotated['(_coconut.tuple[f, f, int])', _coconut_type_expr_3, f],  #295 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Histogram.binFstep(lo, abs(step) + 1, abs(n) + 1)) for [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8)),  #296 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([((lo, step - 1, n - 1)) for [lo, step, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_9)))  #297 (line in Coconut source)
_coconut_type_expr_4 = lambda: not TYPE_CHECKING and (  #299 (line in Coconut source)
    _coconut.typing.Tuple[float, float, int])  #301 (line in Coconut source)
if TYPE_CHECKING:  #299 (line in Coconut source)
    _coconut_lambda_10 = (lambda _coconut_lambda_arg_0: ([(_Histogram.logBinDN(abs(lo) + 1, abs(ratio) + 1.5, abs(n))) for [lo, ratio, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #302 (line in Coconut source)
else:  #299 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #299 (line in Coconut source)
    def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            _coconut_match_set_name_lo = _coconut.unmatched  #299 (line in Coconut source)
            _coconut_match_set_name_ratio = _coconut.unmatched  #299 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #299 (line in Coconut source)
            lo = _coconut.unmatched  #299 (line in Coconut source)
            ratio = _coconut.unmatched  #299 (line in Coconut source)
            n = _coconut.unmatched  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, ratio, n))', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_args[0]  #299 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 3)):  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, ratio, n))', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)
        _coconut_match_set_name_lo = _coconut_match_temp_10[0]  #299 (line in Coconut source)
        _coconut_match_set_name_ratio = _coconut_match_temp_10[1]  #299 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_10[2]  #299 (line in Coconut source)
        if _coconut_match_kwargs:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, ratio, n))', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)
        lo = _coconut_match_set_name_lo  #299 (line in Coconut source)
        ratio = _coconut_match_set_name_ratio  #299 (line in Coconut source)
        n = _coconut_match_set_name_n  #299 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #299 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((lo, ratio, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #299 (line in Coconut source)
        return _coconut_tail_call_of(_Histogram.logBinDN)(abs(lo) + 1, abs(ratio) + 1.5, abs(n))  #302 (line in Coconut source)

if TYPE_CHECKING:  #299 (line in Coconut source)
    _coconut_lambda_11 = (lambda _coconut_lambda_arg_0: ([((lo - 1, ratio - 1.5, n)) for  #303 (line in Coconut source)
        [lo, ratio, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #302 (line in Coconut source)
else:  #299 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #299 (line in Coconut source)
    def _coconut_lambda_11(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            _coconut_match_set_name_lo = _coconut.unmatched  #299 (line in Coconut source)
            _coconut_match_set_name_ratio = _coconut.unmatched  #299 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #299 (line in Coconut source)
            lo = _coconut.unmatched  #299 (line in Coconut source)
            ratio = _coconut.unmatched  #299 (line in Coconut source)
            n = _coconut.unmatched  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, ratio, n))', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_args[0]  #299 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 3)):  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, ratio, n))', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)
        _coconut_match_set_name_lo = _coconut_match_temp_11[0]  #299 (line in Coconut source)
        _coconut_match_set_name_ratio = _coconut_match_temp_11[1]  #299 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_11[2]  #299 (line in Coconut source)
        if _coconut_match_kwargs:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, ratio, n))', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)
        lo = _coconut_match_set_name_lo  #299 (line in Coconut source)
        ratio = _coconut_match_set_name_ratio  #299 (line in Coconut source)
        n = _coconut_match_set_name_n  #299 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #299 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((lo, ratio, n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #299 (line in Coconut source)
        return (lo - 1, ratio - 1.5, n)  #303 (line in Coconut source)

_via(  #299 (line in Coconut source)
    _Histogram.LogBinD, lambda: _coconut.Annotated['(_coconut.tuple[float, float, int])', _coconut_type_expr_4],  #300 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Histogram.logBinDN(abs(lo) + 1, abs(ratio) + 1.5, abs(n))) for [lo, ratio, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_10)),  #302 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([((lo - 1, ratio - 1.5, n)) for [lo, ratio, n] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_11)))  #303 (line in Coconut source)
_coconut_type_expr_5 = lambda a: not TYPE_CHECKING and (  #305 (line in Coconut source)
    _coconut.typing.Tuple[a, a, T.List[a]])  #307 (line in Coconut source)
if TYPE_CHECKING:  #305 (line in Coconut source)
    _coconut_lambda_12 = (lambda _coconut_lambda_arg_0: ([(_binVar(sorted({x, *zs, y if y != x else x + 1}))) for [x, y, zs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #308 (line in Coconut source)
else:  #305 (line in Coconut source)
    @_coconut_tco  #305 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #305 (line in Coconut source)
    def _coconut_lambda_12(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #305 (line in Coconut source)
        if TYPE_CHECKING:  #305 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #305 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #305 (line in Coconut source)
            _coconut_match_set_name_zs = _coconut.unmatched  #305 (line in Coconut source)
            x = _coconut.unmatched  #308 (line in Coconut source)
            y = _coconut.unmatched  #308 (line in Coconut source)
            zs = _coconut.unmatched  #308 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #305 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #305 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #305 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y, zs))', _coconut_match_args, _coconut_match_kwargs)  #305 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_args[0]  #305 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 3)):  #305 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y, zs))', _coconut_match_args, _coconut_match_kwargs)  #305 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #305 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_12[1]  #305 (line in Coconut source)
        _coconut_match_set_name_zs = _coconut_match_temp_12[2]  #305 (line in Coconut source)
        if _coconut_match_kwargs:  #305 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y, zs))', _coconut_match_args, _coconut_match_kwargs)  #305 (line in Coconut source)
        x = _coconut_match_set_name_x  #305 (line in Coconut source)
        y = _coconut_match_set_name_y  #305 (line in Coconut source)
        zs = _coconut_match_set_name_zs  #305 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #305 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y, zs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #305 (line in Coconut source)
        return _coconut_tail_call_of(_binVar)(sorted({x, *zs, y if y != x else x + 1}))  #308 (line in Coconut source)

if TYPE_CHECKING:  #305 (line in Coconut source)
    _coconut_lambda_13 = (lambda b: ((b.cuts[0], b.cuts[-1], list(b.cuts[1:-1]))))  #309 (line in Coconut source)
else:  #309 (line in Coconut source)
    def _coconut_lambda_13(b):  #309 (line in Coconut source)
        return (b.cuts[0], b.cuts[-1], list(b.cuts[1:-1]))  #309 (line in Coconut source)

_via(  #305 (line in Coconut source)
    _BinVar,  #306 (line in Coconut source)
    lambda a=float: _coconut.Annotated['(_coconut.tuple[a, a, T.List[a]])', _coconut_type_expr_5, a],  #307 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_binVar(sorted({x, *zs, y if y != x else x + 1}))) for [x, y, zs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_12)),  #308 (line in Coconut source)
    (((lambda b: ((b.cuts[0], b.cuts[-1], list(b.cuts[1:-1])))) if TYPE_CHECKING else _coconut_lambda_13)))  #309 (line in Coconut source)
_coconut_type_expr_6 = lambda a, b: not TYPE_CHECKING and (  #311 (line in Coconut source)
    _coconut.typing.Tuple[b, Maybe[(_coconut.typing.Tuple[a, a])], a, T.List[a]])  #313 (line in Coconut source)
if TYPE_CHECKING:  #311 (line in Coconut source)
    _coconut_lambda_14 = (lambda _coconut_lambda_arg_0: ([(_Histogram.histogramUO(  #314 (line in Coconut source)
            bins,  #315 (line in Coconut source)
            outside, _coconut_iter_getitem((_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #316 (line in Coconut source)
            (_coconut_eager_thunk(lambda: xs), lambda: cycle([x,]))))), _coconut.slice(None, _Histogram.nBins(bins))))) for  #317 (line in Coconut source)
        [bins, outside, x, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #314 (line in Coconut source)
else:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #311 (line in Coconut source)
    def _coconut_lambda_14(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
        if TYPE_CHECKING:  #311 (line in Coconut source)
            _coconut_match_set_name_bins = _coconut.unmatched  #311 (line in Coconut source)
            _coconut_match_set_name_outside = _coconut.unmatched  #311 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #311 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut.unmatched  #311 (line in Coconut source)
            bins = _coconut.unmatched  #311 (line in Coconut source)
            outside = _coconut.unmatched  #311 (line in Coconut source)
            x = _coconut.unmatched  #311 (line in Coconut source)
            xs = _coconut.unmatched  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((bins, outside, x, xs))', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_args[0]  #311 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 4)):  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((bins, outside, x, xs))', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
        _coconut_match_set_name_bins = _coconut_match_temp_13[0]  #311 (line in Coconut source)
        _coconut_match_set_name_outside = _coconut_match_temp_13[1]  #311 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_13[2]  #311 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut_match_temp_13[3]  #311 (line in Coconut source)
        if _coconut_match_kwargs:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((bins, outside, x, xs))', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
        bins = _coconut_match_set_name_bins  #311 (line in Coconut source)
        outside = _coconut_match_set_name_outside  #311 (line in Coconut source)
        x = _coconut_match_set_name_x  #311 (line in Coconut source)
        xs = _coconut_match_set_name_xs  #311 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #311 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((bins, outside, x, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #311 (line in Coconut source)
        return _coconut_tail_call_of(_Histogram.histogramUO)(bins, outside, _coconut_iter_getitem((_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: xs),  #314 (line in Coconut source)
                lambda: cycle([x,]))))), _coconut.slice(None, _Histogram.nBins(bins))))  #317 (line in Coconut source)

if TYPE_CHECKING:  #311 (line in Coconut source)
    # (the values are made smaller, but there are always as many)
    _coconut_lambda_15 = (lambda h: ((  #321 (line in Coconut source)
                h.bins,  #322 (line in Coconut source)
                h.outside,  #323 (line in Coconut source)
                h.histData[0] if h.histData else 0,  #324 (line in Coconut source)
                list(h.histData))))  #325 (line in Coconut source)
else:  #322 (line in Coconut source)
    def _coconut_lambda_15(h):  #322 (line in Coconut source)
        return (h.bins,  #322 (line in Coconut source)
                    h.outside,  #323 (line in Coconut source)
                    h.histData[0] if h.histData else 0,  #324 (line in Coconut source)
                    list(h.histData))  #325 (line in Coconut source)

_via(  #311 (line in Coconut source)
    _Histogram.Histogram,  #312 (line in Coconut source)
    lambda b=_Histogram.BinI, a=int: _coconut.Annotated['(_coconut.tuple[b, Maybe[(_coconut.tuple[a, a])], a, T.List[a]])', _coconut_type_expr_6, a, b],  #313 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Histogram.histogramUO(  #314 (line in Coconut source)
        bins,  #315 (line in Coconut source)
        outside, _coconut_iter_getitem((_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #316 (line in Coconut source)
        (_coconut_eager_thunk(lambda: xs), lambda: cycle([x,]))))), _coconut.slice(None, _Histogram.nBins(bins))))) for  #317 (line in Coconut source)
    [bins, outside, x, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_14)),  #314 (line in Coconut source)
        (((lambda h: ((  #321 (line in Coconut source)
            h.bins,  #322 (line in Coconut source)
            h.outside,  #323 (line in Coconut source)
            h.histData[0] if h.histData else 0,  #324 (line in Coconut source)
            list(h.histData)))) if TYPE_CHECKING else _coconut_lambda_15)))  #325 (line in Coconut source)


# Ordered containers, and polynomials:


_via(_OMap.OMap, lambda k=int, a=int: T.List[T.Tuple[k, a]], _OMap.fromList, _OMap.assocs)  #334 (line in Coconut source)
_via(_OSet.OSet, lambda a=int: T.List[a], _OSet.fromList, toList)  #335 (line in Coconut source)
_via(  #336 (line in Coconut source)
    _SortedList.SortedList,  #337 (line in Coconut source)
    lambda a=int: T.List[a],  #338 (line in Coconut source)
    _SortedList.toSortedList,  #339 (line in Coconut source)
    _SortedList.fromSortedList)  #340 (line in Coconut source)
_via(_Poly.Poly, lambda a=int: T.List[a], _Poly.toPoly, _coconut_base_compose(_Poly.unPoly, (list, 0, False)))  #342 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def _multi_poly(xs: T.List[T.Any]) -> T.Any:  #345 (line in Coconut source)
    """In X and Y, with few enough terms, whose powers are small enough, to multiply them."""  #346 (line in Coconut source)
    return _coconut_tail_call_of(_MultiPoly.toMultiPoly)((((p % 5, q % 5), c) for (p, q), c in xs[:6]))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_multi_poly)  #345 (line in Coconut source)


_via(  #350 (line in Coconut source)
    _MultiPoly.MultiPoly,  #351 (line in Coconut source)
    lambda a=int: T.List[T.Tuple[T.Tuple[int, int], a]],  #352 (line in Coconut source)
    _multi_poly,  #353 (line in Coconut source)
    lambda p: [(_powers_of_two(powers), c) for powers, c in _MultiPoly.unMultiPoly(p)])  #354 (line in Coconut source)


def _powers_of_two(powers: _coconut.typing.Sequence[int]) -> (_coconut.typing.Tuple[int, int]):  #358 (line in Coconut source)
    p, q = (*powers, 0, 0)[:2]  #359 (line in Coconut source)
    return (p, q)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_powers_of_two)  #358 (line in Coconut source)


if TYPE_CHECKING:  #363 (line in Coconut source)
    _coconut_lambda_16 = (lambda _coconut_lambda_arg_0: ([(_Laurent.toLaurent(offset, _Poly.toPoly(xs))) for [offset, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #366 (line in Coconut source)
else:  #363 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #363 (line in Coconut source)
    def _coconut_lambda_16(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #363 (line in Coconut source)
        if TYPE_CHECKING:  #363 (line in Coconut source)
            _coconut_match_set_name_offset = _coconut.unmatched  #363 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut.unmatched  #363 (line in Coconut source)
            offset = _coconut.unmatched  #366 (line in Coconut source)
            xs = _coconut.unmatched  #366 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #366 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #363 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #363 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((offset, xs))', _coconut_match_args, _coconut_match_kwargs)  #363 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_args[0]  #363 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #363 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((offset, xs))', _coconut_match_args, _coconut_match_kwargs)  #363 (line in Coconut source)
        _coconut_match_set_name_offset = _coconut_match_temp_14[0]  #363 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut_match_temp_14[1]  #363 (line in Coconut source)
        if _coconut_match_kwargs:  #363 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((offset, xs))', _coconut_match_args, _coconut_match_kwargs)  #363 (line in Coconut source)
        offset = _coconut_match_set_name_offset  #363 (line in Coconut source)
        xs = _coconut_match_set_name_xs  #363 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #363 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((offset, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #363 (line in Coconut source)
        return _coconut_tail_call_of(_Laurent.toLaurent)(offset, _Poly.toPoly(xs))  #366 (line in Coconut source)

_via(  #363 (line in Coconut source)
    _Laurent.Laurent,  #364 (line in Coconut source)
    lambda a=int: T.Tuple[int, T.List[a]],  #365 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Laurent.toLaurent(offset, _Poly.toPoly(xs))) for [offset, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_16)),  #366 (line in Coconut source)
    lambda p: (p.offset, [*p.poly,]))  #367 (line in Coconut source)


# Times:


_PICO = 10**12  #374 (line in Coconut source)
_DAY = 86400 * _PICO  #375 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def _picoseconds(low: int, high: int) -> Gen[int]:  #378 (line in Coconut source)
    """A length of time in a range, which is a whole number of seconds half of the time."""  #379 (line in Coconut source)
    return _coconut_tail_call_of(oneof)([  #380 (line in Coconut source)
        Gen(lambda _, r: r.randint(low // _PICO, high // _PICO) * _PICO),  #381 (line in Coconut source)
        Gen(lambda _, r: r.randint(low, high))])  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_picoseconds)  #378 (line in Coconut source)


def _shrink_picoseconds(pico: int) -> _coconut.typing.Iterable[int]:  #386 (line in Coconut source)
    """First to a whole number of seconds, and then to fewer of them."""  #387 (line in Coconut source)
    return (  #388 (line in Coconut source)
        (map)(_coconut_complex_partial(_coconut.operator.mul, {1: _PICO}, 2, ()), shrinkIntegral(pico // _PICO))  #389 (line in Coconut source)
        if pico % _PICO == 0  #390 (line in Coconut source)
        else (pico // _PICO * _PICO,))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_picoseconds)  #386 (line in Coconut source)


@instance(Day)  #395 (line in Coconut source)
class _DayArbitrary():  #396 (line in Coconut source)
    """Days in the decades around the start of 2000."""  #397 (line in Coconut source)

    @staticmethod  #399 (line in Coconut source)
    @_coconut_tco  #400 (line in Coconut source)
    def __arbitrary__() -> Gen[Day]:  #400 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(  #400 (line in Coconut source)
            lambda n, r: Day(_Y2K + r.randint(-n, n) * r.randint(1, 2 * n + 1)))  #401 (line in Coconut source)


    def __shrink__(  #404 (line in Coconut source)
        self) -> _coconut.typing.Iterable[Day]:  #405 (line in Coconut source)
        return (map)(_coconut_base_compose((_coconut_complex_partial(_coconut.operator.add, {1:  #406 (line in Coconut source)
            _Y2K}, 2, ())), (Day, 0, False)),  #407 (line in Coconut source)
            shrinkIntegral(T.cast(Day, self).toModifiedJulianDay - _Y2K))  #406 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #404 (line in Coconut source)

_Y2K = 51544  #411 (line in Coconut source)


@instance(DiffTime, NominalDiffTime)  #414 (line in Coconut source)
class _DiffTimeArbitrary():  #415 (line in Coconut source)
    @classmethod  #416 (line in Coconut source)
    @_coconut_tco  #417 (line in Coconut source)
    def __arbitrary__(cls) -> Gen[T.Any]:  #417 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #418 (line in Coconut source)
            T.cast(T.Any, cls),  #419 (line in Coconut source)
            sized(lambda n: _picoseconds(-n * 100 * _PICO, n * 100 * _PICO)))  #418 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #422 (line in Coconut source)
        return (map)(  #423 (line in Coconut source)
            T.cast(T.Any, type(self)),  #424 (line in Coconut source)
            _shrink_picoseconds(T.cast(DiffTime, self).picoseconds))  #423 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #423 (line in Coconut source)

@instance(UTCTime)  #428 (line in Coconut source)
class _UTCTimeArbitrary():  #429 (line in Coconut source)
    @staticmethod  #430 (line in Coconut source)
    @_coconut_tco  #431 (line in Coconut source)
    def __arbitrary__() -> Gen[UTCTime]:  #431 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #431 (line in Coconut source)
            UTCTime, arbitrary(Day), (fmap)(DiffTime, _picoseconds(0, _DAY - 1)))  #432 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[UTCTime]:  #435 (line in Coconut source)
        _coconut_where_day_0, _coconut_where_t_0 = T.cast(UTCTime, self)  #439 (line in Coconut source)


        return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (UTCTime(d, _coconut_where_t_0) for d in shrink(Day, _coconut_where_day_0)), lambda: (  #436 (line in Coconut source)
            UTCTime(_coconut_where_day_0, u) for u in shrink(DiffTime, _coconut_where_t_0)))))  #437 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #439 (line in Coconut source)

@instance(TimeOfDay)  #442 (line in Coconut source)
class _TimeOfDayArbitrary():  #443 (line in Coconut source)
    @staticmethod  #444 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    def __arbitrary__() -> Gen[TimeOfDay]:  #445 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #445 (line in Coconut source)
            _coconut_base_compose(DiffTime, (timeToTimeOfDay, 0, False)),  #446 (line in Coconut source)
            _picoseconds(0, _DAY - 1))  #445 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[TimeOfDay]:  #449 (line in Coconut source)
        return ((map)(_coconut_base_compose(DiffTime, (timeToTimeOfDay, 0, False)),  #451 (line in Coconut source)
            _shrink_picoseconds(timeOfDayToTime(T.cast(TimeOfDay, self)).picoseconds)))  #450 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #449 (line in Coconut source)

@instance(TimeZone)  #455 (line in Coconut source)
class _TimeZoneArbitrary():  #456 (line in Coconut source)
    @staticmethod  #457 (line in Coconut source)
    @_coconut_tco  #458 (line in Coconut source)
    def __arbitrary__() -> Gen[TimeZone]:  #458 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #458 (line in Coconut source)
            minutesToTimeZone,  #459 (line in Coconut source)
            choose((-12 * 60, 14 * 60)))  #458 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[TimeZone]:  #462 (line in Coconut source)
        return (map)(minutesToTimeZone, shrinkIntegral(T.cast(TimeZone, self).timeZoneMinutes))  #463 (line in Coconut source)


    # Identifiers:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #463 (line in Coconut source)

@instance(UUID)  #469 (line in Coconut source)
class _UUIDArbitrary():  #470 (line in Coconut source)
    @staticmethod  #471 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    def __arbitrary__() -> Gen[UUID]:  #472 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(lambda _, r: UUID(r.getrandbits(128)))  #472 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[UUID]:  #474 (line in Coconut source)
        return ()  #474 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #474 (line in Coconut source)

if TYPE_CHECKING:  #477 (line in Coconut source)
    _Branch = _coconut.TypeAliasType("_Branch", 'NonEmpty[Natural]')  # type: _coconut.typing.TypeAlias  #477 (line in Coconut source)
else:  #477 (line in Coconut source)
    _Branch = _coconut_type_alias('_Branch', 'NonEmpty[Natural]', _coconut.globals())  #477 (line in Coconut source)


_via(Version, lambda: _Branch, lambda branch: Version([int(n) for n in toList(branch)], []), lambda v: NonEmpty(  #479 (line in Coconut source)
    Natural(v.versionBranch[0]), (map)(Natural, v.versionBranch[1:])))  #480 (line in Coconut source)

# Money:

if TYPE_CHECKING:  #485 (line in Coconut source)
    _Positive = _coconut.TypeAliasType("_Positive", '(_coconut.typing.Tuple[Positive[int], Positive[int]])')  # type: _coconut.typing.TypeAlias  #485 (line in Coconut source)
else:  #485 (line in Coconut source)
    _Positive = _coconut_type_alias('_Positive', '(_coconut.typing.Tuple[Positive[int], Positive[int]])', _coconut.globals())  #485 (line in Coconut source)



@_coconut_tco  #488 (line in Coconut source)
def _ratio(x: _Positive) -> _Fraction:  #488 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x[0].getPositive, x[1].getPositive)  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #488 (line in Coconut source)


def _parts(r: _Fraction) -> _Positive:  #491 (line in Coconut source)
    return (Positive(r.numerator), Positive(r.denominator))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #491 (line in Coconut source)


if TYPE_CHECKING:  #494 (line in Coconut source)
    _coconut_lambda_17 = (lambda _coconut_lambda_arg_0: ([(_Money.Discrete(c, _ratio(size), amount)) for [c, size, amount] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #497 (line in Coconut source)
else:  #494 (line in Coconut source)
    @_coconut_tco  #494 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #494 (line in Coconut source)
    def _coconut_lambda_17(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #494 (line in Coconut source)
        if TYPE_CHECKING:  #494 (line in Coconut source)
            _coconut_match_set_name_c = _coconut.unmatched  #494 (line in Coconut source)
            _coconut_match_set_name_size = _coconut.unmatched  #494 (line in Coconut source)
            _coconut_match_set_name_amount = _coconut.unmatched  #494 (line in Coconut source)
            c = _coconut.unmatched  #494 (line in Coconut source)
            size = _coconut.unmatched  #494 (line in Coconut source)
            amount = _coconut.unmatched  #494 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #494 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #494 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #494 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #494 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_args[0]  #494 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 3)):  #494 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #494 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_match_temp_15[0]  #494 (line in Coconut source)
        _coconut_match_set_name_size = _coconut_match_temp_15[1]  #494 (line in Coconut source)
        _coconut_match_set_name_amount = _coconut_match_temp_15[2]  #494 (line in Coconut source)
        if _coconut_match_kwargs:  #494 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #494 (line in Coconut source)
        c = _coconut_match_set_name_c  #494 (line in Coconut source)
        size = _coconut_match_set_name_size  #494 (line in Coconut source)
        amount = _coconut_match_set_name_amount  #494 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #494 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c, size, amount))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #494 (line in Coconut source)
        return _coconut_tail_call_of(_Money.Discrete)(c, _ratio(size), amount)  #497 (line in Coconut source)

if TYPE_CHECKING:  #494 (line in Coconut source)
    _coconut_lambda_18 = (lambda _coconut_lambda_arg_0: ([((c, _parts(size), amount)) for [c, size, amount] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #498 (line in Coconut source)
else:  #494 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #494 (line in Coconut source)
    def _coconut_lambda_18(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #494 (line in Coconut source)
        if TYPE_CHECKING:  #494 (line in Coconut source)
            _coconut_match_set_name_c = _coconut.unmatched  #494 (line in Coconut source)
            _coconut_match_set_name_size = _coconut.unmatched  #494 (line in Coconut source)
            _coconut_match_set_name_amount = _coconut.unmatched  #494 (line in Coconut source)
            c = _coconut.unmatched  #494 (line in Coconut source)
            size = _coconut.unmatched  #494 (line in Coconut source)
            amount = _coconut.unmatched  #494 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #494 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #494 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #494 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #494 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_args[0]  #494 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 3)):  #494 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #494 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_match_temp_16[0]  #494 (line in Coconut source)
        _coconut_match_set_name_size = _coconut_match_temp_16[1]  #494 (line in Coconut source)
        _coconut_match_set_name_amount = _coconut_match_temp_16[2]  #494 (line in Coconut source)
        if _coconut_match_kwargs:  #494 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #494 (line in Coconut source)
        c = _coconut_match_set_name_c  #494 (line in Coconut source)
        size = _coconut_match_set_name_size  #494 (line in Coconut source)
        amount = _coconut_match_set_name_amount  #494 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #494 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c, size, amount))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #494 (line in Coconut source)
        return (c, _parts(size), amount)  #498 (line in Coconut source)

_via(  #494 (line in Coconut source)
    _Money.Discrete,  #495 (line in Coconut source)
    lambda c=str: T.Tuple[c, _Positive, int],  #496 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Money.Discrete(c, _ratio(size), amount)) for [c, size, amount] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_17)),  #497 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([((c, _parts(size), amount)) for [c, size, amount] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_18)))  #498 (line in Coconut source)
if TYPE_CHECKING:  #500 (line in Coconut source)
    _coconut_lambda_19 = (lambda _coconut_lambda_arg_0: ([(_Money.ExchangeRate(a, b, _ratio(rate))) for [a, b, rate] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #503 (line in Coconut source)
else:  #500 (line in Coconut source)
    @_coconut_tco  #500 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #500 (line in Coconut source)
    def _coconut_lambda_19(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #500 (line in Coconut source)
        if TYPE_CHECKING:  #500 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #500 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #500 (line in Coconut source)
            _coconut_match_set_name_rate = _coconut.unmatched  #500 (line in Coconut source)
            a = _coconut.unmatched  #500 (line in Coconut source)
            b = _coconut.unmatched  #500 (line in Coconut source)
            rate = _coconut.unmatched  #500 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #500 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #500 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #500 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #500 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_args[0]  #500 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 3)):  #500 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #500 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_match_temp_17[0]  #500 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_17[1]  #500 (line in Coconut source)
        _coconut_match_set_name_rate = _coconut_match_temp_17[2]  #500 (line in Coconut source)
        if _coconut_match_kwargs:  #500 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #500 (line in Coconut source)
        a = _coconut_match_set_name_a  #500 (line in Coconut source)
        b = _coconut_match_set_name_b  #500 (line in Coconut source)
        rate = _coconut_match_set_name_rate  #500 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #500 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b, rate))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #500 (line in Coconut source)
        return _coconut_tail_call_of(_Money.ExchangeRate)(a, b, _ratio(rate))  #503 (line in Coconut source)

if TYPE_CHECKING:  #500 (line in Coconut source)
    _coconut_lambda_20 = (lambda _coconut_lambda_arg_0: ([((a, b, _parts(rate))) for [a, b, rate] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #504 (line in Coconut source)
else:  #500 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #500 (line in Coconut source)
    def _coconut_lambda_20(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #500 (line in Coconut source)
        if TYPE_CHECKING:  #500 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #500 (line in Coconut source)
            _coconut_match_set_name_b = _coconut.unmatched  #500 (line in Coconut source)
            _coconut_match_set_name_rate = _coconut.unmatched  #500 (line in Coconut source)
            a = _coconut.unmatched  #500 (line in Coconut source)
            b = _coconut.unmatched  #500 (line in Coconut source)
            rate = _coconut.unmatched  #500 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #500 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #500 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #500 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #500 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_args[0]  #500 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 3)):  #500 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #500 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_match_temp_18[0]  #500 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_18[1]  #500 (line in Coconut source)
        _coconut_match_set_name_rate = _coconut_match_temp_18[2]  #500 (line in Coconut source)
        if _coconut_match_kwargs:  #500 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #500 (line in Coconut source)
        a = _coconut_match_set_name_a  #500 (line in Coconut source)
        b = _coconut_match_set_name_b  #500 (line in Coconut source)
        rate = _coconut_match_set_name_rate  #500 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #500 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b, rate))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #500 (line in Coconut source)
        return (a, b, _parts(rate))  #504 (line in Coconut source)

_via(  #500 (line in Coconut source)
    _Money.ExchangeRate,  #501 (line in Coconut source)
    lambda a=str, b=str: T.Tuple[a, b, _Positive],  #502 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Money.ExchangeRate(a, b, _ratio(rate))) for [a, b, rate] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_19)),  #503 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([((a, b, _parts(rate))) for [a, b, rate] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_20)))  #504 (line in Coconut source)


__all__: T.List[str] = []  #508 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #508 (line in Coconut source)
