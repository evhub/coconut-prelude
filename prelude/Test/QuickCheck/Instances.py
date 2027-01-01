#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa51335d7

# Compiled with Coconut version 3.4.0-post_dev138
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
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
import prelude.Data.IntegerInterval as _IntegerInterval  #52 (line in Coconut source)
import prelude.Data.Interval as _I  #53 (line in Coconut source)
import prelude.Data.IntervalMap.Lazy as _IntervalMap  #54 (line in Coconut source)
import prelude.Data.IntervalSet as _IntervalSet  #55 (line in Coconut source)
import prelude.Data.MultiSet as _MultiSet  #56 (line in Coconut source)
import prelude.Data.Map.Ordered as _OMap  #57 (line in Coconut source)
import prelude.Data.OrdPSQ as _OrdPSQ  #58 (line in Coconut source)
import prelude.Data.Poly as _Poly  #59 (line in Coconut source)
import prelude.Data.Poly.Laurent as _Laurent  #60 (line in Coconut source)
import prelude.Data.Poly.Multi as _MultiPoly  #61 (line in Coconut source)
import prelude.Data.RTree as _RTree  #62 (line in Coconut source)
import prelude.Data.Set.Ordered as _OSet  #63 (line in Coconut source)
import prelude.Data.SortedList as _SortedList  #64 (line in Coconut source)
import prelude.Money as _Money  #65 (line in Coconut source)


def _via(  #68 (line in Coconut source)
    tp: T.Any,  #69 (line in Coconut source)
    via: _coconut.typing.Callable[..., T.Any],  #70 (line in Coconut source)
    to: _coconut.typing.Callable[[T.Any], T.Any],  #71 (line in Coconut source)
    back: _coconut.typing.Callable[[T.Any], T.Any]  #72 (line in Coconut source)
    ) -> None:  #73 (line in Coconut source)
    """
    Declare the instance of a type whose values to makes from those of the
    type that via gives for its arguments, and that back turns into one again.
    """  #77 (line in Coconut source)

    @instance(tp)  #79 (line in Coconut source)
    class _Via():  #80 (line in Coconut source)
        @staticmethod  #81 (line in Coconut source)
        @_coconut_tco  #82 (line in Coconut source)
        def __arbitrary__(*args: T.Any) -> Gen[T.Any]:  #82 (line in Coconut source)
            return _coconut_tail_call_of((fmap))(  #82 (line in Coconut source)
                to,  #83 (line in Coconut source)
                arbitrary(via(*args)))  #82 (line in Coconut source)


        @_coconut_tco  #86 (line in Coconut source)
        def __shrink__(self, *args: T.Any) -> _coconut.typing.Iterable[T.Any]:  #86 (line in Coconut source)
            return _coconut_tail_call_of(shrinkMap)(  #86 (line in Coconut source)
                to, back, via(*args), self)  #87 (line in Coconut source)


        # Numbers:



        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"T": lambda: T, "Gen": lambda: Gen, "_coconut": lambda: _coconut})  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_via)  #68 (line in Coconut source)


@instance(FixedInt)  #94 (line in Coconut source)
class _FixedIntArbitrary(FixedInt):  #95 (line in Coconut source)
    @classmethod  #96 (line in Coconut source)
    @_coconut_tco  #97 (line in Coconut source)
    def __arbitrary__(cls) -> Gen[T.Any]:  #97 (line in Coconut source)
        lo, hi = int(cls.__minBound__()), int(cls.__maxBound__())  #98 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(  #99 (line in Coconut source)
            lambda n, r: cls(  #100 (line in Coconut source)
                r.randint(max(lo, -n), min(hi, n))  #101 (line in Coconut source)
                if r.random() < 0.8  #102 (line in Coconut source)
                else r.randint(lo, hi)))  #103 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #107 (line in Coconut source)
        return (map)(type(self), shrinkIntegral(int(self)))  #107 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #107 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #107 (line in Coconut source)

@instance(Natural)  #110 (line in Coconut source)
class _NaturalArbitrary(Natural):  #111 (line in Coconut source)
    @staticmethod  #112 (line in Coconut source)
    @_coconut_tco  #113 (line in Coconut source)
    def __arbitrary__() -> Gen[T.Any]:  #113 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_base_compose(abs, (Natural, 0, False)), arbitrary(int))  #113 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #115 (line in Coconut source)
        return (map)(Natural, shrinkIntegral(int(self)))  #115 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #115 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #115 (line in Coconut source)

