#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x984594b9

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../prelude-source/Graphics/Rasterific/Outline.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Rasterific.Outline: the outlines of lines and curves that are drawn with
a pen, and their dashes.

In here (and in Rasterize) a point is a complex number, so that adding them,
turning them, and measuring them is Python's own arithmetic, and a primitive is
a Curve: a tuple of two to four points. Curves are turned into lines that are as
near to them as can be seen, which are Samples until it's known how wide the pen
is: places on a curve, and the directions that it goes in there.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)
from bisect import bisect_left  #13 (line in Coconut source)
from bisect import bisect_right  #13 (line in Coconut source)
from cmath import phase  #14 (line in Coconut source)
from cmath import rect  #14 (line in Coconut source)
from math import ceil  #15 (line in Coconut source)
from math import sqrt  #15 (line in Coconut source)

from prelude.Graphics.Rasterific.Types import Bezier  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Cap  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import CapRound  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import CapStraight  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import CubicBezier  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import DashPattern  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Join  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import JoinMiter  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import JoinRound  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Line  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Path  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Primitive  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import Shape  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import StrokeWidth  #17 (line in Coconut source)
from prelude.Graphics.Rasterific.Types import toPrimitives  #17 (line in Coconut source)
from prelude.Linear.V2 import V2  #34 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    Curve = _coconut.TypeAliasType("Curve", 'T.Tuple[complex, ...]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    Curve = _coconut_type_alias('Curve', 'T.Tuple[complex, ...]', _coconut.globals())  #36 (line in Coconut source)


# places, and directions of length 1
if TYPE_CHECKING:  #39 (line in Coconut source)
    Samples = _coconut.TypeAliasType("Samples", 'T.List[(_coconut.typing.Tuple[complex, complex])]')  # type: _coconut.typing.TypeAlias  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    Samples = _coconut_type_alias('Samples', 'T.List[(_coconut.typing.Tuple[complex, complex])]', _coconut.globals())  #39 (line in Coconut source)


# how far a line can be from its curve, in pixels
_TOLERANCE = 0.05  #42 (line in Coconut source)

# points that are nearer than this are the same
_NEAR = 1e-4  #45 (line in Coconut source)


def curvesOf(prims: _coconut.typing.Iterable[Primitive]) -> T.List[Curve]:  #48 (line in Coconut source)
    """Primitives, with complex numbers for points."""  #49 (line in Coconut source)
    return [tuple((complex(point.x, point.y) for point in tuple(prim))) for prim in prims]  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curvesOf)  #48 (line in Coconut source)


def primitivesOf(curves: _coconut.typing.Iterable[Curve]) -> T.List[Primitive]:  #53 (line in Coconut source)
    """curvesOf, backwards."""  #54 (line in Coconut source)
    return [  #55 (line in Coconut source)
        _PRIMITIVES[len(curve)](*(V2(point.real, point.imag) for point in curve))  #56 (line in Coconut source)
        for curve in curves]  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(primitivesOf)  #53 (line in Coconut source)


_PRIMITIVES: T.Mapping[int, T.Any] = frozendict({2: Line, 3: Bezier, 4: CubicBezier})  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


def subpaths(curves: _coconut.typing.Iterable[Curve]) -> T.List[T.List[Curve]]:  #64 (line in Coconut source)
    """The runs of curves that each start where the one before them ends."""  #65 (line in Coconut source)
    all_ = list(curves)  #66 (line in Coconut source)
    breaks = [  #67 (line in Coconut source)
        i  #68 (line in Coconut source)
        for i, (one, other) in enumerate(zip(all_, all_[1:]), 1)  #69 (line in Coconut source)
        if abs(other[0] - one[-1]) > _NEAR]  #70 (line in Coconut source)
    return [  #72 (line in Coconut source)
        all_[start:end]  #73 (line in Coconut source)
        for start, end in zip([0, *breaks], [*breaks, len(all_)])  #74 (line in Coconut source)
        if start < end]  #75 (line in Coconut source)


