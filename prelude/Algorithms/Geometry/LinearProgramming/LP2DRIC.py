#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x46b5db82

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Algorithms/Geometry/LinearProgramming/LP2DRIC.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algorithms.Geometry.LinearProgramming.LP2DRIC: linear programs with two variables, by adding
one constraint after another.

    below2 = below(horizontalLine(2))
    solveLinearProgram(LinearProgram(Vector2(1, 1), [below2, leftOf(verticalLine(3))]))
    # Single(Point2(3, 2))
    solveLinearProgram(LinearProgram(Vector2(1, 1), [below2]))
    # UnBounded(HalfLine(Point2(0, 2), V2(2, 0)))

The constraints are put into an order that's as good as random, so that it takes a time that's
about proportional to how many there are, whatever they are.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)
from random import Random  #16 (line in Coconut source)

from prelude.Algorithms.Geometry.LinearProgramming.Types import LinearProgram  #18 (line in Coconut source)
from prelude.Algorithms.Geometry.LinearProgramming.Types import LPSolution  #18 (line in Coconut source)
from prelude.Algorithms.Geometry.LinearProgramming.Types import NoSolution  #18 (line in Coconut source)
from prelude.Algorithms.Geometry.LinearProgramming.Types import Single  #18 (line in Coconut source)
from prelude.Algorithms.Geometry.LinearProgramming.Types import UnBounded  #18 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.Data.Geometry.HalfSpace import HalfSpace  #26 (line in Coconut source)
from prelude.Data.Geometry.Internal import HalfLine  #27 (line in Coconut source)
from prelude.Data.Geometry.Internal import Line  #27 (line in Coconut source)
from prelude.Data.Geometry.Internal import dotted  #27 (line in Coconut source)
from prelude.Data.Geometry.Point import Point2  #28 (line in Coconut source)
from prelude.Data.Geometry.Vector import V2  #29 (line in Coconut source)
from prelude.Data.Geometry.Vector import quotient  #29 (line in Coconut source)
from prelude.Data.Geometry.Vector import simplified  #29 (line in Coconut source)


_INFINITY = float("inf")  #32 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def _turned(v: T.Any) -> T.Any:  #35 (line in Coconut source)
    return _coconut_tail_call_of(V2)(-v.y, v.x)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_turned)  #35 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    _Range = _coconut.TypeAliasType("_Range", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _Range = _coconut_type_alias('_Range', '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]', _coconut.globals())  #38 (line in Coconut source)



def _range(anchor: T.Any, direction: T.Any, halves: _coconut.typing.Iterable[HalfSpace]) -> _Range:  #41 (line in Coconut source)
    """
    The part of a line that's in all of some half planes, as the least and the greatest
    multiple of its direction, or None, if nothing is.
    """  #45 (line in Coconut source)
    limits = [(  #46 (line in Coconut source)
            dotted(h.boundingPlane.normalVec, direction),  #48 (line in Coconut source)
            -dotted(h.boundingPlane.normalVec, anchor - h.boundingPlane.inPlane))  #49 (line in Coconut source)
        for h in halves]  #51 (line in Coconut source)
    low = max((quotient(b, a) for a, b in limits if a > 0), default=-_INFINITY)  #53 (line in Coconut source)
    high = min((quotient(b, a) for a, b in limits if a < 0), default=_INFINITY)  #54 (line in Coconut source)
    return (  #55 (line in Coconut source)
        None if low > high or any((a == 0 and b > 0 for a, b in limits)) else (low, high))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_range)  #41 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _along(anchor: T.Any, direction: T.Any, t: T.Any) -> T.Any:  #60 (line in Coconut source)
    return _coconut_tail_call_of(Point2)(  #60 (line in Coconut source)
        simplified(anchor.x + t * direction.x), simplified(anchor.y + t * direction.y))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #60 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _bestOn(c: T.Any, h: HalfSpace, seen: _coconut.typing.Iterable[HalfSpace]) -> _coconut.typing.Optional[T.Any]:  #65 (line in Coconut source)
    """The best point on the boundary of a half plane that's in others too."""  #66 (line in Coconut source)
    anchor = h.boundingPlane.inPlane  #67 (line in Coconut source)
    direction = _turned(h.boundingPlane.normalVec)  #68 (line in Coconut source)
    found = _range(anchor, direction, seen)  #69 (line in Coconut source)
    if found is None:  #70 (line in Coconut source)
        return None  #71 (line in Coconut source)
    low, high = found  #72 (line in Coconut source)
    slope = dotted(c, direction)  #73 (line in Coconut source)
    return _coconut_tail_call_of(_along)(  #74 (line in Coconut source)
        anchor,  #75 (line in Coconut source)
        direction,  #76 (line in Coconut source)
        high if slope > 0 else low if slope < 0 else max(low, min(high, 0)))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bestOn)  #65 (line in Coconut source)