@instance(Fixed)  #118 (line in Coconut source)
class _FixedArbitrary(Fixed):  #119 (line in Coconut source)
    @classmethod  #120 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def __arbitrary__(cls) -> Gen[T.Any]:  #121 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(cls.MkFixed, arbitrary(int))  #121 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #123 (line in Coconut source)
        return (map)(  #123 (line in Coconut source)
            type(self).MkFixed,  #124 (line in Coconut source)
            shrinkIntegral(self.__fromEnum__()))  #123 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #123 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #123 (line in Coconut source)

if TYPE_CHECKING:  #128 (line in Coconut source)
    _Ratio = _coconut.TypeAliasType("_Ratio", '(_coconut.typing.Tuple[int, Positive[int]])')  # type: _coconut.typing.TypeAlias  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    _Ratio = _coconut_type_alias('_Ratio', '(_coconut.typing.Tuple[int, Positive[int]])', _coconut.globals())  #128 (line in Coconut source)

if TYPE_CHECKING:  #129 (line in Coconut source)
    _Parts = _coconut.TypeAliasType("_Parts", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    _Parts = _coconut_type_alias('_Parts', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #129 (line in Coconut source)


if TYPE_CHECKING:  #131 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #134 (line in Coconut source)
else:  #131 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #131 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)
        if TYPE_CHECKING:  #131 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #131 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #131 (line in Coconut source)
            n = _coconut_sentinel  #131 (line in Coconut source)
            d = _coconut_sentinel  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #131 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
        _coconut_match_set_name_n = _coconut_match_temp_0[0]  #131 (line in Coconut source)
        _coconut_match_set_name_d = _coconut_match_temp_0[1]  #131 (line in Coconut source)
        if _coconut_match_kwargs:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((n, d))', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
        n = _coconut_match_set_name_n  #131 (line in Coconut source)
        d = _coconut_match_set_name_d  #131 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #131 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((n, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #131 (line in Coconut source)
        return _coconut_tail_call_of(_Fraction)(n, d.getPositive)  #134 (line in Coconut source)

_via(  #131 (line in Coconut source)
    _Fraction,  #132 (line in Coconut source)
    lambda: _Ratio,  #133 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Fraction(n, d.getPositive)) for [n, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #134 (line in Coconut source)
    lambda q: (q.numerator, Positive(q.denominator)))  #135 (line in Coconut source)
if TYPE_CHECKING:  #137 (line in Coconut source)
    _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #137 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        if TYPE_CHECKING:  #137 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #137 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #137 (line in Coconut source)
            x = _coconut_sentinel  #137 (line in Coconut source)
            y = _coconut_sentinel  #137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[0]  #137 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #137 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_1[1]  #137 (line in Coconut source)
        if _coconut_match_kwargs:  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y))', _coconut_match_args, _coconut_match_kwargs)  #137 (line in Coconut source)
        x = _coconut_match_set_name_x  #137 (line in Coconut source)
        y = _coconut_match_set_name_y  #137 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #137 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)
        return _coconut_tail_call_of(complex)(x, y)  #137 (line in Coconut source)

_via(complex, lambda: _Parts, (((lambda _coconut_lambda_arg_0: ([(complex(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), lambda z: (z.real, z.imag))  #137 (line in Coconut source)


@instance(Decimal)  #140 (line in Coconut source)
class _DecimalArbitrary():  #141 (line in Coconut source)
    @staticmethod  #142 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def __arbitrary__() -> Gen[Decimal]:  #143 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #143 (line in Coconut source)
            Decimal, choose((0, 12)), arbitrary(int))  #144 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[Decimal]:  #147 (line in Coconut source)
        _coconut_where_d_0 = T.cast(Decimal, self)  #151 (line in Coconut source)
        _coconut_where_smaller_0 = [Decimal(0, n) for n in (round(_coconut_where_d_0),) if _coconut_where_d_0.decimalPlaces]  #152 (line in Coconut source)


        # Strings:


        return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_smaller_0), lambda: map(  #148 (line in Coconut source)
            _coconut_partial(Decimal, _coconut_where_d_0.decimalPlaces), shrinkIntegral(_coconut_where_d_0.decimalMantissa)))))  #149 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #152 (line in Coconut source)

@instance(bytes)  #158 (line in Coconut source)
class _BytesArbitrary(bytes):  #159 (line in Coconut source)
    @staticmethod  #160 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def __arbitrary__() -> Gen[bytes]:  #161 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(  #161 (line in Coconut source)
            lambda n, r: bytes((r.randrange(256) for _ in range(r.randint(0, n)))))  #162 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[bytes]:  #165 (line in Coconut source)
        return (map)(  #165 (line in Coconut source)
            bytes,  #166 (line in Coconut source)
            shrinkList(shrinkIntegral, list(self)))  #165 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #165 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #165 (line in Coconut source)

