#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd4687b63

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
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

        _coconut.must_not_be_text(_coconut.matched_text((curve,)))  #85 (line in Coconut source)
        if _coconut.isinstance(curve, _coconut.abc.Sequence) and not _coconut.isinstance(curve, (_coconut.str, _coconut.bytes)) and _coconut.len(curve) == 2:  #85 (line in Coconut source)
            _coconut_case_a_0 = curve[0]  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)
            _coconut_case_b_0 = curve[1]  # pyright: ignore[reportGeneralTypeIssues]  #85 (line in Coconut source)
            return _coconut_case_a_0 + (_coconut_case_b_0 - _coconut_case_a_0) * t  #85 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((curve,)))  #86 (line in Coconut source)
        if _coconut.isinstance(curve, _coconut.abc.Sequence) and not _coconut.isinstance(curve, (_coconut.str, _coconut.bytes)) and _coconut.len(curve) == 3:  #86 (line in Coconut source)
            _coconut_case_a_1 = curve[0]  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
            _coconut_case_b_1 = curve[1]  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
            _coconut_case_c_0 = curve[2]  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
            return _coconut_case_a_1 + t * (2 * (_coconut_case_b_1 - _coconut_case_a_1) + t * (_coconut_case_a_1 - 2 * _coconut_case_b_1 + _coconut_case_c_0))  #86 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((curve,)))  #87 (line in Coconut source)
        if _coconut.isinstance(curve, _coconut.abc.Sequence) and not _coconut.isinstance(curve, (_coconut.str, _coconut.bytes)) and _coconut.len(curve) == 4:  #87 (line in Coconut source)
            _coconut_case_a_2 = curve[0]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            _coconut_case_b_2 = curve[1]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            _coconut_case_c_1 = curve[2]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            d = curve[3]  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
            return _coconut_case_a_2 + t * (  #87 (line in Coconut source)
                3 * (_coconut_case_b_2 - _coconut_case_a_2)  #88 (line in Coconut source)
                + t * (  #87 (line in Coconut source)
                3 * (_coconut_case_a_2 - 2 * _coconut_case_b_2 + _coconut_case_c_1) + t * (d - 3 * _coconut_case_c_1 + 3 * _coconut_case_b_2 - _coconut_case_a_2)))  #88 (line in Coconut source)
        _coconut_case_curve_0 = _coconut_sentinel  #90 (line in Coconut source)
        raise ValueError(f"not a curve: {_coconut_case_curve_0!r}")  #91 (line in Coconut source)


