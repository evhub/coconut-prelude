#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x857ce4f5

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Prometheus/Metric/Histogram.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prometheus.Metric.Histogram (from the prometheus-client package): how many
values there were in each range.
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



from prelude.base.classes import fmap  #6 (line in Coconut source)
from prelude.base.classes import pure  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.IORef import IORef  #12 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #12 (line in Coconut source)
from prelude.Data.IORef import newIORef  #12 (line in Coconut source)
from prelude.Data.IORef import readIORef  #12 (line in Coconut source)
from prelude.Data.Map import adjust  #13 (line in Coconut source)
from prelude.Data.Map import lookupGE  #13 (line in Coconut source)
from prelude.Numeric import showFFloat  #14 (line in Coconut source)
from prelude.Prometheus.Info import Info  #15 (line in Coconut source)
from prelude.Prometheus.Info import checkInfo  #15 (line in Coconut source)
from prelude.Prometheus.Metric import HistogramType  #16 (line in Coconut source)
from prelude.Prometheus.Metric import Metric  #16 (line in Coconut source)
from prelude.Prometheus.Metric import Sample  #16 (line in Coconut source)
from prelude.Prometheus.Metric import SampleGroup  #16 (line in Coconut source)


#: type Bucket = Double
#: -- the largest value that's in a bucket
if TYPE_CHECKING:  #21 (line in Coconut source)
    Bucket = _coconut.TypeAliasType("Bucket", 'float')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Bucket = _coconut_type_alias('Bucket', 'float', _coconut.globals())  #21 (line in Coconut source)



@deriving(Ord)  #24 (line in Coconut source)
class BucketCounts(_coconut.NamedTuple("BucketCounts", [("histTotal", 'float'), ("histCount", 'int'), ("histCountsPerBucket", 'frozendict[Bucket, int]')])):  #25 (line in Coconut source)
    """
    data BucketCounts = BucketCounts {
        histTotal :: Double, histCount :: Int, histCountsPerBucket :: Map Bucket Int
    }
    -- the sum of the values, how many there were, and how many are in each
    --  bucket (without the ones in smaller buckets)
    """  #36 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('histTotal', 'histCount', 'histCountsPerBucket')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        histTotal: float  #25 (line in Coconut source)
        histCount: int  #25 (line in Coconut source)
        histCountsPerBucket: frozendict[Bucket, int]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (histTotal, histCount, histCountsPerBucket,) = _coconut.data_field_getters(3)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('histTotal', 'histCount', 'histCountsPerBucket'))  #25 (line in Coconut source)

@_coconut_tco  #39 (line in Coconut source)
def emptyCounts(buckets: _coconut.typing.Sequence[Bucket]) -> BucketCounts:  #39 (line in Coconut source)
    """
    emptyCounts :: [Bucket] -> BucketCounts
    """  #42 (line in Coconut source)
    if any((x >= y for x, y in zip(buckets, buckets[1:]))):  #43 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #44 (line in Coconut source)
            f"Histogram buckets must be in increasing order, got: {show([*buckets,])}")  #45 (line in Coconut source)
    return _coconut_tail_call_of(BucketCounts)(0.0, 0, frozendict({float(b): 0 for b in buckets}))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyCounts)  #39 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def insert(value: float, counts: BucketCounts) -> BucketCounts:  #50 (line in Coconut source)
    """
    insert :: Double -> BucketCounts -> BucketCounts
    """  #53 (line in Coconut source)
    old = counts.histCountsPerBucket  #54 (line in Coconut source)
    _coconut_case_match_to_0 = lookupGE(value, old)  #55 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #56 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #56 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #56 (line in Coconut source)
            _coconut_case_match_check_0 = True  #56 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #56 (line in Coconut source)
        new = old  #56 (line in Coconut source)
    else:  #57 (line in Coconut source)
        if TYPE_CHECKING:  #57 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #57 (line in Coconut source)
            _coconut_match_set_name_bucket = _coconut.unmatched  #57 (line in Coconut source)
            bucket = _coconut.unmatched  #57 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #57 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #57 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #57 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #57 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #57 (line in Coconut source)
                    _coconut_match_set_name_bucket = _coconut_match_temp_2[0]  #57 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #57 (line in Coconut source)
        if _coconut_case_match_check_0:  #57 (line in Coconut source)
            bucket = _coconut_match_set_name_bucket  #57 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #57 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((bucket, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #57 (line in Coconut source)
            new = frozendict(adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), bucket, old))  #57 (line in Coconut source)
        else:  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #55 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #55 (line in Coconut source)
                    _coconut.match_already_handled()  #55 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #55 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #55 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #55 (line in Coconut source)
                        _coconut.match_already_handled()  #55 (line in Coconut source)
                    else:  #55 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #55 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #55 (line in Coconut source)
                else:  #55 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #55 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #55 (line in Coconut source)

            if _coconut_case_match_check_0 is False:  #55 (line in Coconut source)
                raise _coconut_MatchError('new = match lookupGE(value, old):', _coconut_case_match_to_0)  #55 (line in Coconut source)

    return _coconut_tail_call_of(BucketCounts)(counts.histTotal + value, counts.histCount + 1, new)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #50 (line in Coconut source)


class Histogram(_coconut.NamedTuple("Histogram", [("histogramState", 'IORef[BucketCounts]')])):  #61 (line in Coconut source)
    """
    newtype Histogram
    """  #64 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('histogramState',)  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        histogramState: IORef[BucketCounts]  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (histogramState,) = _coconut.data_field_getters(1)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)

    def __show__(self) -> str:  #66 (line in Coconut source)
        return "<Histogram>"  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __observe__(self, value: float) -> IO[Unit]:  #68 (line in Coconut source)
        return _coconut_tail_call_of(atomicModifyIORef)(  #68 (line in Coconut source)
            self.histogramState, lambda counts: (insert(value, counts), ()))  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=  #68 (line in Coconut source)
        ('histogramState',))  #69 (line in Coconut source)