_via(CI, lambda a=str: a, mk, ((lambda _coconut_obj: _coconut_obj.original) if TYPE_CHECKING else _coconut.operator.attrgetter("original")))  #170 (line in Coconut source)


# Collections:


def _list_of(a: T.Any=int) -> T.Any:  #176 (line in Coconut source)
    return T.List[a]  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_list_of)  #176 (line in Coconut source)


_via(Seq, _list_of, lambda xs: Seq(*xs), toList)  #179 (line in Coconut source)
_via(DList, _list_of, _coconut_base_compose(tuple, (DList, 0, False)), toList)  #180 (line in Coconut source)
_via(_MultiSet.MultiSet, _list_of, _MultiSet.fromList, _MultiSet.toList)  #181 (line in Coconut source)
_via(_Heap.Heap, _list_of, _Heap.fromList, toList)  #182 (line in Coconut source)
_via(  #183 (line in Coconut source)
    _Bimap.Bimap, lambda a=int, b=int: T.List[T.Tuple[a, b]], _Bimap.fromList, _Bimap.toList)  #184 (line in Coconut source)
_via(  #186 (line in Coconut source)
    _OrdPSQ.OrdPSQ,  #187 (line in Coconut source)
    lambda k=int, p=int, v=int: T.List[T.Tuple[k, p, v]],  #188 (line in Coconut source)
    _OrdPSQ.fromList,  #189 (line in Coconut source)
    _OrdPSQ.toList)  #190 (line in Coconut source)
if TYPE_CHECKING:  #192 (line in Coconut source)
    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(listArray((lo, lo + len(xs) - 1), xs)) for [lo, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #195 (line in Coconut source)
else:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #192 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)
        if TYPE_CHECKING:  #192 (line in Coconut source)
            _coconut_match_set_name_lo = _coconut_sentinel  #192 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #192 (line in Coconut source)
            lo = _coconut_sentinel  #192 (line in Coconut source)
            xs = _coconut_sentinel  #192 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, xs))', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_args[0]  #192 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, xs))', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)
        _coconut_match_set_name_lo = _coconut_match_temp_2[0]  #192 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut_match_temp_2[1]  #192 (line in Coconut source)
        if _coconut_match_kwargs:  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((lo, xs))', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)
        lo = _coconut_match_set_name_lo  #192 (line in Coconut source)
        xs = _coconut_match_set_name_xs  #192 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #192 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((lo, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #192 (line in Coconut source)
        return _coconut_tail_call_of(listArray)((lo, lo + len(xs) - 1), xs)  #195 (line in Coconut source)

_via(  #192 (line in Coconut source)
    Array,  #193 (line in Coconut source)
    lambda a=int: T.Tuple[int, T.List[a]],  #194 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(listArray((lo, lo + len(xs) - 1), xs)) for [lo, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)),  #195 (line in Coconut source)
    lambda xs: (xs.arrBounds[0], toList(xs)))  #196 (line in Coconut source)


# Intervals:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #203 (line in Coconut source)
if TYPE_CHECKING:  #203 (line in Coconut source)
    _Ends = _coconut.TypeAliasType("_Ends", '(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_0], bool, Maybe[_coconut_typevar_A_0], bool])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    _Ends = _coconut_type_alias('_Ends', '(_coconut.typing.Tuple[Maybe[_coconut_typevar_A_0], bool, Maybe[_coconut_typevar_A_0], bool])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #203 (line in Coconut source)



@_coconut_tco  #206 (line in Coconut source)
def _boundary(is_closed: bool) -> T.Any:  #206 (line in Coconut source)
    if is_closed:  #206 (line in Coconut source)
        return _coconut_tail_call_of(_I.Closed)()  #206 (line in Coconut source)
    return _coconut_tail_call_of(_I.Open)()  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_boundary)  #206 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _between(ends: _Ends[T.Any]) -> _I.Interval[T.Any]:  #209 (line in Coconut source)
    """An interval between two ends in either order, where Nothing is an infinite one."""  #210 (line in Coconut source)
    x, in1, y, in2 = ends  #211 (line in Coconut source)
    return _coconut_tail_call_of(_I.fromUnorderedBounds)(  #212 (line in Coconut source)
        (maybe(_I.NegInf(), _I.extended, x), _boundary(in1)),  #213 (line in Coconut source)
        (maybe(_I.PosInf(), _I.extended, y), _boundary(in2)))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #209 (line in Coconut source)


def _ends_of(i: T.Any) -> _Ends[T.Any]:  #218 (line in Coconut source)
    (x, in1), (y, in2) = i.lower, i.upper  #219 (line in Coconut source)
    return (  #220 (line in Coconut source)
        Just(x.x) if _I.isFinite(x) else Nothing(),  #221 (line in Coconut source)
        in1 == _I.Closed(),  #222 (line in Coconut source)
        Just(y.x) if _I.isFinite(y) else Nothing(),  #223 (line in Coconut source)
        in2 == _I.Closed())  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends_of)  #218 (line in Coconut source)