else:  #82 (line in Coconut source)
    @_coconut_match_params('0 curve, t', {"curve": 'Curve', "t": 'float', "return": 'complex'})  #82 (line in Coconut source)
    def pointAt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """Where a curve is at a time from 0 to 1."""  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if not TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #85 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #85 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #85 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #85 (line in Coconut source)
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
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((a, b), t)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)

                    return a + (b - a) * t  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #86 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #86 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 3):  #86 (line in Coconut source)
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
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((a, b, c), t)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)

                    return a + t * (2 * (b - a) + t * (a - 2 * b + c))  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 4:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #87 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #87 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 4):  #87 (line in Coconut source)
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
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((a, b, c, d), t)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #87 (line in Coconut source)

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
            raise _coconut_FunctionMatchError('case def pointAt', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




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
    width: float,  #138 (line in Coconut source)
    join: Join,  #139 (line in Coconut source)
    caps: (_coconut.typing.Tuple[Cap, Cap]),  #140 (line in Coconut source)
    curves: _coconut.typing.Iterable[Curve],  #141 (line in Coconut source)
    tolerance: float=_TOLERANCE  #142 (line in Coconut source)
    ) -> T.List[Curve]:  #143 (line in Coconut source)
    """The lines around what a pen of some width draws, along each run of curves."""  #144 (line in Coconut source)
    return [  #145 (line in Coconut source)
        line  #146 (line in Coconut source)
        for run in subpaths(curves)  #147 (line in Coconut source)
        for line in _outline(  #148 (line in Coconut source)
            width / 2,  #149 (line in Coconut source)
            join,  #150 (line in Coconut source)
            caps,  #151 (line in Coconut source)
            [sampled(curve, width / 2, tolerance) for curve in run],  #152 (line in Coconut source)
            abs(run[-1][-1] - run[0][0]) <= _NEAR,  #153 (line in Coconut source)
            tolerance)]  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokeCurves)  #137 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _outline(  #159 (line in Coconut source)
    radius: float,  #160 (line in Coconut source)
    join: Join,  #161 (line in Coconut source)
    caps: (_coconut.typing.Tuple[Cap, Cap]),  #162 (line in Coconut source)
    groups: T.List[Samples],  #163 (line in Coconut source)
    is_closed: bool,  #164 (line in Coconut source)
    tolerance: float  #165 (line in Coconut source)
    ) -> T.List[Curve]:  #166 (line in Coconut source)
    """What's around curves that are joined: two loops if they are one themselves, and otherwise one, that goes there and back."""  #167 (line in Coconut source)
    there = [group for group in groups if group]  #168 (line in Coconut source)
    if not there:  #169 (line in Coconut source)
        return []  #170 (line in Coconut source)
    back = [  #171 (line in Coconut source)
        [(place, -direction) for place, direction in reversed(group)]  #172 (line in Coconut source)
        for group in reversed(there)]  #173 (line in Coconut source)
    side = _coconut_partial(_side, radius, join, tolerance)  #175 (line in Coconut source)
    if is_closed:  #176 (line in Coconut source)
        return _loop(side(there, True)) + _loop(side(back, True))  #177 (line in Coconut source)
    start, end = caps  #178 (line in Coconut source)
    return _coconut_tail_call_of(_loop)([  #179 (line in Coconut source)
        *side(there, False),  #180 (line in Coconut source)
        *_cap(end, radius, tolerance, *there[-1][-1]),  #181 (line in Coconut source)
        *side(back, False),  #182 (line in Coconut source)
        *_cap(start, radius, tolerance, *back[-1][-1])])  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outline)  #159 (line in Coconut source)


def _loop(points: _coconut.typing.Sequence[complex]) -> T.List[Curve]:  #187 (line in Coconut source)
    return list(  #187 (line in Coconut source)
        zip(points, [*points[1:], points[0]]))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loop)  #187 (line in Coconut source)


def _side(  #192 (line in Coconut source)
    radius: float,  #193 (line in Coconut source)
    join: Join,  #194 (line in Coconut source)
    tolerance: float,  #195 (line in Coconut source)
    groups: T.List[Samples],  #196 (line in Coconut source)
    is_closed: bool  #197 (line in Coconut source)
    ) -> T.List[complex]:  #198 (line in Coconut source)
    """The points on the left of curves (as seen with y going down), and at the corners between them."""  #199 (line in Coconut source)
    out = -1j * radius  #200 (line in Coconut source)
    nexts = [*groups[1:], *([groups[0],] if is_closed else [])]  #201 (line in Coconut source)
    corners = [  #202 (line in Coconut source)
        _corner(join, radius, tolerance, *before[-1], after[0][1])  #203 (line in Coconut source)
        for before, after in zip(groups, nexts)]  #204 (line in Coconut source)
    return [  #206 (line in Coconut source)
        point  #207 (line in Coconut source)
        for group, corner in zip_longest(groups, corners, fillvalue=[])  #208 (line in Coconut source)
        for point in [*(place + direction * out for place, direction in group), *corner]]  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_side)  #192 (line in Coconut source)


