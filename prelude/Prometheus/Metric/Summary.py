#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe2d51519

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Prometheus/Metric/Summary.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prometheus.Metric.Summary (from the prometheus-client package): estimates of
the quantiles of many values, such as their median.

It doesn't keep every value, but enough of them that each quantile's estimate
is as close as it was asked to be. (That's done as in "Effective Computation
of Biased Quantiles over Data Streams", by Cormode, Korn, Muthukrishnan, and
Srivastava, which older versions of the package used too.)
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



import math as _math  #11 (line in Coconut source)
from bisect import bisect_right as _bisect_right  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.classes import pure  #15 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.show import show  #18 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
from prelude.Data.IORef import IORef  #20 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #20 (line in Coconut source)
from prelude.Data.IORef import newIORef  #20 (line in Coconut source)
from prelude.Data.IORef import readIORef  #20 (line in Coconut source)
from prelude.Prometheus.Info import Info  #21 (line in Coconut source)
from prelude.Prometheus.Info import checkInfo  #21 (line in Coconut source)
from prelude.Prometheus.Metric import Metric  #22 (line in Coconut source)
from prelude.Prometheus.Metric import Sample  #22 (line in Coconut source)
from prelude.Prometheus.Metric import SampleGroup  #22 (line in Coconut source)
from prelude.Prometheus.Metric import SummaryType  #22 (line in Coconut source)
from prelude.Prometheus.Metric.Observer import observe  #23 (line in Coconut source)
from prelude.Prometheus.Metric.Observer import observeDuration  #23 (line in Coconut source)


#: type Quantile = (Rational, Rational)
#: -- a quantile, and how much more or less it can really be: (0.9, 0.01) is
#: --  somewhere from the 0.89 quantile to the 0.91 quantile
if TYPE_CHECKING:  #29 (line in Coconut source)
    Quantile = _coconut.TypeAliasType("Quantile", '(_coconut.typing.Tuple[float, float])')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    Quantile = _coconut_type_alias('Quantile', '(_coconut.typing.Tuple[float, float])', _coconut.globals())  #29 (line in Coconut source)



# Sketches:


class _Item(_coconut.NamedTuple("_Item", [("value", 'float'), ("width", 'int'), ("delta", 'int')])):  #35 (line in Coconut source)
    """
    A value that was kept. Its width is how many values it stands for, itself
    and ones that are smaller, and its delta how much larger its rank could be
    than the widths up to it add up to.
    """  #40 (line in Coconut source)


    #: how many values are taken before they're merged with the others
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('value', 'width', 'delta')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        value: float  #35 (line in Coconut source)
        width: int  #35 (line in Coconut source)
        delta: int  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, width, delta,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'width', 'delta'))  #35 (line in Coconut source)

_BUFFER = 256  #44 (line in Coconut source)


class _Sketch(_coconut.NamedTuple("_Sketch", [("count", 'int'), ("total", 'float'), ("items", 'T.Tuple[_Item, ...]'), ("waiting", 'T.Tuple[float, ...]')])):  #47 (line in Coconut source)
    """What's known about the values so far. The ones that are waiting aren't in items yet."""  #53 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('count', 'total', 'items', 'waiting')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        count: int  #47 (line in Coconut source)
        total: float  #47 (line in Coconut source)
        items: T.Tuple[_Item, ...]  #47 (line in Coconut source)
        waiting: T.Tuple[float, ...]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count, total, items, waiting,) = _coconut.data_field_getters(4)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count', 'total', 'items', 'waiting'))  #47 (line in Coconut source)

def _allowed(quantiles: _coconut.typing.Sequence[Quantile], n: int, rank: float) -> float:  #56 (line in Coconut source)
    """
    How many values the item after a rank can stand for, for every quantile to
    be close enough. (The paper has just 2 * eps * (n - rank) / (1 - q) for the
    ranks below a quantile, but that's too many for an item that starts below it
    and ends above it.)
    """  #62 (line in Coconut source)
    return min(  #63 (line in Coconut source)
        (2 * eps * rank / q if q * n <= rank  #64 (line in Coconut source)
        else 2 * eps / (1 + 2 * eps / (1 - q)) * (n - rank) / (1 - q)  #65 (line in Coconut source)
        for q, eps in quantiles)  #66 (line in Coconut source)
        ) if quantiles else float("inf")  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allowed)  #56 (line in Coconut source)


