#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8f5259a2

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Diagrams/CubicSpline.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.CubicSpline (the diagrams-lib package): smooth curves through
points, or close to them.

    cubicSpline(True, regPoly(5, 1))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.Diagrams.Core.Points import origin  #10 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #11 (line in Coconut source)
from prelude.Diagrams.Located import at  #12 (line in Coconut source)
from prelude.Diagrams.Segment import FCubic  #13 (line in Coconut source)
from prelude.Diagrams.Segment import FixedSegment  #13 (line in Coconut source)
from prelude.Diagrams.Segment import bezier3  #13 (line in Coconut source)
from prelude.Diagrams.Solve.Tridiagonal import solveCyclicTriDiagonal  #14 (line in Coconut source)
from prelude.Diagrams.Solve.Tridiagonal import solveTriDiagonal  #14 (line in Coconut source)
from prelude.Diagrams.Trail import glueTrail  #15 (line in Coconut source)
from prelude.Diagrams.Trail import toPoints  #15 (line in Coconut source)
from prelude.Diagrams.Trail import trailFromSegments  #15 (line in Coconut source)
from prelude.Diagrams.Trail import unfixTrail  #15 (line in Coconut source)
from prelude.Diagrams.TrailLike import trailLike  #16 (line in Coconut source)
from prelude.Linear.Affine import P  #17 (line in Coconut source)
from prelude.Linear.Affine import Point  #17 (line in Coconut source)
from prelude.Linear.V2 import V2  #18 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    BSpline = _coconut.TypeAliasType("BSpline", '_coconut.typing.Sequence[Point]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    BSpline = _coconut_type_alias('BSpline', '_coconut.typing.Sequence[Point]', _coconut.globals())  #21 (line in Coconut source)



@_coconut_tco  #24 (line in Coconut source)
def cubicSpline(closed: bool, points: T.Any) -> QDiagram:  #24 (line in Coconut source)
    """
    cubicSpline :: TrailLike t => Bool -> [Point v n] -> t
    -- a curve through all of the points (or a trail's vertices), whose
    --  curvature doesn't jump
    """  #29 (line in Coconut source)
    ps = [p.unP for p in toPoints(points)]  #30 (line in Coconut source)
    slopes = (  #31 (line in Coconut source)
        (list)(  #34 (line in Coconut source)
        (starmap)(V2,  #33 (line in Coconut source)
        zip(*(_slopes(closed, xs) for xs in zip(*ps))))))  #32 (line in Coconut source)
    around = lambda xs: [*xs, *xs[:1]] if closed else xs  #36 (line in Coconut source)
    line = trailFromSegments(  #37 (line in Coconut source)
        (bezier3(d0 * (1 / 3), p1 - p0 - d1 * (1 / 3), p1 - p0)  #38 (line in Coconut source)
        for (p0, d0), (p1, d1) in windowsof(2, zip(around(ps), around(slopes)))))  #39 (line in Coconut source)
    return _coconut_tail_call_of(trailLike)(at(glueTrail(line) if closed else line, P(ps[0]) if ps else origin))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cubicSpline)  #24 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    def _slopes(closed: bool, xs: T.Tuple[float, ...]) -> _coconut.typing.Sequence[float]:  #44 (line in Coconut source)
        """How fast one coordinate changes at each point."""  #44 (line in Coconut source)

        if len(xs) < 2 or closed and len(xs) == 2:  #48 (line in Coconut source)
            return [0.0,] * len(xs)  #48 (line in Coconut source)
        if _coconut.isinstance(closed, _coconut.bool) and closed is True:  #49 (line in Coconut source)
            return solveCyclicTriDiagonal(  #49 (line in Coconut source)
                [1,] * (len(xs) - 1),  #50 (line in Coconut source)
                [4,] * len(xs),  #51 (line in Coconut source)
                [1,] * (len(xs) - 1), [  #52 (line in Coconut source)
                    3 * (after - before)  #54 (line in Coconut source)
                    for after, before in zip((*xs[1:], xs[0]), (xs[-1], *xs[:-1]))],  #55 (line in Coconut source)
                1,  #57 (line in Coconut source)
                1)  #58 (line in Coconut source)
        return solveTriDiagonal(  #60 (line in Coconut source)
            [1,] * (len(xs) - 1),  #61 (line in Coconut source)
            [2, *[4,] * (len(xs) - 2), 2],  #62 (line in Coconut source)
            [1,] * (len(xs) - 1), [  #63 (line in Coconut source)
                3 * (after - before)  #65 (line in Coconut source)
                for after, before in zip((*xs[1:], xs[-1]), (xs[0], *xs[:-1]))])  #66 (line in Coconut source)


# B-splines, with the algorithm of Boehm:


else:  #44 (line in Coconut source)
    @_coconut_tco  #44 (line in Coconut source)
    @_coconut_match_params('0 closed, xs', {"closed": 'bool', "xs": 'T.Tuple[float, ...]', "return": '_coconut.typing.Sequence[float]'})  #44 (line in Coconut source)
    def _slopes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """How fast one coordinate changes at each point."""  #44 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #44 (line in Coconut source)
        # (with two points, there's no direction that a closed curve could go in)
        if not _coconut_match_check_0:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("closed" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("closed")  #48 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #48 (line in Coconut source)
                _coconut_match_set_name_closed = _coconut_match_temp_0  #48 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                closed = _coconut_match_set_name_closed  #48 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #48 (line in Coconut source)
                if len(xs) < 2 or closed and len(xs) == 2:  #48 (line in Coconut source)

                    return [0.0,] * len(xs)  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut_match_check_0 = False  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                if _coconut_match_args[0] is True:  #49 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #49 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_2  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #49 (line in Coconut source)

                return _coconut_tail_call_of(solveCyclicTriDiagonal)([1,  #49 (line in Coconut source)
                    ] * (len(xs) - 1),  #50 (line in Coconut source)
                    [4,] * len(xs),  #51 (line in Coconut source)
                    [1,] * (len(xs) - 1), [  #52 (line in Coconut source)
                        3 * (after - before)  #54 (line in Coconut source)
                        for after, before in zip((*xs[1:], xs[0]), (xs[-1], *xs[:-1]))],  #55 (line in Coconut source)
                    1,  #57 (line in Coconut source)
                    1)  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #60 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #60 (line in Coconut source)

                return _coconut_tail_call_of(solveTriDiagonal)([1,  #60 (line in Coconut source)
                    ] * (len(xs) - 1),  #61 (line in Coconut source)
                    [2, *[4,] * (len(xs) - 2), 2],  #62 (line in Coconut source)
                    [1,] * (len(xs) - 1), [  #63 (line in Coconut source)
                        3 * (after - before)  #65 (line in Coconut source)
                        for after, before in zip((*xs[1:], xs[-1]), (xs[0], *xs[:-1]))])  #66 (line in Coconut source)






        if _coconut_match_check_0 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _slopes', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




if TYPE_CHECKING:  #74 (line in Coconut source)
    _Blossom = _coconut.TypeAliasType("_Blossom", '(_coconut.typing.Tuple[Point, _coconut.typing.Sequence[float]])')  # type: _coconut.typing.TypeAlias  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _Blossom = _coconut_type_alias('_Blossom', '(_coconut.typing.Tuple[Point, _coconut.typing.Sequence[float]])', _coconut.globals())  #74 (line in Coconut source)



def _combined(k: int, before: _Blossom, after: _Blossom) -> _Blossom:  #77 (line in Coconut source)
    """
    The value of a cubic's blossom (a function of three knots) where one of
    the knots is changed, from its values for a, b, c and for b, c, d.
    """  #81 (line in Coconut source)
    p1, knots1 = before  #82 (line in Coconut source)
    p2, knots2 = after  #83 (line in Coconut source)
    knot = knots2[k]  #84 (line in Coconut source)
    share = (knot - knots1[0]) / (knots2[-1] - knots1[0])  #85 (line in Coconut source)
    return (P(p1.unP * (1 - share) + p2.unP * share), sorted((knot, *knots1[1:])))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #77 (line in Coconut source)


def bsplineToBeziers(controls: BSpline) -> T.List[FixedSegment]:  #89 (line in Coconut source)
    """
    bsplineToBeziers :: BSpline v n -> [FixedSegment v n]
    """  #92 (line in Coconut source)
    extended = lambda xs: [*xs[:1], *xs[:1], *xs, *xs[-1:], *xs[-1:]]  #93 (line in Coconut source)
    knots = [i / (len(controls) + 1) for i in range(len(controls) + 2)]  #94 (line in Coconut source)
    placed = zip(extended(controls), windowsof(3, extended(knots)))  #95 (line in Coconut source)
    inner = [(_combined(0, p, q), _combined(1, p, q)) for p, q in windowsof(2, placed)]  #96 (line in Coconut source)
    ends = [_combined(0, before[1], after[0]) for before, after in windowsof(2, inner)]  #97 (line in Coconut source)
    return [  #98 (line in Coconut source)
        FCubic(start[0], first[0], second[0], end[0])  #99 (line in Coconut source)
        for (first, second), (start, end) in zip(inner[1:], windowsof(2, ends))]  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bsplineToBeziers)  #89 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def bspline(controls: BSpline) -> QDiagram:  #104 (line in Coconut source)
    """
    bspline :: TrailLike t => BSpline v n -> t
    -- a curve from the first point to the last one, which the others pull at
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(trailLike)(unfixTrail(bsplineToBeziers(controls)))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bspline)  #104 (line in Coconut source)


__all__ = ["cubicSpline", "BSpline", "bsplineToBeziers", "bspline"]  #112 (line in Coconut source)