if TYPE_CHECKING:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def _corner(join: Join, radius: float, tolerance: float, place: complex, before: complex, after: complex) -> T.List[complex]:  #213 (line in Coconut source)
        """What's between the ends of two lines beside a place where the direction changes."""  #213 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #213 (line in Coconut source)
            if _coconut.isinstance(join, _coconut.unhandled_data_type(JoinRound, 0)[0] or JoinRound) or _coconut.isinstance(join, _coconut.unhandled_data_type(JoinMiter, 1)[0] or JoinMiter):  #213 (line in Coconut source)
                pass  #213 (line in Coconut source)
            else:  #213 (line in Coconut source)
                _coconut.match_must_be_total(join)  #213 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, JoinRound, 'JoinRound', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, JoinMiter, 'JoinMiter', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        if (before.conjugate() * after).real > 0.9999:  #225 (line in Coconut source)
            return []  #225 (line in Coconut source)
        # (it's inside of the corner)
        if (before.conjugate() * after).imag < 0:  #234 (line in Coconut source)
            return [place,]  #234 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(JoinRound, _coconut.typing.cast(JoinRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #236 (line in Coconut source)
        if _coconut.is_instance(join, _coconut_case_instance_0):  #236 (line in Coconut source)
            return _arc(place, -1j * radius * before, abs(phase(after / before)), radius, tolerance)  #237 (line in Coconut source)
        if _coconut.isinstance(join, JoinMiter):  #238 (line in Coconut source)
            limit = _coconut.data_fields_tuple(_coconut.fields_of(JoinMiter)(join))[0]  #238 (line in Coconut source)
            middle = (before + after) / 2  #239 (line in Coconut source)
            # (the cosine of half of the angle)
            narrow = abs(middle)  #241 (line in Coconut source)
            return (  #242 (line in Coconut source)
                [place - 1j * radius * middle / narrow**2,]  #243 (line in Coconut source)
                if narrow > max(limit / max(1, limit), 0.01)  #244 (line in Coconut source)
                else [])  #245 (line in Coconut source)


        raise _coconut.NotImplementedError  #213 (line in Coconut source)