def _merge(quantiles: _coconut.typing.Sequence[Quantile], sketch: _Sketch) -> _Sketch:  #70 (line in Coconut source)
    """Puts the values that are waiting among the others, and leaves out what isn't needed."""  #71 (line in Coconut source)
    n = sketch.count  #72 (line in Coconut source)
    placed = sorted(  #73 (line in Coconut source)
        (*sketch.items, *_placed(sketch.items, sorted(sketch.waiting))), key=((lambda _coconut_obj: _coconut_obj.value) if TYPE_CHECKING else _coconut.operator.attrgetter("value")))  #74 (line in Coconut source)

    # from the largest to the smallest, an item joins the one after it if that
    # doesn't then stand for too many
    def join(state: T.Any, item: _Item) -> T.Any:  #79 (line in Coconut source)
        after, kept, rank = state  #80 (line in Coconut source)
        before = rank - item.width  #81 (line in Coconut source)
        joined = item.width + after.width  #82 (line in Coconut source)
        if joined + after.delta <= _allowed(quantiles, n, before):  #83 (line in Coconut source)
            return (after._replace(width=joined), kept, before)  #84 (line in Coconut source)
        return (item, (after, kept), before)  #85 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(join, None, lambda: {"T": lambda: T, "_Item": lambda: _Item})  #79 (line in Coconut source)


    *others, largest = placed  #87 (line in Coconut source)
    first, kept, _ = reduce(join, reversed(others), (largest, (), n - largest.width))  #88 (line in Coconut source)
    return _Sketch(n, sketch.total, (first, *_unlinked(kept)), ())  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #70 (line in Coconut source)


def _placed(items: _coconut.typing.Sequence[_Item], values: _coconut.typing.Sequence[float]) -> _coconut.typing.Iterable[_Item]:  #92 (line in Coconut source)
    """Items for new values. How many of what the next item stands for are smaller isn't known, unless it's only itself."""  #93 (line in Coconut source)
    firsts = [item.value for item in items]  #94 (line in Coconut source)
    return (  #95 (line in Coconut source)
        _Item(x, 1, items[i].width + items[i].delta - 1 if i < len(items) else 0) for x in values for i in (  #96 (line in Coconut source)
            _bisect_right(firsts, x),))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_placed)  #92 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _unlinked(cell: T.Any) -> _coconut.typing.Iterable[T.Any]:  #102 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(lambda c: c if c else None, cell)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _insert(quantiles: _coconut.typing.Sequence[Quantile], value: float, sketch: _Sketch) -> _Sketch:  #105 (line in Coconut source)
    added = _Sketch(  #106 (line in Coconut source)
        sketch.count + 1, sketch.total + value, sketch.items, (*sketch.waiting, value))  #107 (line in Coconut source)
    if len(added.waiting) < _BUFFER:  #109 (line in Coconut source)
        return added  #109 (line in Coconut source)
    return _coconut_tail_call_of(_merge)(quantiles, added)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_insert)  #105 (line in Coconut source)