def _collected(info: Info, counts: BucketCounts) -> _coconut.typing.Sequence[SampleGroup]:  #73 (line in Coconut source)
    name = info.metricName  #74 (line in Coconut source)
    buckets = sorted(counts.histCountsPerBucket.items())  #75 (line in Coconut source)
    # (each one that's exported includes the smaller ones)
    totals = scan((_coconut.operator.add), [n for _, n in buckets])  #77 (line in Coconut source)
    return [SampleGroup(info, HistogramType(), [*(  #78 (line in Coconut source)
            Sample(f"{name}_bucket", [("le", showFFloat(nothing, b)("")),], b"%d" % n)  #80 (line in Coconut source)
            for (b, _), n in zip(buckets, totals)),  #81 (line in Coconut source)
        Sample(f"{name}_bucket", [("le", "+Inf"),], b"%d" % counts.histCount),  #83 (line in Coconut source)
        Sample(f"{name}_sum", [], show(counts.histTotal).encode()),  #84 (line in Coconut source)
        Sample(f"{name}_count", [], b"%d" % counts.histCount)]),]  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #73 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def histogram(info: Info, buckets: _coconut.typing.Sequence[Bucket]) -> Metric[Histogram]:  #89 (line in Coconut source)
    """
    histogram :: Info -> [Bucket] -> Metric Histogram
    -- the buckets have to be in increasing order. There's always one more, for
    --  everything that's larger than the last
    """  #94 (line in Coconut source)
    none = emptyCounts(buckets)  #95 (line in Coconut source)

    @do  #97 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "Histogram": lambda: not TYPE_CHECKING and Histogram, "SampleGroup": lambda: not TYPE_CHECKING and SampleGroup})  #98 (line in Coconut source)
    async def made() -> IO[(_coconut.typing.Tuple[Histogram, IO[_coconut.typing.Sequence[SampleGroup]]])]:  #98 (line in Coconut source)
        ref = await newIORef(none)  #99 (line in Coconut source)
        return pure((Histogram(ref), fmap(_coconut_partial(_collected, info), readIORef(ref))))  #100 (line in Coconut source)


    return _coconut_tail_call_of(checkInfo)(info, Metric(made()))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(histogram)  #89 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def getHistogram(h: Histogram) -> IO[frozendict[Bucket, int]]:  #105 (line in Coconut source)
    """
    getHistogram :: MonadIO m => Histogram -> m (Map Bucket Int)
    -- how many values are in each bucket (without the ones in smaller ones)
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(((lambda _coconut_obj: _coconut_obj.histCountsPerBucket) if TYPE_CHECKING else _coconut.operator.attrgetter("histCountsPerBucket")), readIORef(h.histogramState))  #110 (line in Coconut source)


#: defaultBuckets :: [Double]
#: -- for how many seconds it takes a network service to answer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getHistogram)  #105 (line in Coconut source)


defaultBuckets: _coconut.typing.Sequence[Bucket] = [0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1, 2.5, 5, 10]  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def linearBuckets(start: Bucket, width: float, count: int) -> _coconut.typing.Sequence[Bucket]:  #118 (line in Coconut source)
    """
    linearBuckets :: Bucket -> Double -> Int -> [Bucket]
    -- buckets that are all as wide as each other
    """  #122 (line in Coconut source)
    if count <= 0:  #123 (line in Coconut source)
        return _coconut_tail_call_of(error)(fr"Must provide a positive number of linear buckets, got: {count}")  #124 (line in Coconut source)
    return [*_coconut_iter_getitem(iterate((_coconut_complex_partial(_coconut.operator.add, {1: width}, 2, ())), start), _coconut.slice(None, count)),]  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(linearBuckets)  #118 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def exponentialBuckets(start: Bucket, factor: float, count: int) -> _coconut.typing.Sequence[Bucket]:  #128 (line in Coconut source)
    """
    exponentialBuckets :: Bucket -> Double -> Int -> [Bucket]
    -- buckets that are each factor times as large as the last
    """  #132 (line in Coconut source)
    if count <= 0:  #133 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #134 (line in Coconut source)
            fr"Must provide a positive number of exponential buckets, got: {count}")  #135 (line in Coconut source)
    if factor <= 1:  #137 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #138 (line in Coconut source)
            f"Exponential buckets must have factor greater than 1 to ensure upper bounds are monotonically increasing, got: {show(factor)}")  #139 (line in Coconut source)
    if start <= 0:  #141 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #142 (line in Coconut source)
            f"Exponential buckets must have positive number for start bucket to ensure upper bounds are monotonically increasing, got: {show(start)}")  #143 (line in Coconut source)
    return [*_coconut_iter_getitem(iterate((_coconut_complex_partial(_coconut.operator.mul, {1: factor}, 2, ())), start), _coconut.slice(None, count)),]  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exponentialBuckets)  #128 (line in Coconut source)


__all__ = [  #148 (line in Coconut source)
    "Bucket",  #149 (line in Coconut source)
    "BucketCounts",  #150 (line in Coconut source)
    "emptyCounts",  #151 (line in Coconut source)
    "insert",  #152 (line in Coconut source)
    "Histogram",  #153 (line in Coconut source)
    "histogram",  #154 (line in Coconut source)
    "getHistogram",  #155 (line in Coconut source)
    "defaultBuckets",  #156 (line in Coconut source)
    "linearBuckets",  #157 (line in Coconut source)
    "exponentialBuckets"]  #158 (line in Coconut source)