else:  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    @_coconut_match_params('1 join, radius, tolerance, place, before, after', {"join": 'Join', "radius": 'float', "tolerance": 'float', "place": 'complex', "before": 'complex', "after": 'complex', "return": 'T.List[complex]'})  #213 (line in Coconut source)
    def _corner(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
        """What's between the ends of two lines beside a place where the direction changes."""  #213 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #213 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #213 (line in Coconut source)
        if not _coconut_match_check_1:  #225 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #225 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #225 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_6  #225 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_7  #225 (line in Coconut source)
                if not _coconut_match_kwargs:  #225 (line in Coconut source)
                    _coconut_match_check_1 = True  #225 (line in Coconut source)
            if _coconut_match_check_1:  #225 (line in Coconut source)
                before = _coconut_match_set_name_before  #225 (line in Coconut source)
                after = _coconut_match_set_name_after  #225 (line in Coconut source)
                if (before.conjugate() * after).real > 0.9999:  #225 (line in Coconut source)

                    return []  #225 (line in Coconut source)

                else:  #225 (line in Coconut source)
                    _coconut_match_check_1 = False  #225 (line in Coconut source)

        if not _coconut_match_check_1:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #227 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #227 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #227 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_temp_8  #227 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_9  #227 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_10  #227 (line in Coconut source)
                if not _coconut_match_kwargs:  #227 (line in Coconut source)
                    _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)
                place = _coconut_match_set_name_place  #227 (line in Coconut source)
                before = _coconut_match_set_name_before  #227 (line in Coconut source)
                after = _coconut_match_set_name_after  #227 (line in Coconut source)
                if (before.conjugate() * after).imag < 0:  #234 (line in Coconut source)

                    return [place,]  #234 (line in Coconut source)
                else:  #234 (line in Coconut source)
                    _coconut_match_check_1 = False  #227 (line in Coconut source)

        if not _coconut_match_check_1:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("radius" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tolerance" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("radius")  #236 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tolerance")  #236 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #236 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #236 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, JoinRound if TYPE_CHECKING or _coconut_type(JoinRound) is _coconut_type else _coconut_checkable(JoinRound)):  #236 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_11, JoinRound, 'JoinRound', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    _coconut_match_set_name_radius = _coconut_match_temp_12  #236 (line in Coconut source)
                    _coconut_match_set_name_tolerance = _coconut_match_temp_13  #236 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_14  #236 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_15  #236 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_16  #236 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_1 = True  #236 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #236 (line in Coconut source)
                        _coconut_match_check_1 = None  #236 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, JoinRound, 'JoinRound', 0, ())  #236 (line in Coconut source)
            if _coconut_match_check_1:  #236 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #236 (line in Coconut source)
                tolerance = _coconut_match_set_name_tolerance  #236 (line in Coconut source)
                place = _coconut_match_set_name_place  #236 (line in Coconut source)
                before = _coconut_match_set_name_before  #236 (line in Coconut source)
                after = _coconut_match_set_name_after  #236 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(place, -1j * radius * before, abs(phase(after / before)), radius, tolerance)  #237 (line in Coconut source)

        if not _coconut_match_check_1:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ("radius" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #238 (line in Coconut source)
                _coconut_match_set_name_radius = _coconut_match_args[1]  #238 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #238 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #238 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, JoinMiter if TYPE_CHECKING or _coconut_type(JoinMiter) is _coconut_type else _coconut_checkable(JoinMiter)):  #238 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_18, JoinMiter, 'JoinMiter', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_19  #238 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_20  #238 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_21  #238 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_limit = _coconut_match_temp_22[0]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_1 = True  #238 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #238 (line in Coconut source)
                        _coconut_match_check_1 = None  #238 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, JoinMiter, 'JoinMiter', 1, ())  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #238 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #238 (line in Coconut source)
                place = _coconut_match_set_name_place  #238 (line in Coconut source)
                before = _coconut_match_set_name_before  #238 (line in Coconut source)
                after = _coconut_match_set_name_after  #238 (line in Coconut source)

                middle = (before + after) / 2  #239 (line in Coconut source)

                narrow = abs(middle)  #241 (line in Coconut source)
                return ([place - 1j * radius * middle / narrow**2,]  #243 (line in Coconut source)
                    if narrow > max(limit / max(1, limit), 0.01)  #244 (line in Coconut source)
                    else [])  #245 (line in Coconut source)



        if not _coconut_match_check_1:  #213 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _corner', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #213 (line in Coconut source)




def _arc(  #249 (line in Coconut source)
    center: complex,  #250 (line in Coconut source)
    start: complex,  #251 (line in Coconut source)
    angle: float,  #252 (line in Coconut source)
    radius: float,  #253 (line in Coconut source)
    tolerance: float  #254 (line in Coconut source)
    ) -> T.List[complex]:  #255 (line in Coconut source)
    """The points that are between the ends of an arc."""  #256 (line in Coconut source)
    steps = _arc_steps(angle, radius, tolerance)  #257 (line in Coconut source)
    return [center + start * rect(1, angle * i / steps) for i in range(1, steps)]  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arc)  #249 (line in Coconut source)


if TYPE_CHECKING:  #261 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    def _cap(cap: Cap, radius: float, tolerance: float, place: complex, direction: complex) -> T.List[complex]:  #261 (line in Coconut source)
        """What's at the end of a line that goes in a direction, from its left to its right."""  #261 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #261 (line in Coconut source)
            if _coconut.isinstance(cap, _coconut.unhandled_data_type(CapRound, 0)[0] or CapRound) or _coconut.isinstance(cap, _coconut.unhandled_data_type(CapStraight, 1)[0] or CapStraight):  #261 (line in Coconut source)
                pass  #261 (line in Coconut source)
            else:  #261 (line in Coconut source)
                _coconut.match_must_be_total(cap)  #261 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, CapRound, 'CapRound', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, CapStraight, 'CapStraight', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(CapRound, _coconut.typing.cast(CapRound, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #270 (line in Coconut source)
        if _coconut.is_instance(cap, _coconut_case_instance_1):  #270 (line in Coconut source)
            return _arc(place, -1j * radius * direction, 3.141592653589793, radius, tolerance)  #271 (line in Coconut source)
        if _coconut.isinstance(cap, CapStraight):  #272 (line in Coconut source)
            length = _coconut.data_fields_tuple(_coconut.fields_of(CapStraight)(cap))[0]  #272 (line in Coconut source)
            ahead = place + direction * radius * length  #273 (line in Coconut source)
            return (  #274 (line in Coconut source)
                [ahead - 1j * radius * direction, ahead + 1j * radius * direction]  #275 (line in Coconut source)
                if length  #276 (line in Coconut source)
                else [])  #277 (line in Coconut source)


        # Dashes:


        raise _coconut.NotImplementedError  #261 (line in Coconut source)