if TYPE_CHECKING:  #112 (line in Coconut source)
    def _estimate(quantile: Quantile, sketch: _Sketch) -> float:  #112 (line in Coconut source)
        """The estimate of a quantile, if nothing's waiting, unless there have only been a few values, which gives the exact one."""  #112 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #112 (line in Coconut source)
            if _coconut.isinstance(sketch, _Sketch):  #112 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = sketch[0]  #112 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = sketch[2]  #112 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 == 0:  #112 (line in Coconut source)
                    pass  #112 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #112 (line in Coconut source)
                    if _coconut.isinstance(quantile, _coconut.tuple) and _coconut.len(quantile) == 2:  #112 (line in Coconut source)
                        pass  #112 (line in Coconut source)
                    else:  #112 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(quantile, quantile if not _coconut.isinstance(quantile, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #112 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _coconut.match_must_be_total(sketch)  #112 (line in Coconut source)
        if _coconut.isinstance(sketch, _Sketch) and sketch.count == 0 and _coconut.bool():  #115 (line in Coconut source)
            return float("nan")  #115 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((quantile,)))  #116 (line in Coconut source)
        _coconut_case_item_0 = quantile  #116 (line in Coconut source)
        if _coconut.isinstance(sketch, _Sketch) and _coconut.isinstance(sketch.items, _coconut.abc.Sequence) and not _coconut.isinstance(sketch.items, (_coconut.str, _coconut.bytes)) and _coconut.len(sketch.items) == 0 and _coconut.bool():  #116 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #116 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #116 (line in Coconut source)
            _coconut_case_q_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
            _coconut_case_n_0 = sketch.count  #116 (line in Coconut source)
            waiting = sketch.waiting  #116 (line in Coconut source)
            return sorted(waiting)[  #116 (line in Coconut source)
                max(0, _math.ceil(_coconut_case_q_0 * _coconut_case_n_0) - 1)]  #117 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((quantile,)))  #119 (line in Coconut source)
        _coconut_case_item_1 = quantile  #119 (line in Coconut source)
        if _coconut.isinstance(sketch, _Sketch) and _coconut.bool():  #119 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #119 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #119 (line in Coconut source)
            _coconut_case_q_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
            eps = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
            _coconut_case_n_1 = sketch.count  #119 (line in Coconut source)
            items = sketch.items  #119 (line in Coconut source)
            limit = _math.ceil(_coconut_case_q_1 * _coconut_case_n_1) + eps * _coconut_case_n_1  #120 (line in Coconut source)
            ranks = scan((_coconut.operator.add), map(((lambda _coconut_obj: _coconut_obj.width) if TYPE_CHECKING else _coconut.operator.attrgetter("width")), items))  #121 (line in Coconut source)
            # (the last item before the first that could be past the limit)
            past = (  #123 (line in Coconut source)
                before.value  #124 (line in Coconut source)
                for before, item, rank in zip(items, items[1:], ranks)  #125 (line in Coconut source)
                if rank + item.width + item.delta > limit)  #126 (line in Coconut source)
            return next(past, max(_coconut_obj.value for _coconut_obj in items))  #128 (line in Coconut source)


        raise _coconut.NotImplementedError  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    @_coconut_match_params('2 quantile, sketch', {"quantile": 'Quantile', "sketch": '_Sketch', "return": 'float'})  #112 (line in Coconut source)
    def _estimate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #112 (line in Coconut source)
        """The estimate of a quantile, if nothing's waiting, unless there have only been a few values, which gives the exact one."""  #112 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #112 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #112 (line in Coconut source)
        if not _coconut_match_check_0:  #115 (line in Coconut source)
            if _coconut_match_args_len == 2:  #115 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Sketch):  #115 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, _Sketch, '_Sketch', 1, star=True)  #115 (line in Coconut source)
                    if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[0] == 0):  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)

                return float("nan")  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            if not TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #116 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], _Sketch)) if _coconut_case_fact_0 == 2 else False  #116 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #116 (line in Coconut source)
                if _coconut_match_args_len == 2:  #116 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #116 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #116 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, _Sketch))):  #116 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_2[0]  #116 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Sketch and _coconut.len(_coconut_match_temp_3) == 4 else _coconut_match_data_fields(_coconut_match_temp_3, _Sketch, '_Sketch', 4)  #116 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #116 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_4[0]  #116 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4[2]  #116 (line in Coconut source)
                            _coconut_match_set_name_waiting = _coconut_match_temp_4[3]  #116 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 0):  #116 (line in Coconut source)
                                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                    _coconut_match_check_0 = True  #116 (line in Coconut source)
                if _coconut_match_check_0:  #116 (line in Coconut source)
                    q = _coconut_match_set_name_q  #116 (line in Coconut source)
                    n = _coconut_match_set_name_n  #116 (line in Coconut source)
                    waiting = _coconut_match_set_name_waiting  #116 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #116 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((q, _), _Sketch(n, _, (), waiting))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)

                    return sorted(waiting)[  #116 (line in Coconut source)
                        max(0, _math.ceil(q * n) - 1)]  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #119 (line in Coconut source)
                if _coconut_match_args_len == 2:  #119 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #119 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #119 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, _Sketch))):  #119 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_temp_6[0]  #119 (line in Coconut source)
                        _coconut_match_set_name_eps = _coconut_match_temp_6[1]  #119 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is _Sketch and _coconut.len(_coconut_match_temp_7) == 4 else _coconut_match_data_fields(_coconut_match_temp_7, _Sketch, '_Sketch', 4)  #119 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #119 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_8[0]  #119 (line in Coconut source)
                            _coconut_match_set_name_items = _coconut_match_temp_8[2]  #119 (line in Coconut source)
                            if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                _coconut_match_check_0 = True  #119 (line in Coconut source)
                if _coconut_match_check_0:  #119 (line in Coconut source)
                    q = _coconut_match_set_name_q  #119 (line in Coconut source)
                    eps = _coconut_match_set_name_eps  #119 (line in Coconut source)
                    n = _coconut_match_set_name_n  #119 (line in Coconut source)
                    items = _coconut_match_set_name_items  #119 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #119 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((q, eps), _Sketch(n, _, items, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)

                    limit = _math.ceil(q * n) + eps * n  #120 (line in Coconut source)
                    ranks = scan((_coconut.operator.add), map(((lambda _coconut_obj: _coconut_obj.width) if TYPE_CHECKING else _coconut.operator.attrgetter("width")), items))  #121 (line in Coconut source)

                    past = (  #123 (line in Coconut source)
                        before.value  #124 (line in Coconut source)
                        for before, item, rank in zip(items, items[1:], ranks)  #125 (line in Coconut source)
                        if rank + item.width + item.delta > limit)  #126 (line in Coconut source)
                    return next(past, max(_coconut_obj.value for _coconut_obj in items))  #128 (line in Coconut source)



        if _coconut_match_check_0 is False:  #112 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _estimate', _coconut_match_args, _coconut_match_kwargs)  #112 (line in Coconut source)




