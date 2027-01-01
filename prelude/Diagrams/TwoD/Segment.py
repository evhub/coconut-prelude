#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd9af21ef

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Diagrams/TwoD/Segment.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Segment (the diagrams-lib package): where segments cross, and
which of their points is closest to another one.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import math as _math  #8 (line in Coconut source)

from prelude.Diagrams.Core.Transform import Vector  #10 (line in Coconut source)
from prelude.Diagrams.Located import Located  #11 (line in Coconut source)
from prelude.Diagrams.Located import at  #11 (line in Coconut source)
from prelude.Diagrams.Segment import FCubic  #12 (line in Coconut source)
from prelude.Diagrams.Segment import FixedSegment  #12 (line in Coconut source)
from prelude.Diagrams.Segment import FLinear  #12 (line in Coconut source)
from prelude.Diagrams.Solve.Polynomial import cubForm  #13 (line in Coconut source)
from prelude.Diagrams.TwoD.Vector import cross2  #14 (line in Coconut source)
from prelude.Linear.Affine import P  #15 (line in Coconut source)
from prelude.Linear.Affine import Point  #15 (line in Coconut source)


_eps = 1e-8  #18 (line in Coconut source)


def _in_range(t: float) -> bool:  #21 (line in Coconut source)
    return -_eps < t < 1 + _eps  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_range)  #21 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def intersectPointsS(s1: FixedSegment, s2: FixedSegment) -> T.List[Point]:  #24 (line in Coconut source)
    """
    intersectPointsS :: FixedSegment V2 n -> FixedSegment V2 n -> [P2 n]
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(intersectPointsS_)(_eps, s1, s2)  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectPointsS)  #24 (line in Coconut source)


def intersectPointsS_(eps: float, s1: FixedSegment, s2: FixedSegment) -> T.List[Point]:  #31 (line in Coconut source)
    """
    intersectPointsS' :: n -> FixedSegment V2 n -> FixedSegment V2 n -> [P2 n]
    -- to within eps
    """  #35 (line in Coconut source)
    return [p for _, _, p in segmentSegment(eps, s1, s2)]  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectPointsS_)  #31 (line in Coconut source)


if TYPE_CHECKING:  #39 (line in Coconut source)
    def segmentSegment(eps: float, s1: FixedSegment, s2: FixedSegment) -> T.List[(_coconut.typing.Tuple[float, float, Point])]:  #39 (line in Coconut source)
        """
    segmentSegment :: n -> FixedSegment V2 n -> FixedSegment V2 n -> [(n, n, P2 n)]
    -- where on each segment they cross, and that point; if they're on top of
    --  each other, there's nothing
    """  #39 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #46 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        if _coconut.isinstance(s1, FLinear):  #46 (line in Coconut source)
            _coconut_case_p0_0 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(s1))[0]  #46 (line in Coconut source)
            _coconut_case_p1_0 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(s1))[1]  #46 (line in Coconut source)
            return [  #47 (line in Coconut source)
                (t, u, p)  #48 (line in Coconut source)
                for t, u, p in lineSegment(eps, at(_coconut_case_p1_0.unP - _coconut_case_p0_0.unP, _coconut_case_p0_0), s2)  #49 (line in Coconut source)
                if _in_range(t)]  #50 (line in Coconut source)
        if _coconut.isinstance(s2, FLinear):  #52 (line in Coconut source)
            _coconut_case_p0_1 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(s2))[0]  #52 (line in Coconut source)
            _coconut_case_p1_1 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(s2))[1]  #52 (line in Coconut source)
            return [  #53 (line in Coconut source)
                (t, u, p)  #54 (line in Coconut source)
                for u, t, p in lineSegment(eps, at(_coconut_case_p1_1.unP - _coconut_case_p0_1.unP, _coconut_case_p0_1), s1)  #55 (line in Coconut source)
                if _in_range(u)]  #56 (line in Coconut source)
        # those found from more than one pair of pieces are only wanted once
        found = [  #60 (line in Coconut source)
            hit  #61 (line in Coconut source)
            for hit in map(_coconut_partial(_refined, eps, s1, s2), _guesses(s1, s2, (0, 1), (0, 1)))  #62 (line in Coconut source)
            if hit is not None]  #63 (line in Coconut source)
        return reduce(  #65 (line in Coconut source)
            lambda hits, hit: hits if any(  #66 (line in Coconut source)
                (_apart(hit[2], p) < 10 * eps for _, _, p in hits))  #67 (line in Coconut source)
            else [*hits, hit],  #68 (line in Coconut source)
            found, [])  #69 (line in Coconut source)


else:  #39 (line in Coconut source)
    @_coconut_match_params('0 eps, s1, s2', {"eps": 'float', "s1": 'FixedSegment', "s2": 'FixedSegment', "return": 'T.List[(_coconut.typing.Tuple[float, float, Point])]'})  #39 (line in Coconut source)
    def segmentSegment(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)
        """
    segmentSegment :: n -> FixedSegment V2 n -> FixedSegment V2 n -> [(n, n, P2 n)]
    -- where on each segment they cross, and that point; if they're on top of
    --  each other, there's nothing
    """  #39 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
        if not _coconut_match_check_0:  #46 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("eps" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s2" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                _coconut_match_set_name_eps = _coconut_match_args[0]  #46 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #46 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s2")  #46 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FLinear if TYPE_CHECKING or _coconut_type(FLinear) is _coconut_type else _coconut_checkable(FLinear)):  #46 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #46 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_1  #46 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #46 (line in Coconut source)
                        _coconut_match_set_name_p0 = _coconut_match_temp_2[0]  #46 (line in Coconut source)
                        _coconut_match_set_name_p1 = _coconut_match_temp_2[1]  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #46 (line in Coconut source)
                        _coconut_match_check_0 = None  #46 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, FLinear, 'FLinear', 2, ())  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                eps = _coconut_match_set_name_eps  #46 (line in Coconut source)
                p0 = _coconut_match_set_name_p0  #46 (line in Coconut source)
                p1 = _coconut_match_set_name_p1  #46 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #46 (line in Coconut source)

                return [(t, u, p)  #48 (line in Coconut source)
                    for t, u, p in lineSegment(eps, at(p1.unP - p0.unP, p0), s2)  #49 (line in Coconut source)
                    if _in_range(t)]  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("eps" not in _coconut_match_kwargs) and ("s1" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_eps = _coconut_match_args[0]  #52 (line in Coconut source)
                _coconut_match_set_name_s1 = _coconut_match_args[1]  #52 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, FLinear if TYPE_CHECKING or _coconut_type(FLinear) is _coconut_type else _coconut_checkable(FLinear)):  #52 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_p0 = _coconut_match_temp_4[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_p1 = _coconut_match_temp_4[1]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #52 (line in Coconut source)
                        _coconut_match_check_0 = None  #52 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, FLinear, 'FLinear', 2, ())  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                eps = _coconut_match_set_name_eps  #52 (line in Coconut source)
                s1 = _coconut_match_set_name_s1  #52 (line in Coconut source)
                p0 = _coconut_match_set_name_p0  #52 (line in Coconut source)
                p1 = _coconut_match_set_name_p1  #52 (line in Coconut source)

                return [(t, u, p)  #54 (line in Coconut source)
                    for u, t, p in lineSegment(eps, at(p1.unP - p0.unP, p0), s1)  #55 (line in Coconut source)
                    if _in_range(u)]  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("eps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s2" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("eps")  #58 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s1")  #58 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s2")  #58 (line in Coconut source)
                _coconut_match_set_name_eps = _coconut_match_temp_5  #58 (line in Coconut source)
                _coconut_match_set_name_s1 = _coconut_match_temp_6  #58 (line in Coconut source)
                _coconut_match_set_name_s2 = _coconut_match_temp_7  #58 (line in Coconut source)
                if not _coconut_match_kwargs:  #58 (line in Coconut source)
                    _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                eps = _coconut_match_set_name_eps  #58 (line in Coconut source)
                s1 = _coconut_match_set_name_s1  #58 (line in Coconut source)
                s2 = _coconut_match_set_name_s2  #58 (line in Coconut source)

                found = [  #60 (line in Coconut source)
                    hit  #61 (line in Coconut source)
                    for hit in map(_coconut_partial(_refined, eps, s1, s2), _guesses(s1, s2, (0, 1), (0, 1)))  #62 (line in Coconut source)
                    if hit is not None]  #63 (line in Coconut source)
                return reduce(  #65 (line in Coconut source)
                    lambda hits, hit: hits if any(  #66 (line in Coconut source)
                        (_apart(hit[2], p) < 10 * eps for _, _, p in hits))  #67 (line in Coconut source)
                    else [*hits, hit],  #68 (line in Coconut source)
                    found, [])  #69 (line in Coconut source)



        if not _coconut_match_check_0:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def segmentSegment', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #39 (line in Coconut source)




@_coconut_tco  #74 (line in Coconut source)
def _apart(p: Point, q: Point) -> float:  #74 (line in Coconut source)
    return _coconut_tail_call_of(_math.hypot)(  #74 (line in Coconut source)
        p.unP.x - q.unP.x, p.unP.y - q.unP.y)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apart)  #74 (line in Coconut source)


def _box(segment: FixedSegment) -> (_coconut.typing.Tuple[float, float, float, float]):  #79 (line in Coconut source)
    xs, ys = [p.unP.x for p in segment], [p.unP.y for p in segment]  #80 (line in Coconut source)
    return (min(xs), max(xs), min(ys), max(ys))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_box)  #79 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    def _flat(segment: FixedSegment) -> bool:  #84 (line in Coconut source)
        """If a segment is close to a straight line, along which it goes about evenly."""  #84 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        if _coconut.isinstance(segment, FCubic) and _coconut.bool():  #87 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[0]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, P)  #87 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[1]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, P)  #87 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[2]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, P)  #87 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[3]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, P)  #87 (line in Coconut source)
            a = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_0))[0]  #87 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_1))[0]  #87 (line in Coconut source)
            c = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_2))[0]  #87 (line in Coconut source)
            d = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_3))[0]  #87 (line in Coconut source)
            return (max(  #88 (line in Coconut source)
                    abs(a.x - 2 * b.x + c.x),  #89 (line in Coconut source)
                    abs(a.y - 2 * b.y + c.y),  #90 (line in Coconut source)
                    abs(b.x - 2 * c.x + d.x),  #91 (line in Coconut source)
                    abs(b.y - 2 * c.y + d.y)  #92 (line in Coconut source)
                ) <= 0.01 * _math.hypot(d.x - a.x, d.y - a.y) + 1e-12)  #93 (line in Coconut source)
        return True  #95 (line in Coconut source)


else:  #84 (line in Coconut source)
    @_coconut_match_params('1 segment', {"segment": 'FixedSegment', "return": 'bool'})  #84 (line in Coconut source)
    def _flat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        """If a segment is close to a straight line, along which it goes about evenly."""  #84 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        if not _coconut_match_check_1:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, FCubic if TYPE_CHECKING or _coconut_type(FCubic) is _coconut_type else _coconut_checkable(FCubic)):  #87 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #87 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #87 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9[1]  #87 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_9[2]  #87 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_9[3]  #87 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_10, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))) and (_coconut.isinstance(_coconut_match_temp_11, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))) and (_coconut.isinstance(_coconut_match_temp_12, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))) and (_coconut.isinstance(_coconut_match_temp_13, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))):  #87 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_10, P, 'P', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_11, P, 'P', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_12, P, 'P', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_13, P, 'P', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #87 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_14[0]  #87 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_15[0]  #87 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_16[0]  #87 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_17[0]  #87 (line in Coconut source)
                                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                    _coconut_match_check_1 = True  #87 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #87 (line in Coconut source)
                                _coconut_match_check_1 = None  #87 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_10, P, 'P', 1, ())  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #87 (line in Coconut source)
                        _coconut_match_check_1 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, FCubic, 'FCubic', 4, ())  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                a = _coconut_match_set_name_a  #87 (line in Coconut source)
                b = _coconut_match_set_name_b  #87 (line in Coconut source)
                c = _coconut_match_set_name_c  #87 (line in Coconut source)
                d = _coconut_match_set_name_d  #87 (line in Coconut source)

                return (max(  #88 (line in Coconut source)
                        abs(a.x - 2 * b.x + c.x),  #89 (line in Coconut source)
                        abs(a.y - 2 * b.y + c.y),  #90 (line in Coconut source)
                        abs(b.x - 2 * c.x + d.x),  #91 (line in Coconut source)
                        abs(b.y - 2 * c.y + d.y)  #92 (line in Coconut source)
                    ) <= 0.01 * _math.hypot(d.x - a.x, d.y - a.y) + 1e-12)  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            if _coconut_match_args_len == 1:  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)

                return True  #95 (line in Coconut source)



        if not _coconut_match_check_1:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flat', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #84 (line in Coconut source)




def _guesses(  #98 (line in Coconut source)
    s1: FixedSegment,  #99 (line in Coconut source)
    s2: FixedSegment,  #100 (line in Coconut source)
    range1: (_coconut.typing.Tuple[float, float]),  #101 (line in Coconut source)
    range2: (_coconut.typing.Tuple[float, float])  #102 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[float, float])]:  #103 (line in Coconut source)
    """Places on two segments where pieces of them that are about straight might cross."""  #104 (line in Coconut source)
    left1, right1, bottom1, top1 = _box(s1)  #105 (line in Coconut source)
    left2, right2, bottom2, top2 = _box(s2)  #106 (line in Coconut source)
    if left1 > right2 or left2 > right1 or bottom1 > top2 or bottom2 > top1:  #107 (line in Coconut source)
        return []  #108 (line in Coconut source)
    mid1, mid2 = sum(range1) / 2, sum(range2) / 2  #109 (line in Coconut source)
    if not _flat(s1):  #110 (line in Coconut source)
        before, after = s1.__splitAtParam__(0.5)  #111 (line in Coconut source)
        return _guesses(before, s2, (range1[0], mid1), range2) + _guesses(  #112 (line in Coconut source)
            after, s2, (mid1, range1[1]), range2)  #113 (line in Coconut source)
    if not _flat(s2):  #115 (line in Coconut source)
        before2, after2 = s2.__splitAtParam__(0.5)  #116 (line in Coconut source)
        return _guesses(s1, before2, range1, (range2[0], mid2)) + _guesses(  #117 (line in Coconut source)
            s1, after2, range1, (mid2, range2[1]))  #118 (line in Coconut source)
    return [(mid1, mid2),]  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_guesses)  #98 (line in Coconut source)


def _refined(  #123 (line in Coconut source)
    eps: float,  #124 (line in Coconut source)
    s1: FixedSegment,  #125 (line in Coconut source)
    s2: FixedSegment,  #126 (line in Coconut source)
    guess: (_coconut.typing.Tuple[float, float])) -> _coconut.typing.Optional[((_coconut.typing.Tuple[float, float, Point]))]:  #127 (line in Coconut source)
    """Where two segments cross, found by Newton's method from a guess, if they do near there."""  #129 (line in Coconut source)
    _coconut_where_t_0, _coconut_where_u_0 = _newton(eps, s1, s2, guess, 40)  #135 (line in Coconut source)
    _coconut_where_p_0 = s1.__atParam__(_coconut_where_t_0)  #136 (line in Coconut source)


    return ((_coconut_where_t_0, _coconut_where_u_0, _coconut_where_p_0)  #130 (line in Coconut source)
        if _apart(_coconut_where_p_0, s2.__atParam__(_coconut_where_u_0)) <= eps and _in_range(_coconut_where_t_0) and _in_range(_coconut_where_u_0)  #132 (line in Coconut source)
        else None)  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refined)  #123 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def _newton(eps: float, s1: FixedSegment, s2: FixedSegment, guess: (_coconut.typing.Tuple[float, float]), tries: int) -> (_coconut.typing.Tuple[float, float]):  #139 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #139 (line in Coconut source)
            if _coconut.isinstance(guess, _coconut.tuple) and _coconut.len(guess) == 2:  #139 (line in Coconut source)
                pass  #139 (line in Coconut source)
            else:  #139 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(guess, guess if not _coconut.isinstance(guess, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #139 (line in Coconut source)
        if tries == 0:  #147 (line in Coconut source)
            return guess  #147 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((guess,)))  #148 (line in Coconut source)
        if _coconut.isinstance(guess, _coconut.abc.Sequence) and _coconut.len(guess) == 2:  #148 (line in Coconut source)
            t = guess[0]  # pyright: ignore[reportGeneralTypeIssues]  #148 (line in Coconut source)
            u = guess[1]  # pyright: ignore[reportGeneralTypeIssues]  #148 (line in Coconut source)
            off = s2.__atParam__(u).unP - s1.__atParam__(t).unP  #149 (line in Coconut source)
            along1, along2 = s1.__tangentAtParam__(t), s2.__tangentAtParam__(u)  #150 (line in Coconut source)
            det = cross2(along1, along2)  #151 (line in Coconut source)
            if det == 0 or max(abs(off.x), abs(off.y)) <= eps / 100:  #152 (line in Coconut source)
                return (t, u)  #153 (line in Coconut source)
            closer = (t + cross2(off, along2) / det, u + cross2(off, along1) / det)  #154 (line in Coconut source)
            return (  #155 (line in Coconut source)
                _newton(eps, s1, s2, closer, tries - 1)  #156 (line in Coconut source)
                if all((-1 < x < 2 for x in closer))  #157 (line in Coconut source)
                else (t, u))  #158 (line in Coconut source)


        raise _coconut.NotImplementedError  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('0 eps, s1, s2, guess, tries', {"eps": 'float', "s1": 'FixedSegment', "s2": 'FixedSegment', "guess": '(_coconut.typing.Tuple[float, float])', "tries": 'int', "return": '(_coconut.typing.Tuple[float, float])'})  #139 (line in Coconut source)
    def _newton(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)

        while True:  #139 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #139 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #139 (line in Coconut source)
            if not _coconut_match_check_2:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("guess" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("tries" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("guess")  #147 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("tries")  #147 (line in Coconut source)
                    _coconut_match_set_name_guess = _coconut_match_temp_18  #147 (line in Coconut source)
                    _coconut_match_set_name_tries = _coconut_match_temp_19  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_2 = True  #147 (line in Coconut source)
                if _coconut_match_check_2:  #147 (line in Coconut source)
                    guess = _coconut_match_set_name_guess  #147 (line in Coconut source)
                    tries = _coconut_match_set_name_tries  #147 (line in Coconut source)
                    if tries == 0:  #147 (line in Coconut source)

                        return guess  #147 (line in Coconut source)
                    else:  #147 (line in Coconut source)
                        _coconut_match_check_2 = False  #147 (line in Coconut source)

            if not _coconut_match_check_2:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("eps" not in _coconut_match_kwargs) and ("s1" not in _coconut_match_kwargs) and ("s2" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("tries" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                    _coconut_match_set_name_eps = _coconut_match_args[0]  #148 (line in Coconut source)
                    _coconut_match_set_name_s1 = _coconut_match_args[1]  #148 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_args[2]  #148 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[3]  #148 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("tries")  #148 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2):  #148 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_20[0]  #148 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_20[1]  #148 (line in Coconut source)
                        _coconut_match_set_name_tries = _coconut_match_temp_21  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_2 = True  #148 (line in Coconut source)
                if _coconut_match_check_2:  #148 (line in Coconut source)
                    eps = _coconut_match_set_name_eps  #148 (line in Coconut source)
                    s1 = _coconut_match_set_name_s1  #148 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #148 (line in Coconut source)
                    t = _coconut_match_set_name_t  #148 (line in Coconut source)
                    u = _coconut_match_set_name_u  #148 (line in Coconut source)
                    tries = _coconut_match_set_name_tries  #148 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #148 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(eps, s1, s2, (t, u), tries)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #148 (line in Coconut source)

                    off = s2.__atParam__(u).unP - s1.__atParam__(t).unP  #149 (line in Coconut source)
                    along1, along2 = s1.__tangentAtParam__(t), s2.__tangentAtParam__(u)  #150 (line in Coconut source)
                    det = cross2(along1, along2)  #151 (line in Coconut source)
                    if det == 0 or max(abs(off.x), abs(off.y)) <= eps / 100:  #152 (line in Coconut source)
                        return (t, u)  #153 (line in Coconut source)
                    closer = (t + cross2(off, along2) / det, u + cross2(off, along1) / det)  #154 (line in Coconut source)
                    if all((-1 < x < 2 for x in closer)):  #157 (line in Coconut source)
                        try:  #156 (line in Coconut source)
                            _coconut_tre_check_0 = _newton is _coconut_recursive_func_0  #156 (line in Coconut source)
                        except _coconut.NameError:  #156 (line in Coconut source)
                            _coconut_tre_check_0 = False  #156 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #156 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #155 (line in Coconut source)
                                eps, s1, s2, closer, tries - 1,), {}  #156 (line in Coconut source)
                            continue  #155 (line in Coconut source)
                        else:  #156 (line in Coconut source)
                            return _coconut_tail_call_of(_newton)(eps, s1, s2, closer, tries - 1)  #156 (line in Coconut source)
                    return (t, u)  #158 (line in Coconut source)



            if _coconut_match_check_2 is False:  #139 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _newton', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)
            return None  #139 (line in Coconut source)

    _coconut_recursive_func_0 = _newton  #139 (line in Coconut source)



if TYPE_CHECKING:  #162 (line in Coconut source)
    def lineSegment(eps: float, line: Located[Vector], segment: FixedSegment) -> T.List[(_coconut.typing.Tuple[float, float, Point])]:  #162 (line in Coconut source)
        """
    lineSegment :: n -> Located (V2 n) -> FixedSegment V2 n -> [(n, n, P2 n)]
    -- where a line crosses a segment: how many times its vector that is
    --  along the line, where it is on the segment, and the point
    """  #162 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #162 (line in Coconut source)
            if _coconut.isinstance(line, _coconut.unhandled_data_type(Located, 2)[0] or Located):  #162 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(line))[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(P, 1)[0] or P):  #162 (line in Coconut source)
                    pass  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #162 (line in Coconut source)
            else:  #162 (line in Coconut source)
                _coconut.match_must_be_total(line)  #162 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut.isinstance(line, Located) and _coconut.isinstance(segment, FLinear) and _coconut.bool():  #173 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(line))[0]  #173 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, P)  #173 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[0]  #173 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, P)  #173 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[1]  #173 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, P)  #173 (line in Coconut source)
            _coconut_case_p_0 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_4))[0]  #173 (line in Coconut source)
            _coconut_case_v_0 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(line))[1]  #173 (line in Coconut source)
            q0 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_5))[0]  #173 (line in Coconut source)
            q1 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_6))[0]  #173 (line in Coconut source)
            _coconut_case_segment_0 = segment  #173 (line in Coconut source)
            w, off = q1 - q0, q0 - _coconut_case_p_0  #174 (line in Coconut source)
            det = cross2(_coconut_case_v_0, w)  #175 (line in Coconut source)
            if det == 0:  #176 (line in Coconut source)
                return []  #177 (line in Coconut source)
            t, _coconut_case_u_0 = cross2(off, w) / det, cross2(off, _coconut_case_v_0) / det  #178 (line in Coconut source)
            return [(t, _coconut_case_u_0, _coconut_case_segment_0.__atParam__(_coconut_case_u_0)),] if _in_range(_coconut_case_u_0) else []  #179 (line in Coconut source)
        if _coconut.isinstance(line, Located) and _coconut.bool():  #180 (line in Coconut source)
            _coconut_case_segment_1 = _coconut_sentinel  #180 (line in Coconut source)
            _coconut_case_item_7 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(line))[0]  #180 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, P)  #180 (line in Coconut source)
            _coconut_case_p_1 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_7))[0]  #180 (line in Coconut source)
            _coconut_case_v_1 = _coconut.data_fields_tuple(_coconut.fields_of(Located)(line))[1]  #180 (line in Coconut source)
            across = [cross2(_coconut_case_v_1, q.unP - _coconut_case_p_1) for q in _coconut_case_segment_1]  #181 (line in Coconut source)
            a, b, c, d = across  #182 (line in Coconut source)
            square = _coconut_case_v_1.x * _coconut_case_v_1.x + _coconut_case_v_1.y * _coconut_case_v_1.y  #183 (line in Coconut source)
            places = [  #184 (line in Coconut source)
                u  #185 (line in Coconut source)
                for u in cubForm(  #186 (line in Coconut source)
                    d - 3 * c + 3 * b - a, 3 * a - 6 * b + 3 * c, 3 * (b - a), a)  #187 (line in Coconut source)
                if _in_range(u)]  #189 (line in Coconut source)
            return [  #191 (line in Coconut source)
                (((q.unP.x - _coconut_case_p_1.x) * _coconut_case_v_1.x + (q.unP.y - _coconut_case_p_1.y) * _coconut_case_v_1.y) / square, u, q)  #192 (line in Coconut source)
                for u, q in ((u, _coconut_case_segment_1.__atParam__(u)) for u in places)]  #193 (line in Coconut source)


        # the closest points:


        raise _coconut.NotImplementedError  #162 (line in Coconut source)
