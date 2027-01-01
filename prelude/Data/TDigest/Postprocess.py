#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4a178fc2

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Data/TDigest/Postprocess.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.TDigest.Postprocess (the tdigest package): statistics of anything that has
a histogram, as digests do.

A type has one if it defines __histogram__, which is a Maybe of a list of
HistBins that isn't empty, and __totalWeight__.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import math as _math  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.instances import method  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.TDigest.Internal import Centroid  #14 (line in Coconut source)
from prelude.Data.TDigest.Internal import Mean  #14 (line in Coconut source)
from prelude.Data.TDigest.Internal import Weight  #14 (line in Coconut source)


class HistBin(_coconut.NamedTuple("HistBin", [("hbMin", 'Mean'), ("hbMax", 'Mean'), ("hbValue", 'Mean'), ("hbWeight", 'Weight'), ("hbCumWeight", 'Weight')])):  #17 (line in Coconut source)
    """
    data HistBin = HistBin
        { hbMin :: Mean           -- where the bar starts
        , hbMax :: Mean           -- and ends
        , hbValue :: Mean         -- the mean of what's in it
        , hbWeight :: Weight      -- how much that is
        , hbCumWeight :: Weight   -- how much is in the bars before it
        }
    """  #32 (line in Coconut source)


    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('hbMin', 'hbMax', 'hbValue', 'hbWeight', 'hbCumWeight')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        hbMin: Mean  #17 (line in Coconut source)
        hbMax: Mean  #17 (line in Coconut source)
        hbValue: Mean  #17 (line in Coconut source)
        hbWeight: Weight  #17 (line in Coconut source)
        hbCumWeight: Weight  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hbMin, hbMax, hbValue, hbWeight, hbCumWeight,) = _coconut.data_field_getters(5)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hbMin', 'hbMax', 'hbValue', 'hbWeight', 'hbCumWeight'))  #17 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    def histogram(x: T.Any) -> Maybe[_coconut.typing.Sequence[HistBin]]:  #35 (line in Coconut source)
        """
    histogram :: HasHistogram a f => a -> f (NonEmpty HistBin)
    -- the bars, or Nothing if there aren't any. (A list of bars has a histogram too)
    """  #35 (line in Coconut source)

        if _coconut.isinstance(x, list):  #41 (line in Coconut source)
            _coconut_case_x_0 = x  #41 (line in Coconut source)
            return Just(_coconut_case_x_0) if _coconut_case_x_0 else nothing  #41 (line in Coconut source)
        return method(x, "__histogram__")()  #42 (line in Coconut source)


else:  #35 (line in Coconut source)
    @_coconut_tco  #35 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Maybe[_coconut.typing.Sequence[HistBin]]'})  #35 (line in Coconut source)
    def histogram(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)
        """
    histogram :: HasHistogram a f => a -> f (NonEmpty HistBin)
    -- the bars, or Nothing if there aren't any. (A list of bars has a histogram too)
    """  #35 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #35 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #35 (line in Coconut source)
        if not _coconut_match_check_0:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #41 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, list):  #41 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)
                x = _coconut_match_set_name_x  #41 (line in Coconut source)

                if x:  #41 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(x)  #41 (line in Coconut source)
                return nothing  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #42 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                x = _coconut_match_set_name_x  #42 (line in Coconut source)

                return _coconut_tail_call_of(method(x, "__histogram__"))()  #42 (line in Coconut source)



        if _coconut_match_check_0 is False:  #35 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def histogram', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)




if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def totalWeight(x: T.Any) -> Weight:  #45 (line in Coconut source)
        """
    totalWeight :: HasHistogram a f => a -> Weight
    """  #45 (line in Coconut source)

        if _coconut.isinstance(x, list):  #50 (line in Coconut source)
            _coconut_case_x_1 = x  #50 (line in Coconut source)
            return sum((b.hbWeight for b in _coconut_case_x_1))  #50 (line in Coconut source)
        return method(x, "__totalWeight__")()  #51 (line in Coconut source)