else:  #261 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    @_coconut_match_params('1 cap, radius, tolerance, place, direction', {"cap": 'Cap', "radius": 'float', "tolerance": 'float', "place": 'complex', "direction": 'complex', "return": 'T.List[complex]'})  #261 (line in Coconut source)
    def _cap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #261 (line in Coconut source)
        """What's at the end of a line that goes in a direction, from its left to its right."""  #261 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #261 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #261 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #261 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #261 (line in Coconut source)
        if not _coconut_match_check_2:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("radius" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tolerance" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("direction" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #270 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("radius")  #270 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tolerance")  #270 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #270 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("direction")  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, CapRound if TYPE_CHECKING or _coconut_type(CapRound) is _coconut_type else _coconut_checkable(CapRound)):  #270 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_23, CapRound, 'CapRound', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    _coconut_match_set_name_radius = _coconut_match_temp_24  #270 (line in Coconut source)
                    _coconut_match_set_name_tolerance = _coconut_match_temp_25  #270 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_26  #270 (line in Coconut source)
                    _coconut_match_set_name_direction = _coconut_match_temp_27  #270 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_2 = True  #270 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #270 (line in Coconut source)
                        _coconut_match_check_2 = None  #270 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_23, CapRound, 'CapRound', 0, ())  #270 (line in Coconut source)
            if _coconut_match_check_2:  #270 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #270 (line in Coconut source)
                tolerance = _coconut_match_set_name_tolerance  #270 (line in Coconut source)
                place = _coconut_match_set_name_place  #270 (line in Coconut source)
                direction = _coconut_match_set_name_direction  #270 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(place, -1j * radius * direction, 3.141592653589793, radius, tolerance)  #271 (line in Coconut source)

        if not _coconut_match_check_2:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("radius" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("direction" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #272 (line in Coconut source)
                _coconut_match_set_name_radius = _coconut_match_args[1]  #272 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #272 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("direction")  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, CapStraight if TYPE_CHECKING or _coconut_type(CapStraight) is _coconut_type else _coconut_checkable(CapStraight)):  #272 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_29, CapStraight, 'CapStraight', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_30  #272 (line in Coconut source)
                    _coconut_match_set_name_direction = _coconut_match_temp_31  #272 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #272 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_32[0]  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_2 = True  #272 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #272 (line in Coconut source)
                        _coconut_match_check_2 = None  #272 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_29, CapStraight, 'CapStraight', 1, ())  #272 (line in Coconut source)
            if _coconut_match_check_2:  #272 (line in Coconut source)
                length = _coconut_match_set_name_length  #272 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #272 (line in Coconut source)
                place = _coconut_match_set_name_place  #272 (line in Coconut source)
                direction = _coconut_match_set_name_direction  #272 (line in Coconut source)

                ahead = place + direction * radius * length  #273 (line in Coconut source)
                return ([ahead - 1j * radius * direction, ahead + 1j * radius * direction]  #275 (line in Coconut source)
                    if length  #276 (line in Coconut source)
                    else [])  #277 (line in Coconut source)






        if not _coconut_match_check_2:  #261 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cap', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #261 (line in Coconut source)




def dashCurves(  #284 (line in Coconut source)
    offset: float,  #285 (line in Coconut source)
    pattern: DashPattern,  #286 (line in Coconut source)
    width: float,  #287 (line in Coconut source)
    join: Join,  #288 (line in Coconut source)
    caps: (_coconut.typing.Tuple[Cap, Cap]),  #289 (line in Coconut source)
    curves: _coconut.typing.Iterable[Curve],  #290 (line in Coconut source)
    tolerance: float=_TOLERANCE  #291 (line in Coconut source)
    ) -> T.List[T.List[Curve]]:  #292 (line in Coconut source)
    """The outlines of each dash. A pattern starts again with each run of curves."""  #293 (line in Coconut source)
    if sum(pattern) <= 0:  #294 (line in Coconut source)
        return [strokeCurves(width, join, caps, curves, tolerance),]  #295 (line in Coconut source)
    return [  #296 (line in Coconut source)
        _outline(width / 2, join, caps, groups, False, tolerance)  #297 (line in Coconut source)
        for run in subpaths(curves)  #298 (line in Coconut source)
        for groups in _dashes(offset, pattern, _polyline(run, tolerance))]  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashCurves)  #284 (line in Coconut source)


def _polyline(run: _coconut.typing.Sequence[Curve], tolerance: float) -> T.List[complex]:  #303 (line in Coconut source)
    """The points of lines that are near to joined curves, without any that are in the same place."""  #304 (line in Coconut source)
    points = [  #305 (line in Coconut source)
        run[0][0], *(point for curve in run for point in flattened(curve, tolerance)[1:])]  #306 (line in Coconut source)
    return [  #308 (line in Coconut source)
        points[0],  #309 (line in Coconut source)
        *(after for before, after in zip(points, points[1:]) if after != before)]  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_polyline)  #303 (line in Coconut source)