else:  #162 (line in Coconut source)
    @_coconut_match_params('2 eps, line, segment', {"eps": 'float', "line": 'Located[Vector]', "segment": 'FixedSegment', "return": 'T.List[(_coconut.typing.Tuple[float, float, Point])]'})  #162 (line in Coconut source)
    def lineSegment(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
        """
    lineSegment :: n -> Located (V2 n) -> FixedSegment V2 n -> [(n, n, P2 n)]
    -- where a line crosses a segment: how many times its vector that is
    --  along the line, where it is on the segment, and the point
    """  #162 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #162 (line in Coconut source)
        if not TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_temp_23 = _coconut_sentinel  #162 (line in Coconut source)
        if not _coconut_match_check_3:  #173 (line in Coconut source)
            if not TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Located if TYPE_CHECKING or _coconut_type(Located) is _coconut_type else _coconut_checkable(Located))) if 2 <= _coconut_match_args_len <= 3 else False  #173 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #173 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("segment" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #173 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("segment")  #173 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, Located if TYPE_CHECKING or _coconut_type(Located) is _coconut_type else _coconut_checkable(Located)))) and (_coconut.isinstance(_coconut_match_temp_25, FLinear if TYPE_CHECKING or _coconut_type(FLinear) is _coconut_type else _coconut_checkable(FLinear))):  #173 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_24, Located, 'Located', 2)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                        _coconut_match_set_name_segment = _coconut_match_temp_25  #173 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                        if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_26 is not None):  #173 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_22[0]  #173 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_22[1]  #173 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_temp_26[0]  #173 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_temp_26[1]  #173 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_27, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))) and (_coconut.isinstance(_coconut_match_temp_28, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))) and (_coconut.isinstance(_coconut_match_temp_29, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))):  #173 (line in Coconut source)
                                _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_27, P, 'P', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                                _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_28, P, 'P', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, P, 'P', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                                if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #173 (line in Coconut source)
                                    _coconut_match_set_name_p = _coconut_match_temp_23[0]  #173 (line in Coconut source)
                                    _coconut_match_set_name_q0 = _coconut_match_temp_30[0]  #173 (line in Coconut source)
                                    _coconut_match_set_name_q1 = _coconut_match_temp_31[0]  #173 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                                        _coconut_match_check_3 = True  #173 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #173 (line in Coconut source)
                                    _coconut_match_check_3 = None  #173 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_27, P, 'P', 1, ())  #173 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #173 (line in Coconut source)
                            _coconut_match_check_3 = None  #173 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_24, Located, 'Located', 2, ())  #173 (line in Coconut source)
                if _coconut_match_check_3:  #173 (line in Coconut source)
                    p = _coconut_match_set_name_p  #173 (line in Coconut source)
                    v = _coconut_match_set_name_v  #173 (line in Coconut source)
                    segment = _coconut_match_set_name_segment  #173 (line in Coconut source)
                    q0 = _coconut_match_set_name_q0  #173 (line in Coconut source)
                    q1 = _coconut_match_set_name_q1  #173 (line in Coconut source)

                    w, off = q1 - q0, q0 - p  #174 (line in Coconut source)
                    det = cross2(v, w)  #175 (line in Coconut source)
                    if det == 0:  #176 (line in Coconut source)
                        return []  #177 (line in Coconut source)
                    t, u = cross2(off, w) / det, cross2(off, v) / det  #178 (line in Coconut source)
                    return [(t, u, segment.__atParam__(u)),] if _in_range(u) else []  #179 (line in Coconut source)

        if not _coconut_match_check_3:  #180 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #180 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #180 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("segment" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  #180 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("segment")  #180 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_32, Located if TYPE_CHECKING or _coconut_type(Located) is _coconut_type else _coconut_checkable(Located))):  #180 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, Located, 'Located', 2) if TYPE_CHECKING or _coconut_match_temp_22 is not _coconut_match_temp_32 else _coconut_match_temp_32  # type: _coconut_matched_fields  #180 (line in Coconut source)
                        _coconut_match_set_name_segment = _coconut_match_temp_33  #180 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #180 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut_match_temp_34[0]  #180 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_34[1]  #180 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_match_temp_35 or _coconut.isinstance(_coconut_match_temp_35, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))):  #180 (line in Coconut source)
                                _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, P, 'P', 1) if TYPE_CHECKING or _coconut_match_temp_23 is not _coconut_match_temp_35 else _coconut_match_temp_35  # type: _coconut_matched_fields  #180 (line in Coconut source)
                                if _coconut_match_temp_36 is not None:  #180 (line in Coconut source)
                                    _coconut_match_set_name_p = _coconut_match_temp_36[0]  #180 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                        _coconut_match_check_3 = True  #180 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #180 (line in Coconut source)
                                    _coconut_match_check_3 = None  #180 (line in Coconut source)
                                    _coconut_match_left_out_2 = (_coconut_match_temp_35, P, 'P', 1, ())  #180 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #180 (line in Coconut source)
                            _coconut_match_check_3 = None  #180 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_32, Located, 'Located', 2, ())  #180 (line in Coconut source)
                if _coconut_match_check_3:  #180 (line in Coconut source)
                    p = _coconut_match_set_name_p  #180 (line in Coconut source)
                    v = _coconut_match_set_name_v  #180 (line in Coconut source)
                    segment = _coconut_match_set_name_segment  #180 (line in Coconut source)

                    across = [cross2(v, q.unP - p) for q in segment]  #181 (line in Coconut source)
                    a, b, c, d = across  #182 (line in Coconut source)
                    square = v.x * v.x + v.y * v.y  #183 (line in Coconut source)
                    places = [  #184 (line in Coconut source)
                        u  #185 (line in Coconut source)
                        for u in cubForm(  #186 (line in Coconut source)
                            d - 3 * c + 3 * b - a, 3 * a - 6 * b + 3 * c, 3 * (b - a), a)  #187 (line in Coconut source)
                        if _in_range(u)]  #189 (line in Coconut source)
                    return [(((q.unP.x - p.x) * v.x + (q.unP.y - p.y) * v.y) / square, u, q)  #192 (line in Coconut source)
                        for u, q in ((u, segment.__atParam__(u)) for u in places)]  #193 (line in Coconut source)






        if not _coconut_match_check_3:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lineSegment', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #162 (line in Coconut source)