# From curves to lines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subpaths)  #64 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    def pointAt(curve: Curve, t: float) -> complex:  #82 (line in Coconut source)
        """Where a curve is at a time from 0 to 1."""  #82 (line in Coconut source)

        if _coconut.isinstance(curve, _coconut.abc.Sequence) and not _coconut.isinstance(curve, (_coconut.str, _coconut.bytes)) and _coconut.len(curve) == 2:  #85 (line in Coconut source)
            _coconut_case_a_0 = curve[0]  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)
            _coconut_case_b_0 = curve[1]  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)
            return _coconut_case_a_0 + (_coconut_case_b_0 - _coconut_case_a_0) * t  #85 (line in Coconut source)
        if _coconut.isinstance(curve, _coconut.abc.Sequence) and not _coconut.isinstance(curve, (_coconut.str, _coconut.bytes)) and _coconut.len(curve) == 3:  #86 (line in Coconut source)
            _coconut_case_a_1 = curve[0]  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
            _coconut_case_b_1 = curve[1]  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
            _coconut_case_c_0 = curve[2]  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
            return _coconut_case_a_1 + t * (2 * (_coconut_case_b_1 - _coconut_case_a_1) + t * (_coconut_case_a_1 - 2 * _coconut_case_b_1 + _coconut_case_c_0))  #86 (line in Coconut source)
        if _coconut.isinstance(curve, _coconut.abc.Sequence) and not _coconut.isinstance(curve, (_coconut.str, _coconut.bytes)) and _coconut.len(curve) == 4:  #87 (line in Coconut source)
            _coconut_case_a_2 = curve[0]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            _coconut_case_b_2 = curve[1]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            _coconut_case_c_1 = curve[2]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            d = curve[3]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            return _coconut_case_a_2 + t * (  #87 (line in Coconut source)
                3 * (_coconut_case_b_2 - _coconut_case_a_2)  #88 (line in Coconut source)
                + t * (  #87 (line in Coconut source)
                3 * (_coconut_case_a_2 - 2 * _coconut_case_b_2 + _coconut_case_c_1) + t * (d - 3 * _coconut_case_c_1 + 3 * _coconut_case_b_2 - _coconut_case_a_2)))  #88 (line in Coconut source)
        raise ValueError(f"not a curve: {curve!r}")  #91 (line in Coconut source)


