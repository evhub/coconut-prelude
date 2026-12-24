#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x54617c3d

# Compiled with Coconut version 3.4.0-post_dev38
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
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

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
            _coconut_case_p0_0 = _coconut.fields_of(FLinear)(s1)[0]  #46 (line in Coconut source)
            _coconut_case_p1_0 = _coconut.fields_of(FLinear)(s1)[1]  #46 (line in Coconut source)
            return [  #47 (line in Coconut source)
                (t, u, p)  #48 (line in Coconut source)
                for t, u, p in lineSegment(eps, at(_coconut_case_p1_0.unP - _coconut_case_p0_0.unP, _coconut_case_p0_0), s2)  #49 (line in Coconut source)
                if _in_range(t)]  #50 (line in Coconut source)
        if _coconut.isinstance(s2, FLinear):  #52 (line in Coconut source)
            _coconut_case_p0_1 = _coconut.fields_of(FLinear)(s2)[0]  #52 (line in Coconut source)
            _coconut_case_p1_1 = _coconut.fields_of(FLinear)(s2)[1]  #52 (line in Coconut source)
            return [  #53 (line in Coconut source)
                (t, u, p)  #54 (line in Coconut source)
                for u, t, p in lineSegment(eps, at(_coconut_case_p1_1.unP - _coconut_case_p0_1.unP, _coconut_case_p0_1), s1)  #55 (line in Coconut source)
                if _in_range(u)]  #56 (line in Coconut source)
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
                if _coconut.isinstance(_coconut_match_temp_0, FLinear):  #46 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #46 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_temp_1  #46 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #46 (line in Coconut source)
                        _coconut_match_set_name_p0 = _coconut_match_temp_2[0]  #46 (line in Coconut source)
                        _coconut_match_set_name_p1 = _coconut_match_temp_2[1]  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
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
                if _coconut.isinstance(_coconut_match_temp_3, FLinear):  #52 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_p0 = _coconut_match_temp_4[0]  #52 (line in Coconut source)
                        _coconut_match_set_name_p1 = _coconut_match_temp_4[1]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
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



        if _coconut_match_check_0 is False:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def segmentSegment:', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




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
            _coconut_case_item_0 = _coconut.fields_of(FCubic)(segment)[0]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, P)  #87 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(FCubic)(segment)[1]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, P)  #87 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(FCubic)(segment)[2]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, P)  #87 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(FCubic)(segment)[3]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, P)  #87 (line in Coconut source)
            a = _coconut.fields_of(P)(_coconut_case_item_0)[0]  #87 (line in Coconut source)
            b = _coconut.fields_of(P)(_coconut_case_item_1)[0]  #87 (line in Coconut source)
            c = _coconut.fields_of(P)(_coconut_case_item_2)[0]  #87 (line in Coconut source)
            d = _coconut.fields_of(P)(_coconut_case_item_3)[0]  #87 (line in Coconut source)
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
                if _coconut.isinstance(_coconut_match_temp_8, FCubic):  #87 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #87 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #87 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_9[1]  #87 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_9[2]  #87 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_9[3]  #87 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_10, P)) and (_coconut.isinstance(_coconut_match_temp_11, P)) and (_coconut.isinstance(_coconut_match_temp_12, P)) and (_coconut.isinstance(_coconut_match_temp_13, P)):  #87 (line in Coconut source)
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



        if _coconut_match_check_1 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flat:', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




def _guesses(  #98 (line in Coconut source)
    s1: FixedSegment, s2: FixedSegment, range1: (_coconut.typing.Tuple[float, float]), range2: (_coconut.typing.Tuple[float, float])  #99 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[float, float])]:  #100 (line in Coconut source)
    """Places on two segments where pieces of them that are about straight might cross."""  #101 (line in Coconut source)
    left1, right1, bottom1, top1 = _box(s1)  #102 (line in Coconut source)
    left2, right2, bottom2, top2 = _box(s2)  #103 (line in Coconut source)
    if left1 > right2 or left2 > right1 or bottom1 > top2 or bottom2 > top1:  #104 (line in Coconut source)
        return []  #105 (line in Coconut source)
    mid1, mid2 = sum(range1) / 2, sum(range2) / 2  #106 (line in Coconut source)
    if not _flat(s1):  #107 (line in Coconut source)
        before, after = s1.__splitAtParam__(0.5)  #108 (line in Coconut source)
        return _guesses(before, s2, (range1[0], mid1), range2) + _guesses(  #109 (line in Coconut source)
            after, s2, (mid1, range1[1]), range2)  #110 (line in Coconut source)
    if not _flat(s2):  #112 (line in Coconut source)
        before2, after2 = s2.__splitAtParam__(0.5)  #113 (line in Coconut source)
        return _guesses(s1, before2, range1, (range2[0], mid2)) + _guesses(  #114 (line in Coconut source)
            s1, after2, range1, (mid2, range2[1]))  #115 (line in Coconut source)
    return [(mid1, mid2),]  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_guesses)  #98 (line in Coconut source)