def _dashes(  #314 (line in Coconut source)
    offset: float,  #315 (line in Coconut source)
    pattern: DashPattern,  #316 (line in Coconut source)
    points: T.List[complex]  #317 (line in Coconut source)
    ) -> T.List[T.List[Samples]]:  #318 (line in Coconut source)
    """The parts of lines that are drawn: each is a list of the lines in it."""  #319 (line in Coconut source)
    lengths = [abs(after - before) for before, after in zip(points, points[1:])]  #320 (line in Coconut source)
    if not lengths:  #321 (line in Coconut source)
        return []  #322 (line in Coconut source)
    along = (list)(scan((_coconut.operator.add), lengths, 0.0))  #323 (line in Coconut source)
    total = along[-1]  #324 (line in Coconut source)
    # (a pattern with an odd number of lengths is the other way around the second time)
    whole = [*pattern, *pattern] if len(pattern) % 2 else list(pattern)  #326 (line in Coconut source)
    edges = scan((_coconut.operator.add), cycle(whole), -(offset % sum(whole)))  #327 (line in Coconut source)
    # (every second length is a gap)
    dashes = zip(*[iter(edges),] * 2)  #329 (line in Coconut source)
    return [  #330 (line in Coconut source)
        _between(points, along, max(start, 0.0), min(end, total))  #331 (line in Coconut source)
        for start, end in takewhile(lambda dash: dash[0] < total, dashes)  #332 (line in Coconut source)
        if end >= 0]  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dashes)  #314 (line in Coconut source)