else:  #82 (line in Coconut source)
    @_coconut_match_params('0 curve, t', {"curve": 'Curve', "t": 'float', "return": 'complex'})  #82 (line in Coconut source)
    def pointAt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """Where a curve is at a time from 0 to 1."""  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #85 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #85 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_0[0]  #85 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_0[1]  #85 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_1  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                a = _coconut_match_set_name_a  #85 (line in Coconut source)
                b = _coconut_match_set_name_b  #85 (line in Coconut source)
                t = _coconut_match_set_name_t  #85 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #85 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pointAt:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)

                return a + (b - a) * t  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if not TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #86 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #86 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #86 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 3):  #86 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_2[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_2[1]  #86 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_2[2]  #86 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_3  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    a = _coconut_match_set_name_a  #86 (line in Coconut source)
                    b = _coconut_match_set_name_b  #86 (line in Coconut source)
                    c = _coconut_match_set_name_c  #86 (line in Coconut source)
                    t = _coconut_match_set_name_t  #86 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #86 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pointAt:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)

                    return a + t * (2 * (b - a) + t * (a - 2 * b + c))  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 4:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #87 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 4):  #87 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_4[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4[1]  #87 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_4[2]  #87 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_4[3]  #87 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_5  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    a = _coconut_match_set_name_a  #87 (line in Coconut source)
                    b = _coconut_match_set_name_b  #87 (line in Coconut source)
                    c = _coconut_match_set_name_c  #87 (line in Coconut source)
                    d = _coconut_match_set_name_d  #87 (line in Coconut source)
                    t = _coconut_match_set_name_t  #87 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #87 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pointAt:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)

                    return a + t * (  #87 (line in Coconut source)
                        3 * (b - a) + t * (3 * (a - 2 * b + c) + t * (d - 3 * c + 3 * b - a)))  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("curve" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_curve = _coconut_match_args[0]  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                curve = _coconut_match_set_name_curve  #90 (line in Coconut source)

                raise ValueError(f"not a curve: {curve!r}")  #91 (line in Coconut source)



        if _coconut_match_check_0 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pointAt:', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




def _steps(curve: Curve, tolerance: float) -> int:  #94 (line in Coconut source)
    """How many lines it takes to be as near to a curve as that."""  #95 (line in Coconut source)
    if len(curve) == 2:  #96 (line in Coconut source)
        return 1  #97 (line in Coconut source)
    bends = max((abs(a - 2 * b + c) for a, b, c in zip(curve, curve[1:], curve[2:])))  #98 (line in Coconut source)
    return max(1, ceil(sqrt(bends * (0.25 if len(curve) == 3 else 0.75) / tolerance)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_steps)  #94 (line in Coconut source)


def flattened(curve: Curve, tolerance: float=_TOLERANCE) -> T.List[complex]:  #102 (line in Coconut source)
    """The points of the lines that a curve is nearly the same as."""  #103 (line in Coconut source)
    steps = _steps(curve, tolerance)  #104 (line in Coconut source)
    return [curve[0], *(pointAt(curve, i / steps) for i in range(1, steps)), curve[-1]]  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattened)  #102 (line in Coconut source)


def sampled(curve: Curve, radius: float, tolerance: float) -> Samples:  #108 (line in Coconut source)
    """The places on a curve that a pen of some radius needs, or none if it's only a point."""  #109 (line in Coconut source)
    legs = [q - p for p, q in zip(curve, curve[1:]) if abs(q - p) > _NEAR]  #110 (line in Coconut source)
    if not legs:  #111 (line in Coconut source)
        return []  #112 (line in Coconut source)
    directions = [leg / abs(leg) for leg in legs]  #113 (line in Coconut source)
    if len(curve) == 2:  #114 (line in Coconut source)
        return [(curve[0], directions[0]), (curve[1], directions[0])]  #115 (line in Coconut source)
# (the outline of a curve that turns a lot is longer than the curve is)
    turn = sum(  #117 (line in Coconut source)
        (abs(phase(after / before)) for before, after in zip(directions, directions[1:])))  #118 (line in Coconut source)
    steps = max(_steps(curve, tolerance), _arc_steps(turn, radius, tolerance))  #120 (line in Coconut source)
    points = [curve[0], *(pointAt(curve, i / steps) for i in range(1, steps)), curve[-1]]  #121 (line in Coconut source)
    middles = [  #122 (line in Coconut source)
        moved / abs(moved) if abs(moved) > 1e-9 else directions[0]  #123 (line in Coconut source)
        for moved in (after - before for before, after in zip(points, points[2:]))]  #124 (line in Coconut source)
    return list(zip(points, [directions[0], *middles, directions[-1]]))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampled)  #108 (line in Coconut source)


def _arc_steps(angle: float, radius: float, tolerance: float) -> int:  #129 (line in Coconut source)
    """How many lines it takes to be near to an arc."""  #130 (line in Coconut source)
    return max(1, ceil(angle * sqrt(radius / (8 * tolerance))))  #131 (line in Coconut source)


# Strokes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arc_steps)  #129 (line in Coconut source)


def strokeCurves(  #137 (line in Coconut source)
    width: float, join: Join, caps: (_coconut.typing.Tuple[Cap, Cap]), curves: _coconut.typing.Iterable[Curve], tolerance: float=_TOLERANCE  #138 (line in Coconut source)
    ) -> T.List[Curve]:  #139 (line in Coconut source)
    """The lines around what a pen of some width draws, along each run of curves."""  #140 (line in Coconut source)
    return [  #141 (line in Coconut source)
        line  #142 (line in Coconut source)
        for run in subpaths(curves)  #143 (line in Coconut source)
        for line in _outline(  #144 (line in Coconut source)
            width / 2,  #145 (line in Coconut source)
            join,  #146 (line in Coconut source)
            caps,  #147 (line in Coconut source)
            [sampled(curve, width / 2, tolerance) for curve in run],  #148 (line in Coconut source)
            abs(run[-1][-1] - run[0][0]) <= _NEAR,  #149 (line in Coconut source)
            tolerance)]  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokeCurves)  #137 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _outline(  #155 (line in Coconut source)
    radius: float, join: Join, caps: (_coconut.typing.Tuple[Cap, Cap]), groups: T.List[Samples], is_closed: bool, tolerance: float  #156 (line in Coconut source)
    ) -> T.List[Curve]:  #157 (line in Coconut source)
    """What's around curves that are joined: two loops if they are one themselves, and otherwise one, that goes there and back."""  #158 (line in Coconut source)
    there = [group for group in groups if group]  #159 (line in Coconut source)
    if not there:  #160 (line in Coconut source)
        return []  #161 (line in Coconut source)
    back = [  #162 (line in Coconut source)
        [(place, -direction) for place, direction in reversed(group)]  #163 (line in Coconut source)
        for group in reversed(there)]  #164 (line in Coconut source)
    side = _coconut_partial(_side, radius, join, tolerance)  #166 (line in Coconut source)
    if is_closed:  #167 (line in Coconut source)
        return _loop(side(there, True)) + _loop(side(back, True))  #168 (line in Coconut source)
    start, end = caps  #169 (line in Coconut source)
    return _coconut_tail_call_of(_loop)([  #170 (line in Coconut source)
        *side(there, False),  #171 (line in Coconut source)
        *_cap(end, radius, tolerance, *there[-1][-1]),  #172 (line in Coconut source)
        *side(back, False),  #173 (line in Coconut source)
        *_cap(start, radius, tolerance, *back[-1][-1])])  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outline)  #155 (line in Coconut source)