def _refined(  #120 (line in Coconut source)
    eps: float, s1: FixedSegment, s2: FixedSegment, guess: (_coconut.typing.Tuple[float, float])) -> _coconut.typing.Optional[((_coconut.typing.Tuple[float, float, Point]))]:  #121 (line in Coconut source)
    """Where two segments cross, found by Newton's method from a guess, if they do near there."""  #123 (line in Coconut source)
    _coconut_where_t_0, _coconut_where_u_0 = _newton(eps, s1, s2, guess, 40)  #127 (line in Coconut source)
    _coconut_where_p_0 = s1.__atParam__(_coconut_where_t_0)  #128 (line in Coconut source)


    return (  #124 (line in Coconut source)
        (_coconut_where_t_0, _coconut_where_u_0, _coconut_where_p_0) if _apart(_coconut_where_p_0, s2.__atParam__(_coconut_where_u_0)) <= eps and _in_range(_coconut_where_t_0) and _in_range(_coconut_where_u_0) else None)  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refined)  #120 (line in Coconut source)


if TYPE_CHECKING:  #131 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    def _newton(eps: float, s1: FixedSegment, s2: FixedSegment, guess: (_coconut.typing.Tuple[float, float]), tries: int) -> (_coconut.typing.Tuple[float, float]):  #131 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #131 (line in Coconut source)
            if _coconut.isinstance(guess, _coconut.tuple) and _coconut.len(guess) == 2:  #131 (line in Coconut source)
                pass  #131 (line in Coconut source)
            else:  #131 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(guess, guess if not _coconut.isinstance(guess, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #131 (line in Coconut source)
        if tries == 0:  #133 (line in Coconut source)
            return guess  #133 (line in Coconut source)
        if _coconut.isinstance(guess, _coconut.abc.Sequence) and _coconut.len(guess) == 2:  #134 (line in Coconut source)
            t = guess[0]  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
            u = guess[1]  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
            off = s2.__atParam__(u).unP - s1.__atParam__(t).unP  #135 (line in Coconut source)
            along1, along2 = s1.__tangentAtParam__(t), s2.__tangentAtParam__(u)  #136 (line in Coconut source)
            det = cross2(along1, along2)  #137 (line in Coconut source)
            if det == 0 or max(abs(off.x), abs(off.y)) <= eps / 100:  #138 (line in Coconut source)
                return (t, u)  #139 (line in Coconut source)
            closer = (t + cross2(off, along2) / det, u + cross2(off, along1) / det)  #140 (line in Coconut source)
            return (  #141 (line in Coconut source)
                _newton(eps, s1, s2, closer, tries - 1)  #142 (line in Coconut source)
                if all((-1 < x < 2 for x in closer))  #143 (line in Coconut source)
                else (t, u))  #144 (line in Coconut source)


        raise _coconut.NotImplementedError  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    @_coconut_tco  #131 (line in Coconut source)
    @_coconut_match_params('0 eps, s1, s2, guess, tries', {"eps": 'float', "s1": 'FixedSegment', "s2": 'FixedSegment', "guess": '(_coconut.typing.Tuple[float, float])', "tries": 'int', "return": '(_coconut.typing.Tuple[float, float])'})  #132 (line in Coconut source)
    def _newton(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #131 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #131 (line in Coconut source)
        while True:  #131 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #131 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #131 (line in Coconut source)
            if not _coconut_match_check_2:  #133 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 3) != ("guess" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("tries" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("guess")  #133 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("tries")  #133 (line in Coconut source)
                    _coconut_match_set_name_guess = _coconut_match_temp_18  #133 (line in Coconut source)
                    _coconut_match_set_name_tries = _coconut_match_temp_19  #133 (line in Coconut source)
                    if not _coconut_match_kwargs:  #133 (line in Coconut source)
                        _coconut_match_check_2 = True  #133 (line in Coconut source)
                if _coconut_match_check_2:  #133 (line in Coconut source)
                    guess = _coconut_match_set_name_guess  #133 (line in Coconut source)
                    tries = _coconut_match_set_name_tries  #133 (line in Coconut source)
                    if tries == 0:  #133 (line in Coconut source)

                        return guess  #133 (line in Coconut source)
                    else:  #133 (line in Coconut source)
                        _coconut_match_check_2 = False  #133 (line in Coconut source)

            if not _coconut_match_check_2:  #134 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #134 (line in Coconut source)
                if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("eps" not in _coconut_match_kwargs) and ("s1" not in _coconut_match_kwargs) and ("s2" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("tries" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                    _coconut_match_set_name_eps = _coconut_match_args[0]  #134 (line in Coconut source)
                    _coconut_match_set_name_s1 = _coconut_match_args[1]  #134 (line in Coconut source)
                    _coconut_match_set_name_s2 = _coconut_match_args[2]  #134 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[3]  #134 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("tries")  #134 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #134 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_20[0]  #134 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_20[1]  #134 (line in Coconut source)
                        _coconut_match_set_name_tries = _coconut_match_temp_21  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_2 = True  #134 (line in Coconut source)
                if _coconut_match_check_2:  #134 (line in Coconut source)
                    eps = _coconut_match_set_name_eps  #134 (line in Coconut source)
                    s1 = _coconut_match_set_name_s1  #134 (line in Coconut source)
                    s2 = _coconut_match_set_name_s2  #134 (line in Coconut source)
                    t = _coconut_match_set_name_t  #134 (line in Coconut source)
                    u = _coconut_match_set_name_u  #134 (line in Coconut source)
                    tries = _coconut_match_set_name_tries  #134 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #134 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _newton:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)

                    off = s2.__atParam__(u).unP - s1.__atParam__(t).unP  #135 (line in Coconut source)
                    along1, along2 = s1.__tangentAtParam__(t), s2.__tangentAtParam__(u)  #136 (line in Coconut source)
                    det = cross2(along1, along2)  #137 (line in Coconut source)
                    if det == 0 or max(abs(off.x), abs(off.y)) <= eps / 100:  #138 (line in Coconut source)
                        return (t, u)  #139 (line in Coconut source)
                    closer = (t + cross2(off, along2) / det, u + cross2(off, along1) / det)  #140 (line in Coconut source)
                    if all((-1 < x < 2 for x in closer)):  #143 (line in Coconut source)
                        try:  #142 (line in Coconut source)
                            _coconut_tre_check_0 = _newton is _coconut_recursive_func_0  #142 (line in Coconut source)
                        except _coconut.NameError:  #142 (line in Coconut source)
                            _coconut_tre_check_0 = False  #142 (line in Coconut source)
                        if _coconut_tre_check_0:  #142 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(eps, s1, s2, closer, tries - 1)  #141 (line in Coconut source)
                            continue  #141 (line in Coconut source)
                        else:  #142 (line in Coconut source)
                            return _coconut_tail_call_of(_newton)(eps, s1, s2, closer, tries - 1)  #142 (line in Coconut source)
                    return (t, u)  #144 (line in Coconut source)



            if _coconut_match_check_2 is False:  #131 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _newton:', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
            return None  #131 (line in Coconut source)

    _coconut_recursive_func_0 = _newton  #131 (line in Coconut source)



if TYPE_CHECKING:  #148 (line in Coconut source)
    def lineSegment(eps: float, line: Located[Vector], segment: FixedSegment) -> T.List[(_coconut.typing.Tuple[float, float, Point])]:  #148 (line in Coconut source)
        """
    lineSegment :: n -> Located (V2 n) -> FixedSegment V2 n -> [(n, n, P2 n)]
    -- where a line crosses a segment: how many times its vector that is
    --  along the line, where it is on the segment, and the point
    """  #148 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #148 (line in Coconut source)
            if _coconut.isinstance(line, _coconut.unhandled_data_type(Located, 2)[0] or Located):  #148 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Located)(line)[0]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(P, 1)[0] or P):  #148 (line in Coconut source)
                    pass  #148 (line in Coconut source)
                else:  #148 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #148 (line in Coconut source)
            else:  #148 (line in Coconut source)
                _coconut.match_must_be_total(line)  #148 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Located, 'Located', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        if _coconut.isinstance(line, Located) and _coconut.isinstance(segment, FLinear) and _coconut.bool():  #155 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(Located)(line)[0]  #155 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, P)  #155 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(FLinear)(segment)[0]  #155 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, P)  #155 (line in Coconut source)
            _coconut_case_item_6 = _coconut.fields_of(FLinear)(segment)[1]  #155 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, P)  #155 (line in Coconut source)
            _coconut_case_p_0 = _coconut.fields_of(P)(_coconut_case_item_4)[0]  #155 (line in Coconut source)
            _coconut_case_v_0 = _coconut.fields_of(Located)(line)[1]  #155 (line in Coconut source)
            q0 = _coconut.fields_of(P)(_coconut_case_item_5)[0]  #155 (line in Coconut source)
            q1 = _coconut.fields_of(P)(_coconut_case_item_6)[0]  #155 (line in Coconut source)
            _coconut_case_segment_0 = segment  #155 (line in Coconut source)
            w, off = q1 - q0, q0 - _coconut_case_p_0  #156 (line in Coconut source)
            det = cross2(_coconut_case_v_0, w)  #157 (line in Coconut source)
            if det == 0:  #158 (line in Coconut source)
                return []  #159 (line in Coconut source)
            t, _coconut_case_u_0 = cross2(off, w) / det, cross2(off, _coconut_case_v_0) / det  #160 (line in Coconut source)
            return [(t, _coconut_case_u_0, _coconut_case_segment_0.__atParam__(_coconut_case_u_0)),] if _in_range(_coconut_case_u_0) else []  #161 (line in Coconut source)
        if _coconut.isinstance(line, Located) and _coconut.bool():  #162 (line in Coconut source)
            _coconut_case_item_7 = _coconut.fields_of(Located)(line)[0]  #162 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, P)  #162 (line in Coconut source)
            _coconut_case_p_1 = _coconut.fields_of(P)(_coconut_case_item_7)[0]  #162 (line in Coconut source)
            _coconut_case_v_1 = _coconut.fields_of(Located)(line)[1]  #162 (line in Coconut source)
            across = [cross2(_coconut_case_v_1, q.unP - _coconut_case_p_1) for q in segment]  #163 (line in Coconut source)
            a, b, c, d = across  #164 (line in Coconut source)
            square = _coconut_case_v_1.x * _coconut_case_v_1.x + _coconut_case_v_1.y * _coconut_case_v_1.y  #165 (line in Coconut source)
            places = [  #166 (line in Coconut source)
                u  #167 (line in Coconut source)
                for u in cubForm(  #168 (line in Coconut source)
                    d - 3 * c + 3 * b - a, 3 * a - 6 * b + 3 * c, 3 * (b - a), a)  #169 (line in Coconut source)
                if _in_range(u)]  #171 (line in Coconut source)
            return [  #173 (line in Coconut source)
                (((q.unP.x - _coconut_case_p_1.x) * _coconut_case_v_1.x + (q.unP.y - _coconut_case_p_1.y) * _coconut_case_v_1.y) / square, u, q)  #174 (line in Coconut source)
                for u, q in ((u, segment.__atParam__(u)) for u in places)]  #175 (line in Coconut source)


# the closest points:


        raise _coconut.NotImplementedError  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    @_coconut_match_params('2 eps, line, segment', {"eps": 'float', "line": 'Located[Vector]', "segment": 'FixedSegment', "return": 'T.List[(_coconut.typing.Tuple[float, float, Point])]'})  #148 (line in Coconut source)
    def lineSegment(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """
    lineSegment :: n -> Located (V2 n) -> FixedSegment V2 n -> [(n, n, P2 n)]
    -- where a line crosses a segment: how many times its vector that is
    --  along the line, where it is on the segment, and the point
    """  #148 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #148 (line in Coconut source)
        if not _coconut_match_check_3:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("segment" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #155 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("segment")  #155 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_22, Located)) and (_coconut.isinstance(_coconut_match_temp_23, FLinear)):  #155 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, Located, 'Located', 2)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    _coconut_match_set_name_segment = _coconut_match_temp_23  #155 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None):  #155 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_24[0]  #155 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_24[1]  #155 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_25[0]  #155 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_25[1]  #155 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_26, P)) and (_coconut.isinstance(_coconut_match_temp_27, P)) and (_coconut.isinstance(_coconut_match_temp_28, P)):  #155 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_26, P, 'P', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_27, P, 'P', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_28, P, 'P', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                            if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None) and (_coconut_match_temp_31 is not None):  #155 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_29[0]  #155 (line in Coconut source)
                                _coconut_match_set_name_q0 = _coconut_match_temp_30[0]  #155 (line in Coconut source)
                                _coconut_match_set_name_q1 = _coconut_match_temp_31[0]  #155 (line in Coconut source)
                                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                    _coconut_match_check_3 = True  #155 (line in Coconut source)
            if _coconut_match_check_3:  #155 (line in Coconut source)
                p = _coconut_match_set_name_p  #155 (line in Coconut source)
                v = _coconut_match_set_name_v  #155 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #155 (line in Coconut source)
                q0 = _coconut_match_set_name_q0  #155 (line in Coconut source)
                q1 = _coconut_match_set_name_q1  #155 (line in Coconut source)

                w, off = q1 - q0, q0 - p  #156 (line in Coconut source)
                det = cross2(v, w)  #157 (line in Coconut source)
                if det == 0:  #158 (line in Coconut source)
                    return []  #159 (line in Coconut source)
                t, u = cross2(off, w) / det, cross2(off, v) / det  #160 (line in Coconut source)
                return [(t, u, segment.__atParam__(u)),] if _in_range(u) else []  #161 (line in Coconut source)

        if not _coconut_match_check_3:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("segment" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #162 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("segment")  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Located):  #162 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, Located, 'Located', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    _coconut_match_set_name_segment = _coconut_match_temp_33  #162 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #162 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[0]  #162 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_34[1]  #162 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_35, P):  #162 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, P, 'P', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                            if _coconut_match_temp_36 is not None:  #162 (line in Coconut source)
                                _coconut_match_set_name_p = _coconut_match_temp_36[0]  #162 (line in Coconut source)
                                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                                    _coconut_match_check_3 = True  #162 (line in Coconut source)
            if _coconut_match_check_3:  #162 (line in Coconut source)
                p = _coconut_match_set_name_p  #162 (line in Coconut source)
                v = _coconut_match_set_name_v  #162 (line in Coconut source)
                segment = _coconut_match_set_name_segment  #162 (line in Coconut source)

                across = [cross2(v, q.unP - p) for q in segment]  #163 (line in Coconut source)
                a, b, c, d = across  #164 (line in Coconut source)
                square = v.x * v.x + v.y * v.y  #165 (line in Coconut source)
                places = [  #166 (line in Coconut source)
                    u  #167 (line in Coconut source)
                    for u in cubForm(  #168 (line in Coconut source)
                        d - 3 * c + 3 * b - a, 3 * a - 6 * b + 3 * c, 3 * (b - a), a)  #169 (line in Coconut source)
                    if _in_range(u)]  #171 (line in Coconut source)
                return [(((q.unP.x - p.x) * v.x + (q.unP.y - p.y) * v.y) / square, u, q)  #174 (line in Coconut source)
                    for u, q in ((u, segment.__atParam__(u)) for u in places)]  #175 (line in Coconut source)






        if _coconut_match_check_3 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lineSegment:', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




@_coconut_tco  #182 (line in Coconut source)
def closestParam(segment: FixedSegment, p: Point) -> T.List[float]:  #182 (line in Coconut source)
    """
    closestParam :: FixedSegment V2 n -> P2 n -> [n]
    -- the places on a segment, other than the ends of a curve, that are
    --  closer to p than those next to them, or further away
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(closestParam_)(_eps, segment, p)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestParam)  #182 (line in Coconut source)


if TYPE_CHECKING:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def closestParam_(eps: float, segment: FixedSegment, p: Point) -> T.List[float]:  #191 (line in Coconut source)
        """
    closestParam' :: n -> FixedSegment V2 n -> P2 n -> [n]
    """  #191 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #191 (line in Coconut source)
            if _coconut.isinstance(segment, _coconut.unhandled_data_type(FLinear, 2)[0] or FLinear) and _coconut.isinstance(segment, _coconut.unhandled_data_type(FCubic, 4)[0] or FCubic):  #191 (line in Coconut source)
                pass  #191 (line in Coconut source)
            elif _coconut.isinstance(segment, _coconut.unhandled_data_type(FLinear, 2)[0] or FLinear):  #191 (line in Coconut source)
                _coconut.match_unhandled(segment)  #191 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.fields_of(FLinear)(segment)[0]  #191 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.fields_of(FLinear)(segment)[1]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.unhandled_data_type(P, 1)[0] or P):  #191 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.unhandled_data_type(P, 1)[0] or P):  #191 (line in Coconut source)
                        if _coconut.isinstance(p, _coconut.unhandled_data_type(P, 1)[0] or P):  #191 (line in Coconut source)
                            pass  #191 (line in Coconut source)
                        else:  #191 (line in Coconut source)
                            _coconut.match_must_be_total(p)  #191 (line in Coconut source)
                    else:  #191 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #191 (line in Coconut source)
                else:  #191 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #191 (line in Coconut source)
            elif _coconut.isinstance(segment, _coconut.unhandled_data_type(FCubic, 4)[0] or FCubic):  #191 (line in Coconut source)
                _coconut.match_unhandled(segment)  #191 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.fields_of(FCubic)(segment)[0]  #191 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = _coconut.fields_of(FCubic)(segment)[1]  #191 (line in Coconut source)
                _coconut_exhaustiveness_field_5 = _coconut.fields_of(FCubic)(segment)[2]  #191 (line in Coconut source)
                _coconut_exhaustiveness_field_6 = _coconut.fields_of(FCubic)(segment)[3]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, _coconut.unhandled_data_type(P, 1)[0] or P):  #191 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_4, _coconut.unhandled_data_type(P, 1)[0] or P):  #191 (line in Coconut source)
                        if _coconut.isinstance(_coconut_exhaustiveness_field_5, _coconut.unhandled_data_type(P, 1)[0] or P):  #191 (line in Coconut source)
                            if _coconut.isinstance(_coconut_exhaustiveness_field_6, _coconut.unhandled_data_type(P, 1)[0] or P):  #191 (line in Coconut source)
                                if _coconut.isinstance(p, _coconut.unhandled_data_type(P, 1)[0] or P):  #191 (line in Coconut source)
                                    pass  #191 (line in Coconut source)
                                else:  #191 (line in Coconut source)
                                    _coconut.match_must_be_total(p)  #191 (line in Coconut source)
                            else:  #191 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_exhaustiveness_field_6)  #191 (line in Coconut source)
                        else:  #191 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #191 (line in Coconut source)
                    else:  #191 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #191 (line in Coconut source)
                else:  #191 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #191 (line in Coconut source)
            else:  #191 (line in Coconut source)
                _coconut.match_must_be_total(segment)  #191 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, P, 'P', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        if _coconut.isinstance(segment, FLinear) and _coconut.isinstance(p, P) and _coconut.bool():  #196 (line in Coconut source)
            _coconut_case_item_8 = _coconut.fields_of(FLinear)(segment)[0]  #196 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, P)  #196 (line in Coconut source)
            _coconut_case_item_9 = _coconut.fields_of(FLinear)(segment)[1]  #196 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, P)  #196 (line in Coconut source)
            _coconut_case_a_0 = _coconut.fields_of(P)(_coconut_case_item_8)[0]  #196 (line in Coconut source)
            _coconut_case_b_0 = _coconut.fields_of(P)(_coconut_case_item_9)[0]  #196 (line in Coconut source)
            _coconut_case_p_2 = _coconut.fields_of(P)(p)[0]  #196 (line in Coconut source)
            v, w = _coconut_case_b_0 - _coconut_case_a_0, _coconut_case_p_2 - _coconut_case_a_0  #197 (line in Coconut source)
            return [max(0, min(1, (v.x * w.x + v.y * w.y) / (v.x * v.x + v.y * v.y))),]  #198 (line in Coconut source)
        if _coconut.isinstance(segment, FCubic) and _coconut.isinstance(p, P) and _coconut.bool():  #199 (line in Coconut source)
            _coconut_case_item_10 = _coconut.fields_of(FCubic)(segment)[0]  #199 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, P)  #199 (line in Coconut source)
            _coconut_case_item_11 = _coconut.fields_of(FCubic)(segment)[1]  #199 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, P)  #199 (line in Coconut source)
            _coconut_case_item_12 = _coconut.fields_of(FCubic)(segment)[2]  #199 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, P)  #199 (line in Coconut source)
            _coconut_case_item_13 = _coconut.fields_of(FCubic)(segment)[3]  #199 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, P)  #199 (line in Coconut source)
            p0 = _coconut.fields_of(P)(_coconut_case_item_10)[0]  #199 (line in Coconut source)
            p1 = _coconut.fields_of(P)(_coconut_case_item_11)[0]  #199 (line in Coconut source)
            p2 = _coconut.fields_of(P)(_coconut_case_item_12)[0]  #199 (line in Coconut source)
            p3 = _coconut.fields_of(P)(_coconut_case_item_13)[0]  #199 (line in Coconut source)
            _coconut_case_p_3 = _coconut.fields_of(P)(p)[0]  #199 (line in Coconut source)
            curves = [  #201 (line in Coconut source)
                [a - o, 3 * (b - a), 3 * a - 6 * b + 3 * c, d - 3 * c + 3 * b - a]  #202 (line in Coconut source)
                for a, b, c, d, o in zip(p0, p1, p2, p3, _coconut_case_p_3)]  #203 (line in Coconut source)
            products = [_times(curve, _derivative(curve)) for curve in curves]  #205 (line in Coconut source)
            return _roots(eps, [x + y for x, y in zip(*products)], 0, 1)  #206 (line in Coconut source)


        raise _coconut.NotImplementedError  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('3 eps, segment, p', {"eps": 'float', "segment": 'FixedSegment', "p": 'Point', "return": 'T.List[float]'})  #194 (line in Coconut source)
    def closestParam_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)
        """
    closestParam' :: n -> FixedSegment V2 n -> P2 n -> [n]
    """  #191 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        if not _coconut_match_check_4:  #196 (line in Coconut source)
            if _coconut_match_args_len == 3:  #196 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #196 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2]  #196 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_37, FLinear)) and (_coconut.isinstance(_coconut_match_temp_38, P)):  #196 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, FLinear, 'FLinear', 2)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, P, 'P', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                    if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #196 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_temp_39[0]  #196 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_39[1]  #196 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_40[0]  #196 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_41, P)) and (_coconut.isinstance(_coconut_match_temp_42, P)):  #196 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, P, 'P', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_42, P, 'P', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                            if (_coconut_match_temp_43 is not None) and (_coconut_match_temp_44 is not None):  #196 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_43[0]  #196 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_44[0]  #196 (line in Coconut source)
                                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                                    _coconut_match_check_4 = True  #196 (line in Coconut source)
            if _coconut_match_check_4:  #196 (line in Coconut source)
                a = _coconut_match_set_name_a  #196 (line in Coconut source)
                b = _coconut_match_set_name_b  #196 (line in Coconut source)
                p = _coconut_match_set_name_p  #196 (line in Coconut source)

                v, w = b - a, p - a  #197 (line in Coconut source)
                return [max(0, min(1, (v.x * w.x + v.y * w.y) / (v.x * v.x + v.y * v.y))),]  #198 (line in Coconut source)

        if not _coconut_match_check_4:  #199 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("eps" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                _coconut_match_set_name_eps = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #199 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[2]  #199 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_45, FCubic)) and (_coconut.isinstance(_coconut_match_temp_46, P)):  #199 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_45, FCubic, 'FCubic', 4)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_46, P, 'P', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    if (_coconut_match_temp_47 is not None) and (_coconut_match_temp_48 is not None):  #199 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_47[0]  #199 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_47[1]  #199 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_temp_47[2]  #199 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_47[3]  #199 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_48[0]  #199 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_49, P)) and (_coconut.isinstance(_coconut_match_temp_50, P)) and (_coconut.isinstance(_coconut_match_temp_51, P)) and (_coconut.isinstance(_coconut_match_temp_52, P)):  #199 (line in Coconut source)
                            _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_49, P, 'P', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_50, P, 'P', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_51, P, 'P', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_52, P, 'P', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                            if (_coconut_match_temp_53 is not None) and (_coconut_match_temp_54 is not None) and (_coconut_match_temp_55 is not None) and (_coconut_match_temp_56 is not None):  #199 (line in Coconut source)
                                _coconut_match_set_name_p0 = _coconut_match_temp_53[0]  #199 (line in Coconut source)
                                _coconut_match_set_name_p1 = _coconut_match_temp_54[0]  #199 (line in Coconut source)
                                _coconut_match_set_name_p2 = _coconut_match_temp_55[0]  #199 (line in Coconut source)
                                _coconut_match_set_name_p3 = _coconut_match_temp_56[0]  #199 (line in Coconut source)
                                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                                    _coconut_match_check_4 = True  #199 (line in Coconut source)
            if _coconut_match_check_4:  #199 (line in Coconut source)
                eps = _coconut_match_set_name_eps  #199 (line in Coconut source)
                p0 = _coconut_match_set_name_p0  #199 (line in Coconut source)
                p1 = _coconut_match_set_name_p1  #199 (line in Coconut source)
                p2 = _coconut_match_set_name_p2  #199 (line in Coconut source)
                p3 = _coconut_match_set_name_p3  #199 (line in Coconut source)
                p = _coconut_match_set_name_p  #199 (line in Coconut source)
# the derivative of the square of the distance, whose coefficients start with the constant
                curves = [  #201 (line in Coconut source)
                    [a - o, 3 * (b - a), 3 * a - 6 * b + 3 * c, d - 3 * c + 3 * b - a]  #202 (line in Coconut source)
                    for a, b, c, d, o in zip(p0, p1, p2, p3, p)]  #203 (line in Coconut source)
                products = [_times(curve, _derivative(curve)) for curve in curves]  #205 (line in Coconut source)
                return _coconut_tail_call_of(_roots)(eps, [x + y for x, y in zip(*products)], 0, 1)  #206 (line in Coconut source)



        if _coconut_match_check_4 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def closestParam_:', _coconut_match_args, _coconut_match_kwargs)  #191 (line in Coconut source)




def _derivative(poly: _coconut.typing.Sequence[float]) -> T.List[float]:  #209 (line in Coconut source)
    return [i * a for i, a in enumerate(poly)][1:]  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derivative)  #209 (line in Coconut source)


def _times(xs: _coconut.typing.Sequence[float], ys: _coconut.typing.Sequence[float]) -> T.List[float]:  #212 (line in Coconut source)
    return [sum((xs[i] * ys[k - i] for i in range(len(xs)) if 0 <= k - i < len(ys)))  #213 (line in Coconut source)
        for k in range(len(xs) + len(ys) - 1)]  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times)  #212 (line in Coconut source)


def _value(poly: _coconut.typing.Sequence[float], x: float) -> float:  #218 (line in Coconut source)
    return reduce(  #218 (line in Coconut source)
        lambda total, a: total * x + a, reversed(poly), 0)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #218 (line in Coconut source)


def _roots(eps: float, poly: _coconut.typing.Sequence[float], lo: float, hi: float) -> T.List[float]:  #223 (line in Coconut source)
    """The roots of a polynomial that are between two numbers, and between those of its derivative."""  #224 (line in Coconut source)
    if len(poly) < 2:  #225 (line in Coconut source)
        return []  #226 (line in Coconut source)
    turns = [lo, *_roots(eps, _derivative(poly), lo, hi), hi]  #227 (line in Coconut source)
    return [  #228 (line in Coconut source)
        _bisected(eps, poly, a, b) for a, b in windowsof(2, turns)  #229 (line in Coconut source)
        if (_value(poly, a) < 0) != (_value(poly, b) < 0)]  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_roots)  #223 (line in Coconut source)


if TYPE_CHECKING:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    def _bisected(eps: float, poly: _coconut.typing.Sequence[float], a: float, b: float) -> float:  #234 (line in Coconut source)

        if b - a < eps:  #236 (line in Coconut source)
            return (a + b) / 2  #236 (line in Coconut source)
        mid = (a + b) / 2  #238 (line in Coconut source)
        same = (_value(poly, a) < 0) == (_value(poly, mid) < 0)  #239 (line in Coconut source)
        return _bisected(eps, poly, mid, b) if same else _bisected(eps, poly, a, mid)  #240 (line in Coconut source)


else:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    @_coconut_match_params('0 eps, poly, a, b', {"eps": 'float', "poly": '_coconut.typing.Sequence[float]', "a": 'float', "b": 'float', "return": 'float'})  #235 (line in Coconut source)
    def _bisected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #234 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #234 (line in Coconut source)
        while True:  #234 (line in Coconut source)
            _coconut_match_check_5 = False  # type: _coconut.bool  #234 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #234 (line in Coconut source)
            if not _coconut_match_check_5:  #236 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 4) and ("eps" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                    _coconut_match_set_name_eps = _coconut_match_args[0]  #236 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("a")  #236 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #236 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_57  #236 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_58  #236 (line in Coconut source)
                    if not _coconut_match_kwargs:  #236 (line in Coconut source)
                        _coconut_match_check_5 = True  #236 (line in Coconut source)
                if _coconut_match_check_5:  #236 (line in Coconut source)
                    eps = _coconut_match_set_name_eps  #236 (line in Coconut source)
                    a = _coconut_match_set_name_a  #236 (line in Coconut source)
                    b = _coconut_match_set_name_b  #236 (line in Coconut source)
                    if b - a < eps:  #236 (line in Coconut source)

                        return (a + b) / 2  #236 (line in Coconut source)
                    else:  #236 (line in Coconut source)
                        _coconut_match_check_5 = False  #236 (line in Coconut source)

            if not _coconut_match_check_5:  #237 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #237 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("eps" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("poly" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("b" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("eps")  #237 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("poly")  #237 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("a")  #237 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("b")  #237 (line in Coconut source)
                    _coconut_match_set_name_eps = _coconut_match_temp_59  #237 (line in Coconut source)
                    _coconut_match_set_name_poly = _coconut_match_temp_60  #237 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_61  #237 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_62  #237 (line in Coconut source)
                    if not _coconut_match_kwargs:  #237 (line in Coconut source)
                        _coconut_match_check_5 = True  #237 (line in Coconut source)
                if _coconut_match_check_5:  #237 (line in Coconut source)
                    eps = _coconut_match_set_name_eps  #237 (line in Coconut source)
                    poly = _coconut_match_set_name_poly  #237 (line in Coconut source)
                    a = _coconut_match_set_name_a  #237 (line in Coconut source)
                    b = _coconut_match_set_name_b  #237 (line in Coconut source)

                    mid = (a + b) / 2  #238 (line in Coconut source)
                    same = (_value(poly, a) < 0) == (_value(poly, mid) < 0)  #239 (line in Coconut source)
                    if same:  #240 (line in Coconut source)
                        try:  #240 (line in Coconut source)
                            _coconut_tre_check_0 = _bisected is _coconut_recursive_func_1  #240 (line in Coconut source)
                        except _coconut.NameError:  #240 (line in Coconut source)
                            _coconut_tre_check_0 = False  #240 (line in Coconut source)
                        if _coconut_tre_check_0:  #240 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(eps, poly, mid, b)  #240 (line in Coconut source)
                            continue  #240 (line in Coconut source)
                        else:  #240 (line in Coconut source)
                            return _coconut_tail_call_of(_bisected)(eps, poly, mid, b)  #240 (line in Coconut source)
                    try:  #240 (line in Coconut source)
                        _coconut_tre_check_0 = _bisected is _coconut_recursive_func_1  #240 (line in Coconut source)
                    except _coconut.NameError:  #240 (line in Coconut source)
                        _coconut_tre_check_0 = False  #240 (line in Coconut source)
                    if _coconut_tre_check_0:  #240 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(eps, poly, a, mid)  #240 (line in Coconut source)
                        continue  #240 (line in Coconut source)
                    else:  #240 (line in Coconut source)
                        return _coconut_tail_call_of(_bisected)(eps, poly, a, mid)  #240 (line in Coconut source)




            if _coconut_match_check_5 is False:  #234 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _bisected:', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)
            return None  #234 (line in Coconut source)

    _coconut_recursive_func_1 = _bisected  #234 (line in Coconut source)



@_coconut_tco  #243 (line in Coconut source)
def closestPoint(segment: FixedSegment, p: Point) -> T.List[Point]:  #243 (line in Coconut source)
    """
    closestPoint :: FixedSegment V2 n -> P2 n -> [P2 n]
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(closestPoint_)(_eps, segment, p)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestPoint)  #243 (line in Coconut source)


def closestPoint_(eps: float, segment: FixedSegment, p: Point) -> T.List[Point]:  #250 (line in Coconut source)
    """
    closestPoint' :: n -> FixedSegment V2 n -> P2 n -> [P2 n]
    """  #253 (line in Coconut source)
    return (list)(map(segment.__atParam__, closestParam_(eps, segment, p)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestPoint_)  #250 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def closestDistance(segment: FixedSegment, p: Point) -> T.List[float]:  #257 (line in Coconut source)
    """
    closestDistance :: FixedSegment V2 n -> P2 n -> [n]
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(closestDistance_)(_eps, segment, p)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestDistance)  #257 (line in Coconut source)


def closestDistance_(eps: float, segment: FixedSegment, p: Point) -> T.List[float]:  #264 (line in Coconut source)
    """
    closestDistance' :: n -> FixedSegment V2 n -> P2 n -> [n]
    """  #267 (line in Coconut source)
    return (list)(map(_coconut_partial(_apart, p), closestPoint_(eps, segment, p)))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestDistance_)  #264 (line in Coconut source)


__all__ = [  #271 (line in Coconut source)
    "intersectPointsS",  #272 (line in Coconut source)
    "intersectPointsS_",  #273 (line in Coconut source)
    "segmentSegment",  #274 (line in Coconut source)
    "lineSegment",  #275 (line in Coconut source)
    "closestParam",  #276 (line in Coconut source)
    "closestParam_",  #277 (line in Coconut source)
    "closestPoint",  #278 (line in Coconut source)
    "closestPoint_",  #279 (line in Coconut source)
    "closestDistance",  #280 (line in Coconut source)
    "closestDistance_"]  #281 (line in Coconut source)