def _solved(  #81 (line in Coconut source)
    c: T.Any,  #82 (line in Coconut source)
    start: T.Any,  #83 (line in Coconut source)
    constraints: _coconut.typing.Sequence[HalfSpace],  #84 (line in Coconut source)
    known: int) -> _coconut.typing.Optional[T.Any]:  #85 (line in Coconut source)
    """
    The best point, given one for the first of the constraints, which already limit it.
    """  #89 (line in Coconut source)
    following = lambda at, i: (  #90 (line in Coconut source)
        at  #91 (line in Coconut source)
        if at is None or constraints[i].boundingPlane.__upDown__(at) >= 0  #92 (line in Coconut source)
        else _bestOn(c, constraints[i], constraints[:i]))  #93 (line in Coconut source)
    return reduce(following, range(known, len(constraints)), start)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solved)  #81 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _shuffled(constraints: _coconut.typing.Iterable[HalfSpace]) -> T.List[HalfSpace]:  #98 (line in Coconut source)
    given = list(constraints)  #99 (line in Coconut source)
    return _coconut_tail_call_of(Random(len(given)).sample)(given, len(given))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shuffled)  #98 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _corner(g: HalfSpace, h: HalfSpace) -> _coconut.typing.Optional[T.Any]:  #103 (line in Coconut source)
    """Where the boundaries of two half planes meet, if they aren't parallel."""  #104 (line in Coconut source)
    p, n = g.boundingPlane.inPlane, _turned(g.boundingPlane.normalVec)  #105 (line in Coconut source)
    slope = dotted(h.boundingPlane.normalVec, n)  #106 (line in Coconut source)
    if slope == 0:  #109 (line in Coconut source)
        return None  #107 (line in Coconut source)
    return _coconut_tail_call_of(_along)(p, n, quotient(-h.boundingPlane.__upDown__(p), slope))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_corner)  #103 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    def _limiting(c: T.Any, halves: T.List[HalfSpace]) -> (_coconut.typing.Tuple[T.List[HalfSpace], T.Any]):  #114 (line in Coconut source)
        """
    One or two of some half planes that already limit an objective, with the best point of
    those, or else a direction that isn't limited by any.
    """  #114 (line in Coconut source)

        normal = lambda h: h.boundingPlane.normalVec  #121 (line in Coconut source)
        # A direction c + t * across gets farther away, so each half plane limits t.
        across = _turned(c)  #123 (line in Coconut source)
        opposite = [  #124 (line in Coconut source)
            h  #125 (line in Coconut source)
            for h in halves  #126 (line in Coconut source)
            if dotted(normal(h), across) == 0 and dotted(normal(h), c) < 0]  #127 (line in Coconut source)
        if opposite:  #129 (line in Coconut source)
            return (opposite[:1], opposite[0].boundingPlane.inPlane)  #130 (line in Coconut source)
        limit = lambda h: quotient(-dotted(normal(h), c), dotted(normal(h), across))  #131 (line in Coconut source)
        lowest = max(  #132 (line in Coconut source)
            (h for h in halves if dotted(normal(h), across) > 0), key=limit, default=None)  #133 (line in Coconut source)
        highest = min(  #135 (line in Coconut source)
            (h for h in halves if dotted(normal(h), across) < 0), key=limit, default=None)  #136 (line in Coconut source)
        if lowest is not None and highest is not None and limit(lowest) > limit(highest):  #138 (line in Coconut source)
            return ([lowest, highest], _corner(lowest, highest))  #139 (line in Coconut source)
        low = -_INFINITY if lowest is None else limit(lowest)  #140 (line in Coconut source)
        high = _INFINITY if highest is None else limit(highest)  #141 (line in Coconut source)
        t = max(low, min(high, 0))  #142 (line in Coconut source)
        return ([],  #143 (line in Coconut source)
            V2(simplified(c.x + t * across.x), simplified(c.y + t * across.y)))  #145 (line in Coconut source)