def _estimates(quantiles: _coconut.typing.Sequence[Quantile], sketch: _Sketch) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]:  #131 (line in Coconut source)
    ready = _merge(quantiles, sketch) if sketch.items and sketch.waiting else sketch  #132 (line in Coconut source)
    return [(q, _estimate((q, eps), ready)) for q, eps in quantiles]  #133 (line in Coconut source)


# Summaries:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_estimates)  #131 (line in Coconut source)


class Summary(_coconut.NamedTuple("Summary", [("summaryState", 'IORef[_Sketch]'), ("summaryQuantiles", '_coconut.typing.Sequence[Quantile]')])):  #139 (line in Coconut source)
    """
    data Summary
    """  #142 (line in Coconut source)

    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('summaryState', 'summaryQuantiles')  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        summaryState: IORef[_Sketch]  #139 (line in Coconut source)
        summaryQuantiles: _coconut.typing.Sequence[Quantile]  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (summaryState, summaryQuantiles,) = _coconut.data_field_getters(2)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)

    def __show__(self) -> str:  #144 (line in Coconut source)
        return "<Summary>"  #144 (line in Coconut source)


    @_coconut_tco  #146 (line in Coconut source)
    def __observe__(self, value: float) -> IO[Unit]:  #146 (line in Coconut source)
        return _coconut_tail_call_of(atomicModifyIORef)(  #146 (line in Coconut source)
            self.summaryState, lambda sketch: (_insert(self.summaryQuantiles, value, sketch), ()))  #147 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=  #146 (line in Coconut source)
        ('summaryState', 'summaryQuantiles'))  #147 (line in Coconut source)

def _collected(info: Info, quantiles: _coconut.typing.Sequence[Quantile], sketch: _Sketch) -> _coconut.typing.Sequence[SampleGroup]:  #151 (line in Coconut source)
    name = info.metricName  #152 (line in Coconut source)
    return [SampleGroup(info, SummaryType(), [*(  #153 (line in Coconut source)
            Sample(name, [("quantile", show(float(q))),], show(float(value)).encode())  #155 (line in Coconut source)
            for q, value in _estimates(quantiles, sketch)),  #156 (line in Coconut source)
        Sample(f"{name}_sum", [], show(sketch.total).encode()),  #158 (line in Coconut source)
        Sample(f"{name}_count", [], b"%d" % sketch.count)]),]  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #151 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def summary(info: Info, quantiles: _coconut.typing.Sequence[Quantile]) -> Metric[Summary]:  #163 (line in Coconut source)
    """
    summary :: Info -> [Quantile] -> Metric Summary
    -- with an estimate of each of the quantiles, which are between 0 and 1
    """  #167 (line in Coconut source)
    if any((not (0 < q < 1 and 0 < eps < 1) for q, eps in quantiles)):  #168 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #169 (line in Coconut source)
            "Unable to create a Summary meeting the provided quantile precision requirements")  #170 (line in Coconut source)

    @do  #173 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "Summary": lambda: not TYPE_CHECKING and Summary, "SampleGroup": lambda: not TYPE_CHECKING and SampleGroup})  #174 (line in Coconut source)
    async def made() -> IO[(_coconut.typing.Tuple[Summary, IO[_coconut.typing.Sequence[SampleGroup]]])]:  #174 (line in Coconut source)
        ref = await newIORef(_Sketch(0, 0.0, (), ()))  #175 (line in Coconut source)
        return pure((  #176 (line in Coconut source)
            Summary(ref, quantiles), fmap(_coconut_partial(_collected, info, quantiles), readIORef(ref))))  #177 (line in Coconut source)


    return _coconut_tail_call_of(checkInfo)(info, Metric(made()))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(summary)  #163 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def getSummary(s: Summary) -> IO[_coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]]:  #183 (line in Coconut source)
    """
    getSummary :: MonadIO m => Summary -> m [(Rational, Double)]
    -- each quantile, and the estimate of it (which is NaN if there aren't any
    --  values yet)
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(_estimates, s.summaryQuantiles), readIORef(s.summaryState))  #189 (line in Coconut source)


#: defaultQuantiles :: [Quantile]
#: -- the median, 0.9, and 0.99
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSummary)  #183 (line in Coconut source)


defaultQuantiles: _coconut.typing.Sequence[Quantile] = [(0.5, 0.05), (0.9, 0.01), (0.99, 0.001)]  #194 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #194 (line in Coconut source)


__all__ = [  #197 (line in Coconut source)
    "observe",  #198 (line in Coconut source)
    "observeDuration",  #199 (line in Coconut source)
    "Quantile",  #200 (line in Coconut source)
    "Summary",  #201 (line in Coconut source)
    "summary",  #202 (line in Coconut source)
    "getSummary",  #203 (line in Coconut source)
    "defaultQuantiles"]  #204 (line in Coconut source)