@_coconut_tco  #200 (line in Coconut source)
def closestParam(segment: FixedSegment, p: Point) -> T.List[float]:  #200 (line in Coconut source)
    """
    closestParam :: FixedSegment V2 n -> P2 n -> [n]
    -- the places on a segment, other than the ends of a curve, that are
    --  closer to p than those next to them, or further away
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(closestParam_)(_eps, segment, p)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestParam)  #200 (line in Coconut source)


if TYPE_CHECKING:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def closestParam_(eps: float, segment: FixedSegment, p: Point) -> T.List[float]:  #209 (line in Coconut source)
        """
    closestParam' :: n -> FixedSegment V2 n -> P2 n -> [n]
    """  #209 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #209 (line in Coconut source)
            if _coconut.isinstance(segment, _coconut.unhandled_data_type(FLinear, 2)[0] or FLinear) and _coconut.isinstance(segment, _coconut.unhandled_data_type(FCubic, 4)[0] or FCubic):  #209 (line in Coconut source)
                pass  #209 (line in Coconut source)
            elif _coconut.isinstance(segment, _coconut.unhandled_data_type(FLinear, 2)[0] or FLinear):  #209 (line in Coconut source)
                _coconut.match_unhandled(segment)  #209 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[0]  #209 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[1]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(P, 1)[0] or P):  #209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(P, 1)[0] or P):  #209 (line in Coconut source)
                        if _coconut.isinstance(p, _coconut.unhandled_data_type(P, 1)[0] or P):  #209 (line in Coconut source)
                            pass  #209 (line in Coconut source)
                        else:  #209 (line in Coconut source)
                            _coconut.match_must_be_total(p)  #209 (line in Coconut source)
                    else:  #209 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #209 (line in Coconut source)
            elif _coconut.isinstance(segment, _coconut.unhandled_data_type(FCubic, 4)[0] or FCubic):  #209 (line in Coconut source)
                _coconut.match_unhandled(segment)  #209 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[0]  #209 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[1]  #209 (line in Coconut source)
                _coconut_exhaustiveness_field_5 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[2]  #209 (line in Coconut source)
                _coconut_exhaustiveness_field_6 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[3]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(P, 1)[0] or P):  #209 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(P, 1)[0] or P):  #209 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.unhandled_data_type(P, 1)[0] or P):  #209 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_6, _coconut.unhandled_data_type(P, 1)[0] or P):  #209 (line in Coconut source)
                                if _coconut.isinstance(p, _coconut.unhandled_data_type(P, 1)[0] or P):  #209 (line in Coconut source)
                                    pass  #209 (line in Coconut source)
                                else:  #209 (line in Coconut source)
                                    _coconut.match_must_be_total(p)  #209 (line in Coconut source)
                            else:  #209 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_6)  #209 (line in Coconut source)
                        else:  #209 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #209 (line in Coconut source)
                    else:  #209 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #209 (line in Coconut source)
                else:  #209 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #209 (line in Coconut source)
            else:  #209 (line in Coconut source)
                _coconut.match_must_be_total(segment)  #209 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
        if _coconut.isinstance(segment, FLinear) and _coconut.isinstance(p, P) and _coconut.bool():  #214 (line in Coconut source)
            _coconut_case_item_8 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[0]  #214 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, P)  #214 (line in Coconut source)
            _coconut_case_item_9 = _coconut.data_fields_tuple(_coconut.fields_of(FLinear)(segment))[1]  #214 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, P)  #214 (line in Coconut source)
            _coconut_case_a_0 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_8))[0]  #214 (line in Coconut source)
            _coconut_case_b_0 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_9))[0]  #214 (line in Coconut source)
            _coconut_case_p_2 = _coconut.data_fields_tuple(_coconut.fields_of(P)(p))[0]  #214 (line in Coconut source)
            v, w = _coconut_case_b_0 - _coconut_case_a_0, _coconut_case_p_2 - _coconut_case_a_0  #215 (line in Coconut source)
            return [max(0, min(1, (v.x * w.x + v.y * w.y) / (v.x * v.x + v.y * v.y))),]  #216 (line in Coconut source)
        if _coconut.isinstance(segment, FCubic) and _coconut.isinstance(p, P) and _coconut.bool():  #217 (line in Coconut source)
            _coconut_case_item_10 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[0]  #217 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, P)  #217 (line in Coconut source)
            _coconut_case_item_11 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[1]  #217 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, P)  #217 (line in Coconut source)
            _coconut_case_item_12 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[2]  #217 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, P)  #217 (line in Coconut source)
            _coconut_case_item_13 = _coconut.data_fields_tuple(_coconut.fields_of(FCubic)(segment))[3]  #217 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, P)  #217 (line in Coconut source)
            p0 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_10))[0]  #217 (line in Coconut source)
            p1 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_11))[0]  #217 (line in Coconut source)
            p2 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_12))[0]  #217 (line in Coconut source)
            p3 = _coconut.data_fields_tuple(_coconut.fields_of(P)(_coconut_case_item_13))[0]  #217 (line in Coconut source)
            _coconut_case_p_3 = _coconut.data_fields_tuple(_coconut.fields_of(P)(p))[0]  #217 (line in Coconut source)
            # the derivative of the square of the distance, whose coefficients start with the constant
            curves = [  #219 (line in Coconut source)
                [a - o, 3 * (b - a), 3 * a - 6 * b + 3 * c, d - 3 * c + 3 * b - a]  #220 (line in Coconut source)
                for a, b, c, d, o in zip(p0, p1, p2, p3, _coconut_case_p_3)]  #221 (line in Coconut source)
            products = [_times(curve, _derivative(curve)) for curve in curves]  #223 (line in Coconut source)
            return _roots(eps, [x + y for x, y in zip(*products)], 0, 1)  #224 (line in Coconut source)


        raise _coconut.NotImplementedError  #209 (line in Coconut source)
else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('3 eps, segment, p', {"eps": 'float', "segment": 'FixedSegment', "p": 'Point', "return": 'T.List[float]'})  #209 (line in Coconut source)
    def closestParam_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
        """
    closestParam' :: n -> FixedSegment V2 n -> P2 n -> [n]
    """  #209 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #209 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_temp_38 = _coconut_match_temp_39 = _coconut_sentinel  #209 (line in Coconut source)
        if not _coconut_match_check_4:  #214 (line in Coconut source)
            if _coconut_match_args_len == 3:  #214 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #214 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2]  #214 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_40, FLinear if TYPE_CHECKING or _coconut_type(FLinear) is _coconut_type else _coconut_checkable(FLinear))) and (_coconut.isinstance(_coconut_match_temp_41, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))):  #214 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_41, P, 'P', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                    if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_39 is not None):  #214 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_42[0]  #214 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_42[1]  #214 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_39[0]  #214 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_43, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))) and (_coconut.isinstance(_coconut_match_temp_44, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))):  #214 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_43, P, 'P', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_44, P, 'P', 1)  # type: _coconut_matched_fields  #214 (line in Coconut source)
                            if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_38 is not None):  #214 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_37[0]  #214 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_38[0]  #214 (line in Coconut source)
                                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                                    _coconut_match_check_4 = True  #214 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #214 (line in Coconut source)
                                _coconut_match_check_4 = None  #214 (line in Coconut source)
                                _coconut_match_left_out_3 = (_coconut_match_temp_43, P, 'P', 1, ())  #214 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #214 (line in Coconut source)
                        _coconut_match_check_4 = None  #214 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_40, FLinear, 'FLinear', 2, ())  #214 (line in Coconut source)
            if _coconut_match_check_4:  #214 (line in Coconut source)
                a = _coconut_match_set_name_a  #214 (line in Coconut source)
                b = _coconut_match_set_name_b  #214 (line in Coconut source)
                p = _coconut_match_set_name_p  #214 (line in Coconut source)

                v, w = b - a, p - a  #215 (line in Coconut source)
                return [max(0, min(1, (v.x * w.x + v.y * w.y) / (v.x * v.x + v.y * v.y))),]  #216 (line in Coconut source)

        if not _coconut_match_check_4:  #217 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("eps" not in _coconut_match_kwargs):  #217 (line in Coconut source)
                _coconut_match_set_name_eps = _coconut_match_args[0]  #217 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #217 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2]  #217 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_45, FCubic if TYPE_CHECKING or _coconut_type(FCubic) is _coconut_type else _coconut_checkable(FCubic))) and ((not TYPE_CHECKING and _coconut_match_temp_39 is _coconut_match_temp_46 or _coconut.isinstance(_coconut_match_temp_46, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)))):  #217 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, P, 'P', 1) if TYPE_CHECKING or _coconut_match_temp_39 is not _coconut_match_temp_46 else _coconut_match_temp_46  # type: _coconut_matched_fields  #217 (line in Coconut source)
                    if (_coconut_match_temp_47 is not None) and (_coconut_match_temp_48 is not None):  #217 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_47[0]  #217 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_47[1]  #217 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_temp_47[2]  #217 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_47[3]  #217 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_48[0]  #217 (line in Coconut source)
                        if ((not TYPE_CHECKING and _coconut_match_temp_37 is _coconut_match_temp_49 or _coconut.isinstance(_coconut_match_temp_49, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)))) and ((not TYPE_CHECKING and _coconut_match_temp_38 is _coconut_match_temp_50 or _coconut.isinstance(_coconut_match_temp_50, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P)))) and (_coconut.isinstance(_coconut_match_temp_51, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))) and (_coconut.isinstance(_coconut_match_temp_52, P if TYPE_CHECKING or _coconut_type(P) is _coconut_type else _coconut_checkable(P))):  #217 (line in Coconut source)
                            _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_49, P, 'P', 1) if TYPE_CHECKING or _coconut_match_temp_37 is not _coconut_match_temp_49 else _coconut_match_temp_49  # type: _coconut_matched_fields  #217 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_50, P, 'P', 1) if TYPE_CHECKING or _coconut_match_temp_38 is not _coconut_match_temp_50 else _coconut_match_temp_50  # type: _coconut_matched_fields  #217 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_51, P, 'P', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_52, P, 'P', 1)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                            if (_coconut_match_temp_53 is not None) and (_coconut_match_temp_54 is not None) and (_coconut_match_temp_55 is not None) and (_coconut_match_temp_56 is not None):  #217 (line in Coconut source)
                                _coconut_match_set_name_p0 = _coconut_match_temp_53[0]  #217 (line in Coconut source)
                                _coconut_match_set_name_p1 = _coconut_match_temp_54[0]  #217 (line in Coconut source)
                                _coconut_match_set_name_p2 = _coconut_match_temp_55[0]  #217 (line in Coconut source)
                                _coconut_match_set_name_p3 = _coconut_match_temp_56[0]  #217 (line in Coconut source)
                                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                                    _coconut_match_check_4 = True  #217 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #217 (line in Coconut source)
                                _coconut_match_check_4 = None  #217 (line in Coconut source)
                                _coconut_match_left_out_3 = (_coconut_match_temp_49, P, 'P', 1, ())  #217 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #217 (line in Coconut source)
                        _coconut_match_check_4 = None  #217 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_45, FCubic, 'FCubic', 4, ())  #217 (line in Coconut source)
            if _coconut_match_check_4:  #217 (line in Coconut source)
                eps = _coconut_match_set_name_eps  #217 (line in Coconut source)
                p0 = _coconut_match_set_name_p0  #217 (line in Coconut source)
                p1 = _coconut_match_set_name_p1  #217 (line in Coconut source)
                p2 = _coconut_match_set_name_p2  #217 (line in Coconut source)
                p3 = _coconut_match_set_name_p3  #217 (line in Coconut source)
                p = _coconut_match_set_name_p  #217 (line in Coconut source)

                curves = [  #219 (line in Coconut source)
                    [a - o, 3 * (b - a), 3 * a - 6 * b + 3 * c, d - 3 * c + 3 * b - a]  #220 (line in Coconut source)
                    for a, b, c, d, o in zip(p0, p1, p2, p3, p)]  #221 (line in Coconut source)
                products = [_times(curve, _derivative(curve)) for curve in curves]  #223 (line in Coconut source)
                return _coconut_tail_call_of(_roots)(eps, [x + y for x, y in zip(*products)], 0, 1)  #224 (line in Coconut source)



        if not _coconut_match_check_4:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def closestParam_', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #209 (line in Coconut source)




def _derivative(poly: _coconut.typing.Sequence[float]) -> T.List[float]:  #227 (line in Coconut source)
    return [i * a for i, a in enumerate(poly)][1:]  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derivative)  #227 (line in Coconut source)


def _times(xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> T.List[float]:  #230 (line in Coconut source)
    return [sum((xs[i] * ys[k - i] for i in range(len(xs)) if 0 <= k - i < len(ys)))  #231 (line in Coconut source)
        for k in range(len(xs) + len(ys) - 1)]  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #230 (line in Coconut source)


def _value(poly: _coconut.typing.Sequence[float], x: float) -> float:  #236 (line in Coconut source)
    return reduce(  #236 (line in Coconut source)
        lambda total, a: total * x + a, reversed(poly), 0)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #236 (line in Coconut source)


def _roots(eps: float, poly: _coconut.typing.Sequence[float], lo: float, hi: float) -> T.List[float]:  #241 (line in Coconut source)
    """The roots of a polynomial that are between two numbers, and between those of its derivative."""  #242 (line in Coconut source)
    if len(poly) < 2:  #243 (line in Coconut source)
        return []  #244 (line in Coconut source)
    turns = [lo, *_roots(eps, _derivative(poly), lo, hi), hi]  #245 (line in Coconut source)
    return [  #246 (line in Coconut source)
        _bisected(eps, poly, a, b) for a, b in windowsof(2, turns)  #247 (line in Coconut source)
        if (_value(poly, a) < 0) != (_value(poly, b) < 0)]  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_roots)  #241 (line in Coconut source)


if TYPE_CHECKING:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    def _bisected(eps: float, poly: _coconut.typing.Sequence[float], a: float, b: float) -> float:  #252 (line in Coconut source)

        if b - a < eps:  #254 (line in Coconut source)
            return (a + b) / 2  #254 (line in Coconut source)
        mid = (a + b) / 2  #256 (line in Coconut source)
        same = (_value(poly, a) < 0) == (_value(poly, mid) < 0)  #257 (line in Coconut source)
        return _bisected(eps, poly, mid, b) if same else _bisected(eps, poly, a, mid)  #258 (line in Coconut source)


else:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    @_coconut_match_params('0 eps, poly, a, b', {"eps": 'float', "poly": '_coconut.typing.Sequence[float]', "a": 'float', "b": 'float', "return": 'float'})  #252 (line in Coconut source)
    def _bisected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)

        while True:  #252 (line in Coconut source)
            _coconut_match_check_5 = False  # type: _coconut.bool  #252 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #252 (line in Coconut source)
            if not _coconut_match_check_5:  #254 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("eps" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                    _coconut_match_set_name_eps = _coconut_match_args[0]  #254 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("a")  #254 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #254 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_57  #254 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_58  #254 (line in Coconut source)
                    if not _coconut_match_kwargs:  #254 (line in Coconut source)
                        _coconut_match_check_5 = True  #254 (line in Coconut source)
                if _coconut_match_check_5:  #254 (line in Coconut source)
                    eps = _coconut_match_set_name_eps  #254 (line in Coconut source)
                    a = _coconut_match_set_name_a  #254 (line in Coconut source)
                    b = _coconut_match_set_name_b  #254 (line in Coconut source)
                    if b - a < eps:  #254 (line in Coconut source)

                        return (a + b) / 2  #254 (line in Coconut source)
                    else:  #254 (line in Coconut source)
                        _coconut_match_check_5 = False  #254 (line in Coconut source)

            if not _coconut_match_check_5:  #255 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #255 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("eps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("poly" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("eps")  #255 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("poly")  #255 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("a")  #255 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #255 (line in Coconut source)
                    _coconut_match_set_name_eps = _coconut_match_temp_59  #255 (line in Coconut source)
                    _coconut_match_set_name_poly = _coconut_match_temp_60  #255 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_61  #255 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_62  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_5 = True  #255 (line in Coconut source)
                if _coconut_match_check_5:  #255 (line in Coconut source)
                    eps = _coconut_match_set_name_eps  #255 (line in Coconut source)
                    poly = _coconut_match_set_name_poly  #255 (line in Coconut source)
                    a = _coconut_match_set_name_a  #255 (line in Coconut source)
                    b = _coconut_match_set_name_b  #255 (line in Coconut source)

                    mid = (a + b) / 2  #256 (line in Coconut source)
                    same = (_value(poly, a) < 0) == (_value(poly, mid) < 0)  #257 (line in Coconut source)
                    if same:  #258 (line in Coconut source)
                        try:  #258 (line in Coconut source)
                            _coconut_tre_check_0 = _bisected is _coconut_recursive_func_1  #258 (line in Coconut source)
                        except _coconut.NameError:  #258 (line in Coconut source)
                            _coconut_tre_check_0 = False  #258 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #258 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (eps, poly, mid, b,), {}  #258 (line in Coconut source)
                            continue  #258 (line in Coconut source)
                        else:  #258 (line in Coconut source)
                            return _coconut_tail_call_of(_bisected)(eps, poly, mid, b)  #258 (line in Coconut source)
                    try:  #258 (line in Coconut source)
                        _coconut_tre_check_0 = _bisected is _coconut_recursive_func_1  #258 (line in Coconut source)
                    except _coconut.NameError:  #258 (line in Coconut source)
                        _coconut_tre_check_0 = False  #258 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #258 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (eps, poly, a, mid,), {}  #258 (line in Coconut source)
                        continue  #258 (line in Coconut source)
                    else:  #258 (line in Coconut source)
                        return _coconut_tail_call_of(_bisected)(eps, poly, a, mid)  #258 (line in Coconut source)




            if _coconut_match_check_5 is False:  #252 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _bisected', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)
            return None  #252 (line in Coconut source)

    _coconut_recursive_func_1 = _bisected  #252 (line in Coconut source)



@_coconut_tco  #261 (line in Coconut source)
def closestPoint(segment: FixedSegment, p: Point) -> T.List[Point]:  #261 (line in Coconut source)
    """
    closestPoint :: FixedSegment V2 n -> P2 n -> [P2 n]
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(closestPoint_)(_eps, segment, p)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestPoint)  #261 (line in Coconut source)