def _loop(points: _coconut.typing.Sequence[complex]) -> T.List[Curve]:  #178 (line in Coconut source)
    return list(  #178 (line in Coconut source)
        zip(points, [*points[1:], points[0]]))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loop)  #178 (line in Coconut source)


def _side(  #183 (line in Coconut source)
    radius: float,  #184 (line in Coconut source)
    join: Join,  #185 (line in Coconut source)
    tolerance: float,  #186 (line in Coconut source)
    groups: T.List[Samples],  #187 (line in Coconut source)
    is_closed: bool  #188 (line in Coconut source)
    ) -> T.List[complex]:  #189 (line in Coconut source)
    """The points on the left of curves (as seen with y going down), and at the corners between them."""  #190 (line in Coconut source)
    out = -1j * radius  #191 (line in Coconut source)
    nexts = [*groups[1:], *([groups[0],] if is_closed else [])]  #192 (line in Coconut source)
    corners = [  #193 (line in Coconut source)
        _corner(join, radius, tolerance, *before[-1], after[0][1])  #194 (line in Coconut source)
        for before, after in zip(groups, nexts)]  #195 (line in Coconut source)
    return [  #197 (line in Coconut source)
        point  #198 (line in Coconut source)
        for group, corner in zip_longest(groups, corners, fillvalue=[])  #199 (line in Coconut source)
        for point in [*(place + direction * out for place, direction in group), *corner]]  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_side)  #183 (line in Coconut source)


if TYPE_CHECKING:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    def _corner(join: Join, radius: float, tolerance: float, place: complex, before: complex, after: complex) -> T.List[complex]:  #204 (line in Coconut source)
        """What's between the ends of two lines beside a place where the direction changes."""  #204 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #204 (line in Coconut source)
            if _coconut.isinstance(join, _coconut.unhandled_data_type(JoinRound, 0)[0] or JoinRound) or _coconut.isinstance(join, _coconut.unhandled_data_type(JoinMiter, 1)[0] or JoinMiter):  #204 (line in Coconut source)
                pass  #204 (line in Coconut source)
            else:  #204 (line in Coconut source)
                _coconut.match_must_be_total(join)  #204 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, JoinRound, 'JoinRound', 0)  # type: _coconut_matched_fields  #219 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, JoinMiter, 'JoinMiter', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        if (before.conjugate() * after).real > 0.9999:  #209 (line in Coconut source)
            return []  #209 (line in Coconut source)
# (it's inside of the corner)
        if (before.conjugate() * after).imag < 0:  #217 (line in Coconut source)
            return [place,]  #217 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(JoinRound, _coconut.typing.cast(JoinRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #219 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_0):  #219 (line in Coconut source)
            return _arc(place, -1j * radius * before, abs(phase(after / before)), radius, tolerance)  #220 (line in Coconut source)
        if _coconut.isinstance(join, JoinMiter):  #221 (line in Coconut source)
            limit = _coconut.fields_of(JoinMiter)(join)[0]  #221 (line in Coconut source)
            middle = (before + after) / 2  #222 (line in Coconut source)