def _between(  #337 (line in Coconut source)
    points: T.List[complex],  #338 (line in Coconut source)
    along: T.List[float],  #339 (line in Coconut source)
    start: float,  #340 (line in Coconut source)
    end: float  #341 (line in Coconut source)
    ) -> T.List[Samples]:  #342 (line in Coconut source)
    """The part of some lines that's between two distances."""  #343 (line in Coconut source)
    first = max(0, min(bisect_right(along, start) - 1, len(points) - 2))  #344 (line in Coconut source)
    last = max(first, min(bisect_left(along, end) - 1, len(points) - 2))  #345 (line in Coconut source)

    def place(i: int, distance: float) -> complex:  #347 (line in Coconut source)
        size = along[i + 1] - along[i]  #348 (line in Coconut source)
        return points[i] + (points[i + 1] - points[i]) * ((distance - along[i]) / size)  #349 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(place, None, lambda: {"int": lambda: int, "float": lambda: float, "complex": lambda: complex})  #347 (line in Coconut source)


    corners = [place(first, start), *points[first + 1:last + 1], place(last, end)]  #351 (line in Coconut source)
    return [  #352 (line in Coconut source)
        [(one, direction), (other, direction)]  #353 (line in Coconut source)
        for i, (one, other) in enumerate(zip(corners, corners[1:]), first)  #354 (line in Coconut source)
        for direction in [(points[i + 1] - points[i]) / (along[i + 1] - along[i]),]]  #355 (line in Coconut source)


# For shapes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #337 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def strokize(  #362 (line in Coconut source)
    width: StrokeWidth,  #363 (line in Coconut source)
    join: Join,  #364 (line in Coconut source)
    caps: (_coconut.typing.Tuple[Cap, Cap]),  #365 (line in Coconut source)
    shape: Shape  #366 (line in Coconut source)
    ) -> T.List[Primitive]:  #367 (line in Coconut source)
    """
    strokize :: Geometry geom => StrokeWidth -> Join -> (Cap, Cap) -> geom -> [Primitive]
    -- what's around the shape that a pen of some width draws, to be filled
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(primitivesOf)(strokeCurves(width, join, caps, curvesOf(toPrimitives(shape))))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokize)  #362 (line in Coconut source)


def dashedStrokize(  #375 (line in Coconut source)
    offset: float,  #376 (line in Coconut source)
    pattern: DashPattern,  #377 (line in Coconut source)
    width: StrokeWidth,  #378 (line in Coconut source)
    join: Join,  #379 (line in Coconut source)
    caps: (_coconut.typing.Tuple[Cap, Cap]),  #380 (line in Coconut source)
    shape: Shape  #381 (line in Coconut source)
    ) -> T.List[T.List[Primitive]]:  #382 (line in Coconut source)
    """
    dashedStrokize
        :: Geometry geom
        => Float -> DashPattern -> StrokeWidth -> Join -> (Cap, Cap) -> geom -> [[Primitive]]
    -- what's around each dash. The pattern starts at an offset
    """  #388 (line in Coconut source)
    return [  #389 (line in Coconut source)
        primitivesOf(dash)  #390 (line in Coconut source)
        for dash in dashCurves(  #391 (line in Coconut source)
            offset, pattern, width, join, caps, curvesOf(toPrimitives(shape)))]  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashedStrokize)  #375 (line in Coconut source)


def approximatePathLength(path: Path) -> float:  #397 (line in Coconut source)
    """
    approximatePathLength :: Path -> Float
    """  #400 (line in Coconut source)
    return sum(  #401 (line in Coconut source)
        (abs(after - before)  #402 (line in Coconut source)
        for curve in curvesOf(toPrimitives(path))  #403 (line in Coconut source)
        for points in [flattened(curve),]  #404 (line in Coconut source)
        for before, after in zip(points, points[1:])))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(approximatePathLength)  #397 (line in Coconut source)


__all__ = [  #409 (line in Coconut source)
    "Curve",  #410 (line in Coconut source)
    "Samples",  #411 (line in Coconut source)
    "StrokeWidth",  #412 (line in Coconut source)
    "curvesOf",  #413 (line in Coconut source)
    "primitivesOf",  #414 (line in Coconut source)
    "subpaths",  #415 (line in Coconut source)
    "pointAt",  #416 (line in Coconut source)
    "flattened",  #417 (line in Coconut source)
    "sampled",  #418 (line in Coconut source)
    "strokeCurves",  #419 (line in Coconut source)
    "dashCurves",  #420 (line in Coconut source)
    "strokize",  #421 (line in Coconut source)
    "dashedStrokize",  #422 (line in Coconut source)
    "approximatePathLength"]  #423 (line in Coconut source)