else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Weight'})  #45 (line in Coconut source)
    def totalWeight(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)
        """
    totalWeight :: HasHistogram a f => a -> Weight
    """  #45 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #45 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #45 (line in Coconut source)
        if not _coconut_match_check_1:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, list):  #50 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_1 = True  #50 (line in Coconut source)
            if _coconut_match_check_1:  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)

                return sum((b.hbWeight for b in x))  #50 (line in Coconut source)

        if not _coconut_match_check_1:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)

                return _coconut_tail_call_of(method(x, "__totalWeight__"))()  #51 (line in Coconut source)



        if _coconut_match_check_1 is False:  #45 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def totalWeight', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)




def histogramFromCentroids(centroids: _coconut.typing.Sequence[Centroid]) -> T.List[HistBin]:  #54 (line in Coconut source)
    """
    histogramFromCentroids :: NonEmpty Centroid -> NonEmpty HistBin
    -- with borders halfway between them
    """  #58 (line in Coconut source)
    _coconut_where_means_0 = [x for x, _ in centroids]  #68 (line in Coconut source)
    _coconut_where_middles_0 = [(x + y) / 2 for x, y in zip(_coconut_where_means_0, _coconut_where_means_0[1:])]  #69 (line in Coconut source)


    return [  #59 (line in Coconut source)
        HistBin(low, high, x, w, before)  #60 (line in Coconut source)
        for low, high, (x, w), before in zip(  #61 (line in Coconut source)
            [*_coconut_where_means_0[:1], *_coconut_where_middles_0],  #62 (line in Coconut source)
            [*_coconut_where_middles_0, *_coconut_where_means_0[-1:]],  #63 (line in Coconut source)
            centroids,  #64 (line in Coconut source)
            scan(lambda acc, c: acc + c[1], centroids, 0.0))]  #65 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(histogramFromCentroids)  #54 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def median(x: T.Any) -> Maybe[float]:  #72 (line in Coconut source)
    """median :: HasHistogram a f => a -> f Double"""  #73 (line in Coconut source)
    return _coconut_tail_call_of(quantile)(0.5, x)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(median)  #72 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def quantile(q: float, x: T.Any) -> Maybe[float]:  #77 (line in Coconut source)
    """
    quantile :: HasHistogram a f => Double -> a -> f Double
    -- the number that this part of them (from 0 to 1) are below
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(histogram(x).__fmap__)(_coconut_partial(_quantile, q * totalWeight(x)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quantile)  #77 (line in Coconut source)


def _quantile(weight: Weight, bins: _coconut.typing.Sequence[HistBin]) -> float:  #85 (line in Coconut source)
    """Where there's that much before it."""  #86 (line in Coconut source)
    _coconut_where_b_0 = next((b for b in bins if weight < b.hbCumWeight + b.hbWeight), bins[-1])  #88 (line in Coconut source)


    #: icdf :: HasHistogram a f => Double -> a -> f Double
    return _coconut_where_b_0.hbMin + (_coconut_where_b_0.hbMax - _coconut_where_b_0.hbMin) * (weight - _coconut_where_b_0.hbCumWeight) / _coconut_where_b_0.hbWeight  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quantile)  #85 (line in Coconut source)


icdf = quantile  #92 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def mean(x: T.Any) -> Maybe[float]:  #95 (line in Coconut source)
    """mean :: HasHistogram a f => a -> f Double"""  #96 (line in Coconut source)
    return _coconut_tail_call_of(histogram(x).__fmap__)(_mean)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mean)  #95 (line in Coconut source)