# (the cosine of half of the angle)
            narrow = abs(middle)  #224 (line in Coconut source)
            return (  #225 (line in Coconut source)
                [place - 1j * radius * middle / narrow**2,]  #226 (line in Coconut source)
                if narrow > max(limit / max(1, limit), 0.01)  #227 (line in Coconut source)
                else [])  #228 (line in Coconut source)


        raise _coconut.NotImplementedError  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    @_coconut_tco  #204 (line in Coconut source)
    @_coconut_match_params('1 join, radius, tolerance, place, before, after', {"join": 'Join', "radius": 'float', "tolerance": 'float', "place": 'complex', "before": 'complex', "after": 'complex', "return": 'T.List[complex]'})  #205 (line in Coconut source)
    def _corner(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #204 (line in Coconut source)
        """What's between the ends of two lines beside a place where the direction changes."""  #204 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #204 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #204 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #204 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #204 (line in Coconut source)
        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #209 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #209 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_6  #209 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_7  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                before = _coconut_match_set_name_before  #209 (line in Coconut source)
                after = _coconut_match_set_name_after  #209 (line in Coconut source)
                if (before.conjugate() * after).real > 0.9999:  #209 (line in Coconut source)

                    return []  #209 (line in Coconut source)

                else:  #209 (line in Coconut source)
                    _coconut_match_check_1 = False  #209 (line in Coconut source)

        if not _coconut_match_check_1:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #211 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #211 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #211 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_temp_8  #211 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_9  #211 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_10  #211 (line in Coconut source)
                if not _coconut_match_kwargs:  #211 (line in Coconut source)
                    _coconut_match_check_1 = True  #211 (line in Coconut source)
            if _coconut_match_check_1:  #211 (line in Coconut source)
                place = _coconut_match_set_name_place  #211 (line in Coconut source)
                before = _coconut_match_set_name_before  #211 (line in Coconut source)
                after = _coconut_match_set_name_after  #211 (line in Coconut source)
                if (before.conjugate() * after).imag < 0:  #217 (line in Coconut source)

                    return [place,]  #217 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    _coconut_match_check_1 = False  #211 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("radius" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tolerance" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #219 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("radius")  #219 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tolerance")  #219 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #219 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #219 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #219 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, JoinRound):  #219 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_11, JoinRound, 'JoinRound', 0)  # type: _coconut_matched_fields  #219 (line in Coconut source)
                    _coconut_match_set_name_radius = _coconut_match_temp_12  #219 (line in Coconut source)
                    _coconut_match_set_name_tolerance = _coconut_match_temp_13  #219 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_14  #219 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_15  #219 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_16  #219 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #219 (line in Coconut source)
                        if not _coconut_match_kwargs:  #219 (line in Coconut source)
                            _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #219 (line in Coconut source)
                tolerance = _coconut_match_set_name_tolerance  #219 (line in Coconut source)
                place = _coconut_match_set_name_place  #219 (line in Coconut source)
                before = _coconut_match_set_name_before  #219 (line in Coconut source)
                after = _coconut_match_set_name_after  #219 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(place, -1j * radius * before, abs(phase(after / before)), radius, tolerance)  #220 (line in Coconut source)

        if not _coconut_match_check_1:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ("radius" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #221 (line in Coconut source)
                _coconut_match_set_name_radius = _coconut_match_args[1]  #221 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #221 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #221 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, JoinMiter):  #221 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_18, JoinMiter, 'JoinMiter', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_19  #221 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_20  #221 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_21  #221 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #221 (line in Coconut source)
                        _coconut_match_set_name_limit = _coconut_match_temp_22[0]  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_1 = True  #221 (line in Coconut source)
            if _coconut_match_check_1:  #221 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #221 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #221 (line in Coconut source)
                place = _coconut_match_set_name_place  #221 (line in Coconut source)
                before = _coconut_match_set_name_before  #221 (line in Coconut source)
                after = _coconut_match_set_name_after  #221 (line in Coconut source)

                middle = (before + after) / 2  #222 (line in Coconut source)

                narrow = abs(middle)  #224 (line in Coconut source)
                return ([place - 1j * radius * middle / narrow**2,]  #226 (line in Coconut source)
                    if narrow > max(limit / max(1, limit), 0.01)  #227 (line in Coconut source)
                    else [])  #228 (line in Coconut source)



        if _coconut_match_check_1 is False:  #204 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _corner:', _coconut_match_args, _coconut_match_kwargs)  #204 (line in Coconut source)




def _arc(  #232 (line in Coconut source)
    center: complex,  #233 (line in Coconut source)
    start: complex,  #234 (line in Coconut source)
    angle: float,  #235 (line in Coconut source)
    radius: float,  #236 (line in Coconut source)
    tolerance: float  #237 (line in Coconut source)
    ) -> T.List[complex]:  #238 (line in Coconut source)
    """The points that are between the ends of an arc."""  #239 (line in Coconut source)
    steps = _arc_steps(angle, radius, tolerance)  #240 (line in Coconut source)
    return [center + start * rect(1, angle * i / steps) for i in range(1, steps)]  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arc)  #232 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def _cap(cap: Cap, radius: float, tolerance: float, place: complex, direction: complex) -> T.List[complex]:  #244 (line in Coconut source)
        """What's at the end of a line that goes in a direction, from its left to its right."""  #244 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #244 (line in Coconut source)
            if _coconut.isinstance(cap, _coconut.unhandled_data_type(CapRound, 0)[0] or CapRound) or _coconut.isinstance(cap, _coconut.unhandled_data_type(CapStraight, 1)[0] or CapStraight):  #244 (line in Coconut source)
                pass  #244 (line in Coconut source)
            else:  #244 (line in Coconut source)
                _coconut.match_must_be_total(cap)  #244 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, CapRound, 'CapRound', 0)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, CapStraight, 'CapStraight', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(CapRound, _coconut.typing.cast(CapRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #253 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_1):  #253 (line in Coconut source)
            return _arc(place, -1j * radius * direction, 3.141592653589793, radius, tolerance)  #254 (line in Coconut source)
        if _coconut.isinstance(cap, CapStraight):  #255 (line in Coconut source)
            length = _coconut.fields_of(CapStraight)(cap)[0]  #255 (line in Coconut source)
            ahead = place + direction * radius * length  #256 (line in Coconut source)
            return (  #257 (line in Coconut source)
                [ahead - 1j * radius * direction, ahead + 1j * radius * direction]  #258 (line in Coconut source)
                if length  #259 (line in Coconut source)
                else [])  #260 (line in Coconut source)


# Dashes:


        raise _coconut.NotImplementedError  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_match_params('1 cap, radius, tolerance, place, direction', {"cap": 'Cap', "radius": 'float', "tolerance": 'float', "place": 'complex', "direction": 'complex', "return": 'T.List[complex]'})  #245 (line in Coconut source)
    def _cap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
        """What's at the end of a line that goes in a direction, from its left to its right."""  #244 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #244 (line in Coconut source)
        if not _coconut_match_check_2:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("radius" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tolerance" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("direction" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #253 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("radius")  #253 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tolerance")  #253 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #253 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("direction")  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, CapRound):  #253 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_23, CapRound, 'CapRound', 0)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    _coconut_match_set_name_radius = _coconut_match_temp_24  #253 (line in Coconut source)
                    _coconut_match_set_name_tolerance = _coconut_match_temp_25  #253 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_26  #253 (line in Coconut source)
                    _coconut_match_set_name_direction = _coconut_match_temp_27  #253 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_2 = True  #253 (line in Coconut source)
            if _coconut_match_check_2:  #253 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #253 (line in Coconut source)
                tolerance = _coconut_match_set_name_tolerance  #253 (line in Coconut source)
                place = _coconut_match_set_name_place  #253 (line in Coconut source)
                direction = _coconut_match_set_name_direction  #253 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(place, -1j * radius * direction, 3.141592653589793, radius, tolerance)  #254 (line in Coconut source)

        if not _coconut_match_check_2:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #255 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("radius" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("direction" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #255 (line in Coconut source)
                _coconut_match_set_name_radius = _coconut_match_args[1]  #255 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #255 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("direction")  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, CapStraight):  #255 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_29, CapStraight, 'CapStraight', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_30  #255 (line in Coconut source)
                    _coconut_match_set_name_direction = _coconut_match_temp_31  #255 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #255 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_32[0]  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_2 = True  #255 (line in Coconut source)
            if _coconut_match_check_2:  #255 (line in Coconut source)
                length = _coconut_match_set_name_length  #255 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #255 (line in Coconut source)
                place = _coconut_match_set_name_place  #255 (line in Coconut source)
                direction = _coconut_match_set_name_direction  #255 (line in Coconut source)

                ahead = place + direction * radius * length  #256 (line in Coconut source)
                return ([ahead - 1j * radius * direction, ahead + 1j * radius * direction]  #258 (line in Coconut source)
                    if length  #259 (line in Coconut source)
                    else [])  #260 (line in Coconut source)






        if _coconut_match_check_2 is False:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cap:', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)




def dashCurves(  #267 (line in Coconut source)
    offset: float,  #268 (line in Coconut source)
    pattern: DashPattern,  #269 (line in Coconut source)
    width: float,  #270 (line in Coconut source)
    join: Join,  #271 (line in Coconut source)
    caps: (_coconut.typing.Tuple[Cap, Cap]),  #272 (line in Coconut source)
    curves: _coconut.typing.Iterable[Curve],  #273 (line in Coconut source)
    tolerance: float=_TOLERANCE  #274 (line in Coconut source)
    ) -> T.List[T.List[Curve]]:  #275 (line in Coconut source)
    """The outlines of each dash. A pattern starts again with each run of curves."""  #276 (line in Coconut source)
    if sum(pattern) <= 0:  #277 (line in Coconut source)
        return [strokeCurves(width, join, caps, curves, tolerance),]  #278 (line in Coconut source)
    return [  #279 (line in Coconut source)
        _outline(width / 2, join, caps, groups, False, tolerance)  #280 (line in Coconut source)
        for run in subpaths(curves)  #281 (line in Coconut source)
        for groups in _dashes(offset, pattern, _polyline(run, tolerance))]  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashCurves)  #267 (line in Coconut source)