_via(_I.Interval, lambda a=int: _Ends[a], _between, _ends_of)  #228 (line in Coconut source)
_via(  #229 (line in Coconut source)
    _IntegerInterval.IntegerInterval,  #230 (line in Coconut source)
    lambda: _Ends[int],  #231 (line in Coconut source)
    _coconut_base_compose(_between, (_IntegerInterval.fromInterval, 0, False)),  #232 (line in Coconut source)
    _ends_of)  #233 (line in Coconut source)
_via(  #235 (line in Coconut source)
    _IntervalSet.IntervalSet,  #236 (line in Coconut source)
    lambda a=int: T.List[_I.Interval[a]],  #237 (line in Coconut source)
    _IntervalSet.fromList,  #238 (line in Coconut source)
    _IntervalSet.toList)  #239 (line in Coconut source)
_via(  #241 (line in Coconut source)
    _IntervalMap.IntervalMap,  #242 (line in Coconut source)
    lambda k=int, a=int: T.List[T.Tuple[_I.Interval[k], a]],  #243 (line in Coconut source)
    _IntervalMap.fromList,  #244 (line in Coconut source)
    _IntervalMap.toList)  #245 (line in Coconut source)


# Rectangles, and maps from them:


if TYPE_CHECKING:  #252 (line in Coconut source)
    _Corners = _coconut.TypeAliasType("_Corners", '(_coconut.typing.Tuple[float, float, float, float])')  # type: _coconut.typing.TypeAlias  #252 (line in Coconut source)
else:  #252 (line in Coconut source)
    _Corners = _coconut_type_alias('_Corners', '(_coconut.typing.Tuple[float, float, float, float])', _coconut.globals())  #252 (line in Coconut source)



@_coconut_tco  #255 (line in Coconut source)
def _rectangle(corners: _Corners) -> _RTree.MBB:  #255 (line in Coconut source)
    """The rectangle between two corners, whichever of them is first."""  #256 (line in Coconut source)
    _coconut_where_x1_0, _coconut_where_y1_0, _coconut_where_x2_0, _coconut_where_y2_0 = corners  #258 (line in Coconut source)


    return _coconut_tail_call_of(_RTree.mbb)(min(_coconut_where_x1_0, _coconut_where_x2_0), min(_coconut_where_y1_0, _coconut_where_y2_0), max(_coconut_where_x1_0, _coconut_where_x2_0), max(_coconut_where_y1_0, _coconut_where_y2_0))  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rectangle)  #255 (line in Coconut source)


_via(_RTree.MBB, lambda: _Corners, _rectangle, tuple)  #261 (line in Coconut source)
_via(  #262 (line in Coconut source)
    _RTree.RTree,  #263 (line in Coconut source)
    lambda a=int: T.List[T.Tuple[_RTree.MBB, a]],  #264 (line in Coconut source)
    _RTree.fromList,  #265 (line in Coconut source)
    _RTree.toList)  #266 (line in Coconut source)


# Ordered containers, and polynomials:


_via(_OMap.OMap, lambda k=int, a=int: T.List[T.Tuple[k, a]], _OMap.fromList, _OMap.assocs)  #273 (line in Coconut source)
_via(_OSet.OSet, lambda a=int: T.List[a], _OSet.fromList, toList)  #274 (line in Coconut source)
_via(  #275 (line in Coconut source)
    _SortedList.SortedList,  #276 (line in Coconut source)
    lambda a=int: T.List[a],  #277 (line in Coconut source)
    _SortedList.toSortedList,  #278 (line in Coconut source)
    _SortedList.fromSortedList)  #279 (line in Coconut source)
