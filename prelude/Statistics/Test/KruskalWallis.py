#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23c969be

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Statistics/Test/KruskalWallis.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Statistics.Test.KruskalWallis (the statistics package): whether several samples
are from the same distribution, from their ranks.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Data.Vector import Vector  #9 (line in Coconut source)
from prelude.Statistics.Distribution import complCumulative  #10 (line in Coconut source)
from prelude.Statistics.Distribution.ChiSquared import chiSquared  #11 (line in Coconut source)
from prelude.Statistics.Sample import mean  #12 (line in Coconut source)
from prelude.Statistics.Types import mkPValue  #13 (line in Coconut source)
from prelude.Statistics.Test.Internal import rankUnsorted  #14 (line in Coconut source)
from prelude.Statistics.Test.Types import AGreater  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import BGreater  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import NotSignificant  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import PositionTest  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import SamplesDiffer  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import Significant  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import Test  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import TestResult  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import isSignificant  # NOQA (re-exported)  #15 (line in Coconut source)
from prelude.Statistics.Test.Types import significant  # NOQA (re-exported)  #15 (line in Coconut source)


def kruskalWallisRank(samples: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]) -> T.List[Vector[float]]:  #21 (line in Coconut source)
    """
    kruskalWallisRank :: (Unbox a, Ord a) => [Vector a] -> [Vector Double]
    -- the ranks among all of them that each sample's numbers have, in order
    """  #25 (line in Coconut source)
    _coconut_where_ranks_0 = (  #27 (line in Coconut source)
        (rankUnsorted)(  #31 (line in Coconut source)
        (list)(  #30 (line in Coconut source)
        (flatten)(samples))))  #29 (line in Coconut source)
    _coconut_where_ends_0 = scan((_coconut.operator.add), map(len, samples))  #33 (line in Coconut source)


    return [tuple(sorted(_coconut_where_ranks_0[end - len(xs):end])) for xs, end in zip(samples, _coconut_where_ends_0)]  #26 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(kruskalWallisRank)  #21 (line in Coconut source)


def kruskalWallis(samples: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]) -> float:  #36 (line in Coconut source)
    """
    kruskalWallis :: (Unbox a, Ord a) => [Vector a] -> Double
    -- the test's statistic
    """  #40 (line in Coconut source)
    _coconut_where_ranks_1 = kruskalWallisRank(samples)  #42 (line in Coconut source)
    _coconut_where_n_0 = sum(map(len, samples))  #43 (line in Coconut source)
    _coconut_where_middle_0 = (_coconut_where_n_0 + 1) / 2  #44 (line in Coconut source)
    _coconut_where_between_0 = sum((len(rs) * (mean(rs) - _coconut_where_middle_0)**2 for rs in _coconut_where_ranks_1))  #45 (line in Coconut source)
    _coconut_where_total_0 = sum(((r - _coconut_where_middle_0)**2 for rs in _coconut_where_ranks_1 for r in rs))  #46 (line in Coconut source)


    return (_coconut_where_n_0 - 1) * _coconut_where_between_0 / _coconut_where_total_0  #41 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(kruskalWallis)  #36 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def kruskalWallisTest(samples: _coconut.typing.Sequence[_coconut.typing.Sequence[T.Any]]) -> Maybe[Test[Unit]]:  #49 (line in Coconut source)
    """
    kruskalWallisTest :: (Ord a, Unbox a) => [Vector a] -> Maybe (Test ())
    -- Nothing if any sample has fewer than five numbers
    """  #53 (line in Coconut source)
    _coconut_where_enough_0 = len(samples) > 1 and all((len(xs) > 4 for xs in samples))  #59 (line in Coconut source)
    _coconut_where_k_0 = kruskalWallis(samples) if _coconut_where_enough_0 else 0.0  #60 (line in Coconut source)


    if _coconut_where_enough_0:  #55 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Test(mkPValue(complCumulative(chiSquared(len(samples) - 1), _coconut_where_k_0)), _coconut_where_k_0, ()))  #55 (line in Coconut source)
    return nothing  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(kruskalWallisTest)  #49 (line in Coconut source)


__all__ = [  #63 (line in Coconut source)
    "kruskalWallisRank",  #64 (line in Coconut source)
    "kruskalWallis",  #65 (line in Coconut source)
    "kruskalWallisTest",  #66 (line in Coconut source)
    "AGreater",  #67 (line in Coconut source)
    "BGreater",  #68 (line in Coconut source)
    "NotSignificant",  #69 (line in Coconut source)
    "PositionTest",  #70 (line in Coconut source)
    "SamplesDiffer",  #71 (line in Coconut source)
    "Significant",  #72 (line in Coconut source)
    "Test",  #73 (line in Coconut source)
    "TestResult",  #74 (line in Coconut source)
    "isSignificant",  #75 (line in Coconut source)
    "significant"]  #76 (line in Coconut source)