def _polyline(run: _coconut.typing.Sequence[Curve], tolerance: float) -> T.List[complex]:  #286 (line in Coconut source)
    """The points of lines that are near to joined curves, without any that are in the same place."""  #287 (line in Coconut source)
    points = [  #288 (line in Coconut source)
        run[0][0], *(point for curve in run for point in flattened(curve, tolerance)[1:])]  #289 (line in Coconut source)
    return [  #291 (line in Coconut source)
        points[0],  #292 (line in Coconut source)
        *(after for before, after in zip(points, points[1:]) if after != before)]  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_polyline)  #286 (line in Coconut source)


def _dashes(  #297 (line in Coconut source)
    offset: float,  #298 (line in Coconut source)
    pattern: DashPattern,  #299 (line in Coconut source)
    points: T.List[complex]  #300 (line in Coconut source)
    ) -> T.List[T.List[Samples]]:  #301 (line in Coconut source)
    """The parts of lines that are drawn: each is a list of the lines in it."""  #302 (line in Coconut source)
    lengths = [abs(after - before) for before, after in zip(points, points[1:])]  #303 (line in Coconut source)
    if not lengths:  #304 (line in Coconut source)
        return []  #305 (line in Coconut source)
    along = (list)(scan((_coconut.operator.add), lengths, 0.0))  #306 (line in Coconut source)
    total = along[-1]  #307 (line in Coconut source)