_via(_Poly.Poly, lambda a=int: T.List[a], _Poly.toPoly, _coconut_base_compose(_Poly.unPoly, (list, 0, False)))  #281 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _multi_poly(xs: T.List[T.Any]) -> T.Any:  #284 (line in Coconut source)
    """In X and Y, with few enough terms, whose powers are small enough, to multiply them."""  #285 (line in Coconut source)
    return _coconut_tail_call_of(_MultiPoly.toMultiPoly)((((p % 5, q % 5), c) for (p, q), c in xs[:6]))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_multi_poly)  #284 (line in Coconut source)


_via(  #289 (line in Coconut source)
    _MultiPoly.MultiPoly,  #290 (line in Coconut source)
    lambda a=int: T.List[T.Tuple[T.Tuple[int, int], a]],  #291 (line in Coconut source)
    _multi_poly,  #292 (line in Coconut source)
    lambda p: [(_powers_of_two(powers), c) for powers, c in _MultiPoly.unMultiPoly(p)])  #293 (line in Coconut source)


def _powers_of_two(powers: _coconut.typing.Sequence[int]) -> (_coconut.typing.Tuple[int, int]):  #297 (line in Coconut source)
    p, q = (*powers, 0, 0)[:2]  #298 (line in Coconut source)
    return (p, q)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_powers_of_two)  #297 (line in Coconut source)


if TYPE_CHECKING:  #302 (line in Coconut source)
    _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_Laurent.toLaurent(offset, _Poly.toPoly(xs))) for [offset, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #305 (line in Coconut source)
else:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #302 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)
        if TYPE_CHECKING:  #302 (line in Coconut source)
            _coconut_match_set_name_offset = _coconut_sentinel  #302 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #302 (line in Coconut source)
            offset = _coconut_sentinel  #302 (line in Coconut source)
            xs = _coconut_sentinel  #302 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #305 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #302 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((offset, xs))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_args[0]  #302 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #302 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((offset, xs))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
        _coconut_match_set_name_offset = _coconut_match_temp_3[0]  #302 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut_match_temp_3[1]  #302 (line in Coconut source)
        if _coconut_match_kwargs:  #302 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((offset, xs))', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)
        offset = _coconut_match_set_name_offset  #302 (line in Coconut source)
        xs = _coconut_match_set_name_xs  #302 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #302 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((offset, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)
        return _coconut_tail_call_of(_Laurent.toLaurent)(offset, _Poly.toPoly(xs))  #305 (line in Coconut source)

_via(  #302 (line in Coconut source)
    _Laurent.Laurent,  #303 (line in Coconut source)
    lambda a=int: T.Tuple[int, T.List[a]],  #304 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Laurent.toLaurent(offset, _Poly.toPoly(xs))) for [offset, xs] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)),  #305 (line in Coconut source)
    lambda p: (p.offset, [*p.poly,]))  #306 (line in Coconut source)


# Times:


_PICO = 10**12  #313 (line in Coconut source)
_DAY = 86400 * _PICO  #314 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def _picoseconds(low: int, high: int) -> Gen[int]:  #317 (line in Coconut source)
    """A length of time in a range, which is a whole number of seconds half of the time."""  #318 (line in Coconut source)
    return _coconut_tail_call_of(oneof)([  #319 (line in Coconut source)
        Gen(lambda _, r: r.randint(low // _PICO, high // _PICO) * _PICO),  #320 (line in Coconut source)
        Gen(lambda _, r: r.randint(low, high))])  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_picoseconds)  #317 (line in Coconut source)


def _shrink_picoseconds(pico: int) -> _coconut.typing.Iterable[int]:  #325 (line in Coconut source)
    """First to a whole number of seconds, and then to fewer of them."""  #326 (line in Coconut source)
    return (  #327 (line in Coconut source)
        (map)(_coconut_complex_partial(_coconut.operator.mul, {1: _PICO}, 2, ()), shrinkIntegral(pico // _PICO))  #328 (line in Coconut source)
        if pico % _PICO == 0  #329 (line in Coconut source)
        else (pico // _PICO * _PICO,))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shrink_picoseconds)  #325 (line in Coconut source)


@instance(Day)  #334 (line in Coconut source)
class _DayArbitrary():  #335 (line in Coconut source)
    """Days in the decades around the start of 2000."""  #336 (line in Coconut source)

    @staticmethod  #338 (line in Coconut source)
    @_coconut_tco  #339 (line in Coconut source)
    def __arbitrary__() -> Gen[Day]:  #339 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(  #339 (line in Coconut source)
            lambda n, r: Day(_Y2K + r.randint(-n, n) * r.randint(1, 2 * n + 1)))  #340 (line in Coconut source)


    def __shrink__(  #343 (line in Coconut source)
        self) -> _coconut.typing.Iterable[Day]:  #344 (line in Coconut source)
        return (map)(_coconut_base_compose((_coconut_complex_partial(_coconut.operator.add, {1:  #345 (line in Coconut source)
            _Y2K}, 2, ())), (Day, 0, False)),  #346 (line in Coconut source)
            shrinkIntegral(T.cast(Day, self).toModifiedJulianDay - _Y2K))  #345 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #343 (line in Coconut source)

_Y2K = 51544  #350 (line in Coconut source)


@instance(DiffTime, NominalDiffTime)  #353 (line in Coconut source)
class _DiffTimeArbitrary():  #354 (line in Coconut source)
    @classmethod  #355 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    def __arbitrary__(cls) -> Gen[T.Any]:  #356 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #357 (line in Coconut source)
            T.cast(T.Any, cls),  #358 (line in Coconut source)
            sized(lambda n: _picoseconds(-n * 100 * _PICO, n * 100 * _PICO)))  #357 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[T.Any]:  #361 (line in Coconut source)
        return (map)(  #362 (line in Coconut source)
            T.cast(T.Any, type(self)),  #363 (line in Coconut source)
            _shrink_picoseconds(T.cast(DiffTime, self).picoseconds))  #362 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #362 (line in Coconut source)

@instance(UTCTime)  #367 (line in Coconut source)
class _UTCTimeArbitrary():  #368 (line in Coconut source)
    @staticmethod  #369 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    def __arbitrary__() -> Gen[UTCTime]:  #370 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #370 (line in Coconut source)
            UTCTime, arbitrary(Day), (fmap)(DiffTime, _picoseconds(0, _DAY - 1)))  #371 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[UTCTime]:  #374 (line in Coconut source)
        _coconut_where_day_0, _coconut_where_t_0 = T.cast(UTCTime, self)  #378 (line in Coconut source)


        return _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (UTCTime(d, _coconut_where_t_0) for d in shrink(Day, _coconut_where_day_0)), lambda: (  #375 (line in Coconut source)
            UTCTime(_coconut_where_day_0, u) for u in shrink(DiffTime, _coconut_where_t_0)))))  #376 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #378 (line in Coconut source)