else:  #114 (line in Coconut source)
    @_coconut_match_params('0 c, halves', {"c": 'T.Any', "halves": 'T.List[HalfSpace]', "return": '(_coconut.typing.Tuple[T.List[HalfSpace], T.Any])'})  #114 (line in Coconut source)
    def _limiting(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """
    One or two of some half planes that already limit an objective, with the best point of
    those, or else a direction that isn't limited by any.
    """  #114 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        if not _coconut_match_check_0:  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("halves" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #120 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("halves")  #120 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_0  #120 (line in Coconut source)
                _coconut_match_set_name_halves = _coconut_match_temp_1  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                c = _coconut_match_set_name_c  #120 (line in Coconut source)
                halves = _coconut_match_set_name_halves  #120 (line in Coconut source)

                normal = lambda h: h.boundingPlane.normalVec  #121 (line in Coconut source)

                across = _turned(c)  #123 (line in Coconut source)
                opposite = [  #124 (line in Coconut source)
                    h  #125 (line in Coconut source)
                    for h in halves  #126 (line in Coconut source)
                    if dotted(normal(h), across) == 0 and dotted(normal(h), c) < 0]  #127 (line in Coconut source)
                if opposite:  #129 (line in Coconut source)
                    return (opposite[:1], opposite[0].boundingPlane.inPlane)  #130 (line in Coconut source)
                limit = lambda h: quotient(-dotted(normal(h), c), dotted(normal(h), across))  #131 (line in Coconut source)
                lowest = max(  #132 (line in Coconut source)
                    (h for h in halves if dotted(normal(h), across) > 0), key=limit, default=None)  #133 (line in Coconut source)
                highest = min(  #135 (line in Coconut source)
                    (h for h in halves if dotted(normal(h), across) < 0), key=limit, default=None)  #136 (line in Coconut source)
                if lowest is not None and highest is not None and limit(lowest) > limit(highest):  #138 (line in Coconut source)
                    return ([lowest, highest], _corner(lowest, highest))  #139 (line in Coconut source)
                low = -_INFINITY if lowest is None else limit(lowest)  #140 (line in Coconut source)
                high = _INFINITY if highest is None else limit(highest)  #141 (line in Coconut source)
                t = max(low, min(high, 0))  #142 (line in Coconut source)
                return ([], V2(simplified(c.x + t * across.x), simplified(c.y + t * across.y)))  #145 (line in Coconut source)



        if _coconut_match_check_0 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _limiting', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




@_coconut_tco  #149 (line in Coconut source)
def _best(  #149 (line in Coconut source)
    c: T.Any,  #150 (line in Coconut source)
    limits: T.List[HalfSpace],  #151 (line in Coconut source)
    start: T.Any,  #152 (line in Coconut source)
    constraints: _coconut.typing.Iterable[HalfSpace]) -> _coconut.typing.Optional[T.Any]:  #153 (line in Coconut source)
    return _coconut_tail_call_of(_solved)(c, start, [*limits, *_shuffled(constraints)], len(limits))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def solveLinearProgram(program: LinearProgram) -> LPSolution:  #157 (line in Coconut source)
    """
    solveLinearProgram :: (Ord r, Fractional r) => LinearProgram 2 r -> LPSolution 2 r
    -- which is still undefined in Haskell's package. If there are several best points, it's
    -- one of them, and if the objective is 0, anywhere that's in all of the half planes
    """  #162 (line in Coconut source)
    c, halves = program.objective, list(program.constraints)  #163 (line in Coconut source)
    if not halves:  #164 (line in Coconut source)
        if c.x == 0 == c.y:  #167 (line in Coconut source)
            return _coconut_tail_call_of(Single)(Point2(0, 0))  #166 (line in Coconut source)
        return _coconut_tail_call_of(UnBounded)(HalfLine(Point2(0, 0), c))  #168 (line in Coconut source)
    limits, start = ([], c) if c.x == 0 == c.y else _limiting(c, halves)  #170 (line in Coconut source)
    if limits:  #171 (line in Coconut source)
        found = _best(c, limits, start, halves)  #172 (line in Coconut source)
        if found is None:  #173 (line in Coconut source)
            return _coconut_tail_call_of(NoSolution)()  #173 (line in Coconut source)
        return _coconut_tail_call_of(Single)(found)  #173 (line in Coconut source)
    # The first half plane limits the direction away from it, so that finds somewhere.
    first = halves[0].boundingPlane  #175 (line in Coconut source)
    inside = _best(-first.normalVec, halves[:1], first.inPlane, halves)  #176 (line in Coconut source)
    if inside is None:  #179 (line in Coconut source)
        return _coconut_tail_call_of(NoSolution)()  #178 (line in Coconut source)
    if start.x == 0 == start.y:  #181 (line in Coconut source)
        return _coconut_tail_call_of(Single)(inside)  #180 (line in Coconut source)
    return _coconut_tail_call_of(UnBounded)(HalfLine(inside, start))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solveLinearProgram)  #157 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def _asMaybe(found: LPSolution) -> Maybe[T.Any]:  #186 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #186 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Single, 1)[0] or Single) or _coconut.isinstance(found, _coconut.unhandled_data_type(UnBounded, 1)[0] or UnBounded) or _coconut.isinstance(found, _coconut.unhandled_data_type(NoSolution, 0)[0] or NoSolution):  #186 (line in Coconut source)
                pass  #186 (line in Coconut source)
            else:  #186 (line in Coconut source)
                _coconut.match_must_be_total(found)  #186 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Single, 'Single', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, UnBounded, 'UnBounded', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, NoSolution, 'NoSolution', 0)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        if _coconut.isinstance(found, Single):  #188 (line in Coconut source)
            p = _coconut.data_fields_tuple(_coconut.fields_of(Single)(found))[0]  #188 (line in Coconut source)
            return Just(p)  #188 (line in Coconut source)
        if _coconut.isinstance(found, UnBounded):  #189 (line in Coconut source)
            return nothing  #189 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NoSolution, _coconut.typing.cast(NoSolution, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #190 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #190 (line in Coconut source)
            return nothing  #190 (line in Coconut source)


        raise _coconut.NotImplementedError  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'LPSolution', "return": 'Maybe[T.Any]'})  #186 (line in Coconut source)
    def _asMaybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        if not _coconut_match_check_1:  #188 (line in Coconut source)
            if _coconut_match_args_len == 1:  #188 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #188 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Single if TYPE_CHECKING or _coconut_type(Single) is _coconut_type else _coconut_checkable(Single)):  #188 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Single, 'Single', 1)  # type: _coconut_matched_fields  #188 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #188 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_3[0]  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_1 = True  #188 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #188 (line in Coconut source)
                        _coconut_match_check_1 = None  #188 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Single, 'Single', 1, ())  #188 (line in Coconut source)
            if _coconut_match_check_1:  #188 (line in Coconut source)
                p = _coconut_match_set_name_p  #188 (line in Coconut source)

                return _coconut_tail_call_of(Just)(p)  #188 (line in Coconut source)

        if not _coconut_match_check_1:  #189 (line in Coconut source)
            if _coconut_match_args_len == 1:  #189 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #189 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, UnBounded if TYPE_CHECKING or _coconut_type(UnBounded) is _coconut_type else _coconut_checkable(UnBounded)):  #189 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, UnBounded, 'UnBounded', 1)  # type: _coconut_matched_fields  #189 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #189 (line in Coconut source)
                        if not _coconut_match_kwargs:  #189 (line in Coconut source)
                            _coconut_match_check_1 = True  #189 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #189 (line in Coconut source)
                        _coconut_match_check_1 = None  #189 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, UnBounded, 'UnBounded', 1, ())  #189 (line in Coconut source)
            if _coconut_match_check_1:  #189 (line in Coconut source)

                return nothing  #189 (line in Coconut source)

        if not _coconut_match_check_1:  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, NoSolution if TYPE_CHECKING or _coconut_type(NoSolution) is _coconut_type else _coconut_checkable(NoSolution)):  #190 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, NoSolution, 'NoSolution', 0)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_1 = True  #190 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #190 (line in Coconut source)
                        _coconut_match_check_1 = None  #190 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, NoSolution, 'NoSolution', 0, ())  #190 (line in Coconut source)
            if _coconut_match_check_1:  #190 (line in Coconut source)

                return nothing  #190 (line in Coconut source)



        if not _coconut_match_check_1:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _asMaybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #186 (line in Coconut source)