def _mean(bins: _coconut.typing.Sequence[HistBin]) -> float:  #100 (line in Coconut source)
    return _math.fsum((b.hbValue * b.hbWeight for b in bins)) / _math.fsum(  #101 (line in Coconut source)
        (b.hbWeight for b in bins))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mean)  #100 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def variance(x: T.Any) -> Maybe[float]:  #106 (line in Coconut source)
    """
    variance :: HasHistogram a f => a -> f Double
    -- which is NaN for one number
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(histogram(x).__fmap__)(_variance)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance)  #106 (line in Coconut source)


def _variance(bins: _coconut.typing.Sequence[HistBin]) -> float:  #114 (line in Coconut source)
    _coconut_where_middle_0 = _mean(bins)  #116 (line in Coconut source)
    _coconut_where_squares_0 = _math.fsum((b.hbWeight * (b.hbValue - _coconut_where_middle_0)**2 for b in bins))  #117 (line in Coconut source)
    _coconut_where_weight_0 = _math.fsum((b.hbWeight for b in bins))  #118 (line in Coconut source)


    return _coconut_where_squares_0 / (_coconut_where_weight_0 - 1) if _coconut_where_weight_0 != 1 else _math.nan  #115 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variance)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def stddev(x: T.Any) -> Maybe[float]:  #121 (line in Coconut source)
    """stddev :: HasHistogram a f => a -> f Double"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(variance(x).__fmap__)(_math.sqrt)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stddev)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def cdf(value: float, x: T.Any) -> float:  #126 (line in Coconut source)
    """
    cdf :: HasHistogram a f => Double -> a -> Double
    -- which part of them are below value
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(1.0, _coconut_base_compose(_coconut_partial(_below, value), ((_coconut_complex_partial(_coconut.operator.truediv, {1: totalWeight(x)}, 2, ())), 0, False)), histogram(x))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cdf)  #126 (line in Coconut source)


def _below(value: float, bins: _coconut.typing.Sequence[HistBin]) -> Weight:  #134 (line in Coconut source)
    """How much is below value."""  #135 (line in Coconut source)
    after = next((b for b in bins if value < b.hbMax), None)  #136 (line in Coconut source)
    return (  #137 (line in Coconut source)
        bins[-1].hbCumWeight + bins[-1].hbWeight  #138 (line in Coconut source)
        if after is None  #139 (line in Coconut source)
        else 0.0  #140 (line in Coconut source)
        if value < after.hbMin  #141 (line in Coconut source)
        else after.hbCumWeight  #142 (line in Coconut source)
        + after.hbWeight * (value - after.hbMin) / (after.hbMax - after.hbMin))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_below)  #134 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def validateHistogram(bins: _coconut.typing.Sequence[HistBin]) -> Either[str, _coconut.typing.Sequence[HistBin]]:  #147 (line in Coconut source)
    """
    validateHistogram :: Foldable f => f HistBin -> Either String (f HistBin)
    -- each has to start where the last one ends
    """  #151 (line in Coconut source)
    _coconut_where_problem_0 = next((  #153 (line in Coconut source)
            f"{message} {(a, b)}"  #155 (line in Coconut source)
            for a, b in zip(bins, bins[1:])  #156 (line in Coconut source)
            for wrong, message in (  #157 (line in Coconut source)
                (a.hbMax != b.hbMin, "gap between bins"), (  #158 (line in Coconut source)
                    a.hbCumWeight + a.hbWeight != b.hbCumWeight,  #160 (line in Coconut source)
                    "mismatch in weight cumulation"))  #161 (line in Coconut source)
            if wrong),  #164 (line in Coconut source)
        None)  #166 (line in Coconut source)


    if _coconut_where_problem_0 is None:  #152 (line in Coconut source)
        return _coconut_tail_call_of(Right)(bins)  #152 (line in Coconut source)
    return _coconut_tail_call_of(Left)(_coconut_where_problem_0)  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateHistogram)  #147 (line in Coconut source)


__all__ = [  #170 (line in Coconut source)
    "HistBin",  #171 (line in Coconut source)
    "histogram",  #172 (line in Coconut source)
    "totalWeight",  #173 (line in Coconut source)
    "histogramFromCentroids",  #174 (line in Coconut source)
    "median",  #175 (line in Coconut source)
    "quantile",  #176 (line in Coconut source)
    "icdf",  #177 (line in Coconut source)
    "mean",  #178 (line in Coconut source)
    "variance",  #179 (line in Coconut source)
    "stddev",  #180 (line in Coconut source)
    "cdf",  #181 (line in Coconut source)
    "validateHistogram"]  #182 (line in Coconut source)