@instance(TimeOfDay)  #381 (line in Coconut source)
class _TimeOfDayArbitrary():  #382 (line in Coconut source)
    @staticmethod  #383 (line in Coconut source)
    @_coconut_tco  #384 (line in Coconut source)
    def __arbitrary__() -> Gen[TimeOfDay]:  #384 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #384 (line in Coconut source)
            _coconut_base_compose(DiffTime, (timeToTimeOfDay, 0, False)),  #385 (line in Coconut source)
            _picoseconds(0, _DAY - 1))  #384 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[TimeOfDay]:  #388 (line in Coconut source)
        return ((map)(_coconut_base_compose(DiffTime, (timeToTimeOfDay, 0, False)),  #390 (line in Coconut source)
            _shrink_picoseconds(timeOfDayToTime(T.cast(TimeOfDay, self)).picoseconds)))  #389 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #388 (line in Coconut source)

@instance(TimeZone)  #394 (line in Coconut source)
class _TimeZoneArbitrary():  #395 (line in Coconut source)
    @staticmethod  #396 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    def __arbitrary__() -> Gen[TimeZone]:  #397 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #397 (line in Coconut source)
            minutesToTimeZone,  #398 (line in Coconut source)
            choose((-12 * 60, 14 * 60)))  #397 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[TimeZone]:  #401 (line in Coconut source)
        return (map)(minutesToTimeZone, shrinkIntegral(T.cast(TimeZone, self).timeZoneMinutes))  #402 (line in Coconut source)


    # Identifiers:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #402 (line in Coconut source)