@_coconut_tco  #193 (line in Coconut source)
def solveBoundedLinearProgram(program: LinearProgram) -> Maybe[T.Any]:  #193 (line in Coconut source)
    """
    solveBoundedLinearProgram :: (MonadRandom m, Ord r, Fractional r) => LinearProgram 2 r -> m (Maybe (Point 2 r))
    -- Nothing, if there's no solution, or no limit to it
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_asMaybe)(solveLinearProgram(program))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(solveBoundedLinearProgram)  #193 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def oneDLinearProgramming(  #201 (line in Coconut source)
    c: T.Any,  #202 (line in Coconut source)
    line: Line[T.Any],  #203 (line in Coconut source)
    halfLines: _coconut.typing.Iterable[HalfLine[T.Any]]  #204 (line in Coconut source)
    ) -> Maybe[T.Any]:  #205 (line in Coconut source)
    """
    oneDLinearProgramming :: (Ord r, Num r, Arity d) => Vector d r -> Line d r -> [HalfLine d r] -> Maybe (Point d r)
    -- the point in all of these half lines on a line that's the farthest in a direction
    """  #209 (line in Coconut source)
    times = [(  #210 (line in Coconut source)
            dotted(h.halfLineDirection, line.direction) > 0,  #212 (line in Coconut source)
            quotient(  #213 (line in Coconut source)
                dotted(line.direction, h.startPoint - line.anchorPoint),  #214 (line in Coconut source)
                dotted(line.direction, line.direction)))  #215 (line in Coconut source)
        for h in halfLines]  #218 (line in Coconut source)
    low = max((t for up, t in times if up), default=-_INFINITY)  #220 (line in Coconut source)
    high = min((t for up, t in times if not up), default=_INFINITY)  #221 (line in Coconut source)
    slope = dotted(c, line.direction)  #222 (line in Coconut source)
    best = high if slope > 0 else low if slope < 0 else max(low, min(high, 0))  #223 (line in Coconut source)
    if low > high or best in (_INFINITY, -_INFINITY):  #226 (line in Coconut source)
        return nothing  #225 (line in Coconut source)
    return _coconut_tail_call_of(Just)(line.__span__().at(best))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneDLinearProgramming)  #201 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "solveLinearProgram",  #232 (line in Coconut source)
    "solveBoundedLinearProgram",  #233 (line in Coconut source)
    "oneDLinearProgramming"]  #234 (line in Coconut source)