# (a pattern with an odd number of lengths is the other way around the second time)
    whole = [*pattern, *pattern] if len(pattern) % 2 else list(pattern)  #309 (line in Coconut source)
    edges = scan((_coconut.operator.add), cycle(whole), -(offset % sum(whole)))  #310 (line in Coconut source)
# (every second length is a gap)
    dashes = zip(*[iter(edges),] * 2)  #312 (line in Coconut source)
    return [  #313 (line in Coconut source)
        _between(points, along, max(start, 0.0), min(end, total))  #314 (line in Coconut source)
        for start, end in takewhile(lambda dash: dash[0] < total, dashes)  #315 (line in Coconut source)
        if end >= 0]  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dashes)  #297 (line in Coconut source)


def _between(  #320 (line in Coconut source)
    points: T.List[complex],  #321 (line in Coconut source)
    along: T.List[float],  #322 (line in Coconut source)
    start: float,  #323 (line in Coconut source)
    end: float  #324 (line in Coconut source)
    ) -> T.List[Samples]:  #325 (line in Coconut source)
    """The part of some lines that's between two distances."""  #326 (line in Coconut source)
    first = max(0, min(bisect_right(along, start) - 1, len(points) - 2))  #327 (line in Coconut source)
    last = max(first, min(bisect_left(along, end) - 1, len(points) - 2))  #328 (line in Coconut source)

    def place(i: int, distance: float) -> complex:  #330 (line in Coconut source)
        size = along[i + 1] - along[i]  #331 (line in Coconut source)
        return points[i] + (points[i + 1] - points[i]) * ((distance - along[i]) / size)  #332 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(place, None, lambda: {"int": lambda: int, "float": lambda: float, "complex": lambda: complex})  #330 (line in Coconut source)


    corners = [place(first, start), *points[first + 1:last + 1], place(last, end)]  #334 (line in Coconut source)
    return [  #335 (line in Coconut source)
        [(one, direction), (other, direction)]  #336 (line in Coconut source)
        for i, (one, other) in enumerate(zip(corners, corners[1:]), first)  #337 (line in Coconut source)
        for direction in [(points[i + 1] - points[i]) / (along[i + 1] - along[i]),]]  #338 (line in Coconut source)