@instance(UUID)  #408 (line in Coconut source)
class _UUIDArbitrary():  #409 (line in Coconut source)
    @staticmethod  #410 (line in Coconut source)
    @_coconut_tco  #411 (line in Coconut source)
    def __arbitrary__() -> Gen[UUID]:  #411 (line in Coconut source)
        return _coconut_tail_call_of(Gen)(lambda _, r: UUID(r.getrandbits(128)))  #411 (line in Coconut source)


    def __shrink__(self) -> _coconut.typing.Iterable[UUID]:  #413 (line in Coconut source)
        return ()  #413 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #413 (line in Coconut source)

if TYPE_CHECKING:  #416 (line in Coconut source)
    _Branch = _coconut.TypeAliasType("_Branch", 'NonEmpty[Natural]')  # type: _coconut.typing.TypeAlias  #416 (line in Coconut source)
else:  #416 (line in Coconut source)
    _Branch = _coconut_type_alias('_Branch', 'NonEmpty[Natural]', _coconut.globals())  #416 (line in Coconut source)


_via(Version, lambda: _Branch, lambda branch: Version([int(n) for n in toList(branch)], []), lambda v: NonEmpty(  #418 (line in Coconut source)
    Natural(v.versionBranch[0]), (map)(Natural, v.versionBranch[1:])))  #419 (line in Coconut source)

# Money:

if TYPE_CHECKING:  #424 (line in Coconut source)
    _Positive = _coconut.TypeAliasType("_Positive", '(_coconut.typing.Tuple[Positive[int], Positive[int]])')  # type: _coconut.typing.TypeAlias  #424 (line in Coconut source)
else:  #424 (line in Coconut source)
    _Positive = _coconut_type_alias('_Positive', '(_coconut.typing.Tuple[Positive[int], Positive[int]])', _coconut.globals())  #424 (line in Coconut source)



@_coconut_tco  #427 (line in Coconut source)
def _ratio(x: _Positive) -> _Fraction:  #427 (line in Coconut source)
    return _coconut_tail_call_of(_Fraction)(x[0].getPositive, x[1].getPositive)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #427 (line in Coconut source)


def _parts(r: _Fraction) -> _Positive:  #430 (line in Coconut source)
    return (Positive(r.numerator), Positive(r.denominator))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #430 (line in Coconut source)


if TYPE_CHECKING:  #433 (line in Coconut source)
    _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(_Money.Discrete(c, _ratio(size), amount)) for [c, size, amount] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #436 (line in Coconut source)
else:  #433 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #433 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #433 (line in Coconut source)
        if TYPE_CHECKING:  #433 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #433 (line in Coconut source)
            _coconut_match_set_name_size = _coconut_sentinel  #433 (line in Coconut source)
            _coconut_match_set_name_amount = _coconut_sentinel  #433 (line in Coconut source)
            c = _coconut_sentinel  #433 (line in Coconut source)
            size = _coconut_sentinel  #433 (line in Coconut source)
            amount = _coconut_sentinel  #433 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #433 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #433 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #433 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_args[0]  #433 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 3)):  #433 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_match_temp_4[0]  #433 (line in Coconut source)
        _coconut_match_set_name_size = _coconut_match_temp_4[1]  #433 (line in Coconut source)
        _coconut_match_set_name_amount = _coconut_match_temp_4[2]  #433 (line in Coconut source)
        if _coconut_match_kwargs:  #433 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)
        c = _coconut_match_set_name_c  #433 (line in Coconut source)
        size = _coconut_match_set_name_size  #433 (line in Coconut source)
        amount = _coconut_match_set_name_amount  #433 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #433 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c, size, amount))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #433 (line in Coconut source)
        return _coconut_tail_call_of(_Money.Discrete)(c, _ratio(size), amount)  #436 (line in Coconut source)

if TYPE_CHECKING:  #433 (line in Coconut source)
    _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((c, _parts(size), amount)) for [c, size, amount] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #437 (line in Coconut source)
else:  #433 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #433 (line in Coconut source)
    def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #433 (line in Coconut source)
        if TYPE_CHECKING:  #433 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #433 (line in Coconut source)
            _coconut_match_set_name_size = _coconut_sentinel  #433 (line in Coconut source)
            _coconut_match_set_name_amount = _coconut_sentinel  #433 (line in Coconut source)
            c = _coconut_sentinel  #433 (line in Coconut source)
            size = _coconut_sentinel  #433 (line in Coconut source)
            amount = _coconut_sentinel  #433 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #433 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #433 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #433 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_args[0]  #433 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 3)):  #433 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_match_temp_5[0]  #433 (line in Coconut source)
        _coconut_match_set_name_size = _coconut_match_temp_5[1]  #433 (line in Coconut source)
        _coconut_match_set_name_amount = _coconut_match_temp_5[2]  #433 (line in Coconut source)
        if _coconut_match_kwargs:  #433 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((c, size, amount))', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)
        c = _coconut_match_set_name_c  #433 (line in Coconut source)
        size = _coconut_match_set_name_size  #433 (line in Coconut source)
        amount = _coconut_match_set_name_amount  #433 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #433 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((c, size, amount))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #433 (line in Coconut source)
        return (c, _parts(size), amount)  #437 (line in Coconut source)