def closestPoint_(eps: float, segment: FixedSegment, p: Point) -> T.List[Point]:  #268 (line in Coconut source)
    """
    closestPoint' :: n -> FixedSegment V2 n -> P2 n -> [P2 n]
    """  #271 (line in Coconut source)
    return (list)(map(segment.__atParam__, closestParam_(eps, segment, p)))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestPoint_)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def closestDistance(segment: FixedSegment, p: Point) -> T.List[float]:  #275 (line in Coconut source)
    """
    closestDistance :: FixedSegment V2 n -> P2 n -> [n]
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(closestDistance_)(_eps, segment, p)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestDistance)  #275 (line in Coconut source)


def closestDistance_(eps: float, segment: FixedSegment, p: Point) -> T.List[float]:  #282 (line in Coconut source)
    """
    closestDistance' :: n -> FixedSegment V2 n -> P2 n -> [n]
    """  #285 (line in Coconut source)
    return (list)(_coconut.map(_coconut_partial(_apart, p), closestPoint_(eps, segment, p)))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestDistance_)  #282 (line in Coconut source)


__all__ = [  #289 (line in Coconut source)
    "intersectPointsS",  #290 (line in Coconut source)
    "intersectPointsS_",  #291 (line in Coconut source)
    "segmentSegment",  #292 (line in Coconut source)
    "lineSegment",  #293 (line in Coconut source)
    "closestParam",  #294 (line in Coconut source)
    "closestParam_",  #295 (line in Coconut source)
    "closestPoint",  #296 (line in Coconut source)
    "closestPoint_",  #297 (line in Coconut source)
    "closestDistance",  #298 (line in Coconut source)
    "closestDistance_"]  #299 (line in Coconut source)