# For shapes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #320 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def strokize(width: StrokeWidth, join: Join, caps: (_coconut.typing.Tuple[Cap, Cap]), shape: Shape) -> T.List[Primitive]:  #345 (line in Coconut source)
    """
    strokize :: Geometry geom => StrokeWidth -> Join -> (Cap, Cap) -> geom -> [Primitive]
    -- what's around the shape that a pen of some width draws, to be filled
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(primitivesOf)(strokeCurves(width, join, caps, curvesOf(toPrimitives(shape))))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokize)  #345 (line in Coconut source)


def dashedStrokize(  #353 (line in Coconut source)
    offset: float, pattern: DashPattern, width: StrokeWidth, join: Join, caps: (_coconut.typing.Tuple[Cap, Cap]), shape: Shape  #354 (line in Coconut source)
    ) -> T.List[T.List[Primitive]]:  #355 (line in Coconut source)
    """
    dashedStrokize
        :: Geometry geom
        => Float -> DashPattern -> StrokeWidth -> Join -> (Cap, Cap) -> geom -> [[Primitive]]
    -- what's around each dash. The pattern starts at an offset
    """  #361 (line in Coconut source)
    return [  #362 (line in Coconut source)
        primitivesOf(dash)  #363 (line in Coconut source)
        for dash in dashCurves(  #364 (line in Coconut source)
            offset, pattern, width, join, caps, curvesOf(toPrimitives(shape)))]  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashedStrokize)  #353 (line in Coconut source)


def approximatePathLength(path: Path) -> float:  #370 (line in Coconut source)
    """
    approximatePathLength :: Path -> Float
    """  #373 (line in Coconut source)
    return sum(  #374 (line in Coconut source)
        (abs(after - before)  #375 (line in Coconut source)
        for curve in curvesOf(toPrimitives(path))  #376 (line in Coconut source)
        for points in [flattened(curve),]  #377 (line in Coconut source)
        for before, after in zip(points, points[1:])))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(approximatePathLength)  #370 (line in Coconut source)


__all__ = [  #382 (line in Coconut source)
    "Curve",  #383 (line in Coconut source)
    "Samples",  #384 (line in Coconut source)
    "StrokeWidth",  #385 (line in Coconut source)
    "curvesOf",  #386 (line in Coconut source)
    "primitivesOf",  #387 (line in Coconut source)
    "subpaths",  #388 (line in Coconut source)
    "pointAt",  #389 (line in Coconut source)
    "flattened",  #390 (line in Coconut source)
    "sampled",  #391 (line in Coconut source)
    "strokeCurves",  #392 (line in Coconut source)
    "dashCurves",  #393 (line in Coconut source)
    "strokize",  #394 (line in Coconut source)
    "dashedStrokize",  #395 (line in Coconut source)
    "approximatePathLength"]  #396 (line in Coconut source)