_via(  #433 (line in Coconut source)
    _Money.Discrete,  #434 (line in Coconut source)
    lambda c=str: T.Tuple[c, _Positive, int],  #435 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Money.Discrete(c, _ratio(size), amount)) for [c, size, amount] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4)),  #436 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([((c, _parts(size), amount)) for [c, size, amount] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)))  #437 (line in Coconut source)
if TYPE_CHECKING:  #439 (line in Coconut source)
    _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(_Money.ExchangeRate(a, b, _ratio(rate))) for [a, b, rate] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #442 (line in Coconut source)
else:  #439 (line in Coconut source)
    @_coconut_tco  #439 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #439 (line in Coconut source)
    def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #439 (line in Coconut source)
        if TYPE_CHECKING:  #439 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #439 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #439 (line in Coconut source)
            _coconut_match_set_name_rate = _coconut_sentinel  #439 (line in Coconut source)
            a = _coconut_sentinel  #439 (line in Coconut source)
            b = _coconut_sentinel  #439 (line in Coconut source)
            rate = _coconut_sentinel  #439 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #439 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #439 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #439 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #439 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_args[0]  #439 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3)):  #439 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #439 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_match_temp_6[0]  #439 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_6[1]  #439 (line in Coconut source)
        _coconut_match_set_name_rate = _coconut_match_temp_6[2]  #439 (line in Coconut source)
        if _coconut_match_kwargs:  #439 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #439 (line in Coconut source)
        a = _coconut_match_set_name_a  #439 (line in Coconut source)
        b = _coconut_match_set_name_b  #439 (line in Coconut source)
        rate = _coconut_match_set_name_rate  #439 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #439 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b, rate))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #439 (line in Coconut source)
        return _coconut_tail_call_of(_Money.ExchangeRate)(a, b, _ratio(rate))  #442 (line in Coconut source)

if TYPE_CHECKING:  #439 (line in Coconut source)
    _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([((a, b, _parts(rate))) for [a, b, rate] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #443 (line in Coconut source)
else:  #439 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #439 (line in Coconut source)
    def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #439 (line in Coconut source)
        if TYPE_CHECKING:  #439 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #439 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #439 (line in Coconut source)
            _coconut_match_set_name_rate = _coconut_sentinel  #439 (line in Coconut source)
            a = _coconut_sentinel  #439 (line in Coconut source)
            b = _coconut_sentinel  #439 (line in Coconut source)
            rate = _coconut_sentinel  #439 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #439 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #439 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #439 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #439 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[0]  #439 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 3)):  #439 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #439 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_match_temp_7[0]  #439 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_match_temp_7[1]  #439 (line in Coconut source)
        _coconut_match_set_name_rate = _coconut_match_temp_7[2]  #439 (line in Coconut source)
        if _coconut_match_kwargs:  #439 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, b, rate))', _coconut_match_args, _coconut_match_kwargs)  #439 (line in Coconut source)
        a = _coconut_match_set_name_a  #439 (line in Coconut source)
        b = _coconut_match_set_name_b  #439 (line in Coconut source)
        rate = _coconut_match_set_name_rate  #439 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #439 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b, rate))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #439 (line in Coconut source)
        return (a, b, _parts(rate))  #443 (line in Coconut source)

_via(  #439 (line in Coconut source)
    _Money.ExchangeRate,  #440 (line in Coconut source)
    lambda a=str, b=str: T.Tuple[a, b, _Positive],  #441 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([(_Money.ExchangeRate(a, b, _ratio(rate))) for [a, b, rate] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6)),  #442 (line in Coconut source)
    (((lambda _coconut_lambda_arg_0: ([((a, b, _parts(rate))) for [a, b, rate] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7)))  #443 (line in Coconut source)


__all__: T.List[str] = []  #447 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #447 (line in Coconut source)
