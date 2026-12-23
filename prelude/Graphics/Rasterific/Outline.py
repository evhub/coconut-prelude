#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x84816d51

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
    return [_PRIMITIVES[len(curve)](*(V2(point.real, point.imag) for point in curve)) for curve in curves]  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(primitivesOf)  #53 (line in Coconut source)


_PRIMITIVES: T.Mapping[int, T.Any] = frozendict({2: Line, 3: Bezier, 4: CubicBezier})  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


def subpaths(curves: _coconut.typing.Iterable[Curve]) -> T.List[T.List[Curve]]:  #61 (line in Coconut source)
    """The runs of curves that each start where the one before them ends."""  #62 (line in Coconut source)
    all_ = list(curves)  #63 (line in Coconut source)
    breaks = [i for i, (one, other) in enumerate(zip(all_, all_[1:]), 1) if abs(other[0] - one[-1]) > _NEAR]  #64 (line in Coconut source)
    return [all_[start:end] for start, end in zip([0, *breaks], [*breaks, len(all_)]) if start < end]  #65 (line in Coconut source)


# From curves to lines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(subpaths)  #61 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    def pointAt(curve: Curve, t: float) -> complex:  #71 (line in Coconut source)
        """Where a curve is at a time from 0 to 1."""  #71 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    @_coconut_match_params('0 curve, t', {"curve": 'Curve', "t": 'float', "return": 'complex'})  #71 (line in Coconut source)
    def pointAt(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """Where a curve is at a time from 0 to 1."""  #71 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        if TYPE_CHECKING:  #71 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #71 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #74 (line in Coconut source)
                a = _coconut_sentinel  #74 (line in Coconut source)
                b = _coconut_sentinel  #74 (line in Coconut source)
                t = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #74 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #74 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_0[0]  #74 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_0[1]  #74 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_1  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                a = _coconut_match_set_name_a  #74 (line in Coconut source)
                b = _coconut_match_set_name_b  #74 (line in Coconut source)
                t = _coconut_match_set_name_t  #74 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #74 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pointAt:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)

                return a + (b - a) * t  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if not TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #75 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
                if TYPE_CHECKING:  #75 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #75 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #75 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #75 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #75 (line in Coconut source)
                    a = _coconut_sentinel  #75 (line in Coconut source)
                    b = _coconut_sentinel  #75 (line in Coconut source)
                    c = _coconut_sentinel  #75 (line in Coconut source)
                    t = _coconut_sentinel  #75 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #75 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #75 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 3):  #75 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_2[0]  #75 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_2[1]  #75 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_2[2]  #75 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_3  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_0 = True  #75 (line in Coconut source)
                if _coconut_match_check_0:  #75 (line in Coconut source)
                    a = _coconut_match_set_name_a  #75 (line in Coconut source)
                    b = _coconut_match_set_name_b  #75 (line in Coconut source)
                    c = _coconut_match_set_name_c  #75 (line in Coconut source)
                    t = _coconut_match_set_name_t  #75 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #75 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pointAt:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)

                    return a + t * (2 * (b - a) + t * (a - 2 * b + c))  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 4:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                if TYPE_CHECKING:  #76 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #76 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_sentinel  #76 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_sentinel  #76 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #76 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #76 (line in Coconut source)
                    a = _coconut_sentinel  #76 (line in Coconut source)
                    b = _coconut_sentinel  #76 (line in Coconut source)
                    c = _coconut_sentinel  #76 (line in Coconut source)
                    d = _coconut_sentinel  #76 (line in Coconut source)
                    t = _coconut_sentinel  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #76 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 4):  #76 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_4[0]  #76 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_4[1]  #76 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_4[2]  #76 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_4[3]  #76 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_5  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    a = _coconut_match_set_name_a  #76 (line in Coconut source)
                    b = _coconut_match_set_name_b  #76 (line in Coconut source)
                    c = _coconut_match_set_name_c  #76 (line in Coconut source)
                    d = _coconut_match_set_name_d  #76 (line in Coconut source)
                    t = _coconut_match_set_name_t  #76 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #76 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def pointAt:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)

                    return a + t * (3 * (b - a) + t * (3 * (a - 2 * b + c) + t * (d - 3 * c + 3 * b - a)))  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                _coconut_match_set_name_curve = _coconut_sentinel  #77 (line in Coconut source)
                curve = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("curve" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                _coconut_match_set_name_curve = _coconut_match_args[0]  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                curve = _coconut_match_set_name_curve  #77 (line in Coconut source)

                raise ValueError(f"not a curve: {curve!r}")  #78 (line in Coconut source)



        if _coconut_match_check_0 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pointAt:', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




def _steps(curve: Curve, tolerance: float) -> int:  #81 (line in Coconut source)
    """How many lines it takes to be as near to a curve as that."""  #82 (line in Coconut source)
    if len(curve) == 2:  #83 (line in Coconut source)
        return 1  #84 (line in Coconut source)
    bends = max((abs(a - 2 * b + c) for a, b, c in zip(curve, curve[1:], curve[2:])))  #85 (line in Coconut source)
    return max(1, ceil(sqrt(bends * (0.25 if len(curve) == 3 else 0.75) / tolerance)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_steps)  #81 (line in Coconut source)


def flattened(curve: Curve, tolerance: float=_TOLERANCE) -> T.List[complex]:  #89 (line in Coconut source)
    """The points of the lines that a curve is nearly the same as."""  #90 (line in Coconut source)
    steps = _steps(curve, tolerance)  #91 (line in Coconut source)
    return [curve[0], *(pointAt(curve, i / steps) for i in range(1, steps)), curve[-1]]  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flattened)  #89 (line in Coconut source)


def sampled(curve: Curve, radius: float, tolerance: float) -> Samples:  #95 (line in Coconut source)
    """The places on a curve that a pen of some radius needs, or none if it's only a point."""  #96 (line in Coconut source)
    legs = [q - p for p, q in zip(curve, curve[1:]) if abs(q - p) > _NEAR]  #97 (line in Coconut source)
    if not legs:  #98 (line in Coconut source)
        return []  #99 (line in Coconut source)
    directions = [leg / abs(leg) for leg in legs]  #100 (line in Coconut source)
    if len(curve) == 2:  #101 (line in Coconut source)
        return [(curve[0], directions[0]), (curve[1], directions[0])]  #102 (line in Coconut source)
# (the outline of a curve that turns a lot is longer than the curve is)
    turn = sum((abs(phase(after / before)) for before, after in zip(directions, directions[1:])))  #104 (line in Coconut source)
    steps = max(_steps(curve, tolerance), _arc_steps(turn, radius, tolerance))  #105 (line in Coconut source)
    points = [curve[0], *(pointAt(curve, i / steps) for i in range(1, steps)), curve[-1]]  #106 (line in Coconut source)
    middles = [  #107 (line in Coconut source)
        moved / abs(moved) if abs(moved) > 1e-9 else directions[0]  #108 (line in Coconut source)
        for moved in (after - before for before, after in zip(points, points[2:]))]  #109 (line in Coconut source)
    return list(zip(points, [directions[0], *middles, directions[-1]]))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sampled)  #95 (line in Coconut source)


def _arc_steps(angle: float, radius: float, tolerance: float) -> int:  #114 (line in Coconut source)
    """How many lines it takes to be near to an arc."""  #115 (line in Coconut source)
    return max(1, ceil(angle * sqrt(radius / (8 * tolerance))))  #116 (line in Coconut source)


# Strokes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arc_steps)  #114 (line in Coconut source)


def strokeCurves(  #122 (line in Coconut source)
    width: float, join: Join, caps: (_coconut.typing.Tuple[Cap, Cap]), curves: _coconut.typing.Iterable[Curve], tolerance: float=_TOLERANCE  #123 (line in Coconut source)
    ) -> T.List[Curve]:  #124 (line in Coconut source)
    """The lines around what a pen of some width draws, along each run of curves."""  #125 (line in Coconut source)
    return [  #126 (line in Coconut source)
        line  #127 (line in Coconut source)
        for run in subpaths(curves)  #128 (line in Coconut source)
        for line in _outline(  #129 (line in Coconut source)
            width / 2,  #130 (line in Coconut source)
            join,  #131 (line in Coconut source)
            caps,  #132 (line in Coconut source)
            [sampled(curve, width / 2, tolerance) for curve in run],  #133 (line in Coconut source)
            abs(run[-1][-1] - run[0][0]) <= _NEAR,  #134 (line in Coconut source)
            tolerance)]  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokeCurves)  #122 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _outline(  #140 (line in Coconut source)
    radius: float, join: Join, caps: (_coconut.typing.Tuple[Cap, Cap]), groups: T.List[Samples], is_closed: bool, tolerance: float  #141 (line in Coconut source)
    ) -> T.List[Curve]:  #142 (line in Coconut source)
    """What's around curves that are joined: two loops if they are one themselves, and otherwise one, that goes there and back."""  #143 (line in Coconut source)
    there = [group for group in groups if group]  #144 (line in Coconut source)
    if not there:  #145 (line in Coconut source)
        return []  #146 (line in Coconut source)
    back = [[(place, -direction) for place, direction in reversed(group)] for group in reversed(there)]  #147 (line in Coconut source)
    side = _coconut_partial(_side, radius, join, tolerance)  #148 (line in Coconut source)
    if is_closed:  #149 (line in Coconut source)
        return _loop(side(there, True)) + _loop(side(back, True))  #150 (line in Coconut source)
    start, end = caps  #151 (line in Coconut source)
    return _coconut_tail_call_of(_loop)([  #152 (line in Coconut source)
        *side(there, False),  #153 (line in Coconut source)
        *_cap(end, radius, tolerance, *there[-1][-1]),  #154 (line in Coconut source)
        *side(back, False),  #155 (line in Coconut source)
        *_cap(start, radius, tolerance, *back[-1][-1])])  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_outline)  #140 (line in Coconut source)


def _loop(points: _coconut.typing.Sequence[complex]) -> T.List[Curve]:  #160 (line in Coconut source)
    return list(zip(points, [*points[1:], points[0]]))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_loop)  #160 (line in Coconut source)


def _side(radius: float, join: Join, tolerance: float, groups: T.List[Samples], is_closed: bool) -> T.List[complex]:  #163 (line in Coconut source)
    """The points on the left of curves (as seen with y going down), and at the corners between them."""  #164 (line in Coconut source)
    out = -1j * radius  #165 (line in Coconut source)
    nexts = [*groups[1:], *([groups[0],] if is_closed else [])]  #166 (line in Coconut source)
    corners = [_corner(join, radius, tolerance, *before[-1], after[0][1]) for before, after in zip(groups, nexts)]  #167 (line in Coconut source)
    return [  #168 (line in Coconut source)
        point  #169 (line in Coconut source)
        for group, corner in zip_longest(groups, corners, fillvalue=[])  #170 (line in Coconut source)
        for point in [*(place + direction * out for place, direction in group), *corner]]  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_side)  #163 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def _corner(join: Join, radius: float, tolerance: float, place: complex, before: complex, after: complex) -> T.List[complex]:  #175 (line in Coconut source)
        """What's between the ends of two lines beside a place where the direction changes."""  #175 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #175 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(join: Join, radius: float, tolerance: float, place: complex, before: complex, after: complex) -> None:  #175 (line in Coconut source)
        if _coconut.isinstance(join, _coconut.unhandled_data_type(JoinRound, 0)[0] or JoinRound) or _coconut.isinstance(join, _coconut.unhandled_data_type(JoinMiter, 1)[0] or JoinMiter):  #175 (line in Coconut source)
            pass  #175 (line in Coconut source)
        else:  #175 (line in Coconut source)
            _coconut.match_must_be_total(join)  #175 (line in Coconut source)

else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('1 join, radius, tolerance, place, before, after', {"join": 'Join', "radius": 'float', "tolerance": 'float', "place": 'complex', "before": 'complex', "after": 'complex', "return": 'T.List[complex]'})  #176 (line in Coconut source)
    def _corner(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """What's between the ends of two lines beside a place where the direction changes."""  #175 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        if TYPE_CHECKING:  #175 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #175 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #175 (line in Coconut source)
        if not _coconut_match_check_1:  #180 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #180 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_sentinel  #180 (line in Coconut source)
                before = _coconut_sentinel  #180 (line in Coconut source)
                after = _coconut_sentinel  #180 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #180 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #180 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #180 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_6  #180 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_7  #180 (line in Coconut source)
                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                    _coconut_match_check_1 = True  #180 (line in Coconut source)
            if _coconut_match_check_1:  #180 (line in Coconut source)
                before = _coconut_match_set_name_before  #180 (line in Coconut source)
                after = _coconut_match_set_name_after  #180 (line in Coconut source)
                if (before.conjugate() * after).real > 0.9999:  #180 (line in Coconut source)
# (it's inside of the corner)
                    return []  #180 (line in Coconut source)

                else:  #180 (line in Coconut source)
                    _coconut_match_check_1 = False  #180 (line in Coconut source)

        if not _coconut_match_check_1:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #182 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_sentinel  #182 (line in Coconut source)
                place = _coconut_sentinel  #182 (line in Coconut source)
                before = _coconut_sentinel  #182 (line in Coconut source)
                after = _coconut_sentinel  #182 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #182 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #182 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #182 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_match_temp_8  #182 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_9  #182 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_10  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                place = _coconut_match_set_name_place  #182 (line in Coconut source)
                before = _coconut_match_set_name_before  #182 (line in Coconut source)
                after = _coconut_match_set_name_after  #182 (line in Coconut source)
                if (before.conjugate() * after).imag < 0:  #182 (line in Coconut source)

                    return [place,]  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_1 = False  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #183 (line in Coconut source)
                _coconut_match_set_name_radius = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_tolerance = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #183 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_sentinel  #183 (line in Coconut source)
                radius = _coconut_sentinel  #183 (line in Coconut source)
                tolerance = _coconut_sentinel  #183 (line in Coconut source)
                place = _coconut_sentinel  #183 (line in Coconut source)
                before = _coconut_sentinel  #183 (line in Coconut source)
                after = _coconut_sentinel  #183 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 1) != ("radius" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tolerance" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #183 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("radius")  #183 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tolerance")  #183 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #183 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #183 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #183 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, JoinRound):  #183 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_11, JoinRound, 'JoinRound', 0)  # type: _coconut_matched_fields  #183 (line in Coconut source)
                    _coconut_match_set_name_radius = _coconut_match_temp_12  #183 (line in Coconut source)
                    _coconut_match_set_name_tolerance = _coconut_match_temp_13  #183 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_14  #183 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_15  #183 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_16  #183 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #183 (line in Coconut source)
                        if not _coconut_match_kwargs:  #183 (line in Coconut source)
                            _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #183 (line in Coconut source)
                tolerance = _coconut_match_set_name_tolerance  #183 (line in Coconut source)
                place = _coconut_match_set_name_place  #183 (line in Coconut source)
                before = _coconut_match_set_name_before  #183 (line in Coconut source)
                after = _coconut_match_set_name_after  #183 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(place, -1j * radius * before, abs(phase(after / before)), radius, tolerance)  #184 (line in Coconut source)

        if not _coconut_match_check_1:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #185 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_sentinel  #185 (line in Coconut source)
                _coconut_match_set_name_radius = _coconut_sentinel  #185 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_sentinel  #185 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #185 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_sentinel  #185 (line in Coconut source)
                limit = _coconut_sentinel  #185 (line in Coconut source)
                radius = _coconut_sentinel  #185 (line in Coconut source)
                place = _coconut_sentinel  #185 (line in Coconut source)
                before = _coconut_sentinel  #185 (line in Coconut source)
                after = _coconut_sentinel  #185 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 6) and ("radius" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("after" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #185 (line in Coconut source)
                _coconut_match_set_name_radius = _coconut_match_args[1]  #185 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #185 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("before")  #185 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("after")  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, JoinMiter):  #185 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_18, JoinMiter, 'JoinMiter', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_19  #185 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_20  #185 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_21  #185 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_limit = _coconut_match_temp_22[0]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #185 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #185 (line in Coconut source)
                place = _coconut_match_set_name_place  #185 (line in Coconut source)
                before = _coconut_match_set_name_before  #185 (line in Coconut source)
                after = _coconut_match_set_name_after  #185 (line in Coconut source)

                middle = (before + after) / 2  #186 (line in Coconut source)
# (the cosine of half of the angle)
                narrow = abs(middle)  #188 (line in Coconut source)
                return [place - 1j * radius * middle / narrow**2,] if narrow > max(limit / max(1, limit), 0.01) else []  #189 (line in Coconut source)



        if _coconut_match_check_1 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _corner:', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




def _arc(center: complex, start: complex, angle: float, radius: float, tolerance: float) -> T.List[complex]:  #192 (line in Coconut source)
    """The points that are between the ends of an arc."""  #193 (line in Coconut source)
    steps = _arc_steps(angle, radius, tolerance)  #194 (line in Coconut source)
    return [center + start * rect(1, angle * i / steps) for i in range(1, steps)]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arc)  #192 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def _cap(cap: Cap, radius: float, tolerance: float, place: complex, direction: complex) -> T.List[complex]:  #198 (line in Coconut source)
        """What's at the end of a line that goes in a direction, from its left to its right."""  #198 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #198 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(cap: Cap, radius: float, tolerance: float, place: complex, direction: complex) -> None:  #198 (line in Coconut source)
        if _coconut.isinstance(cap, _coconut.unhandled_data_type(CapRound, 0)[0] or CapRound) or _coconut.isinstance(cap, _coconut.unhandled_data_type(CapStraight, 1)[0] or CapStraight):  #198 (line in Coconut source)
            pass  #198 (line in Coconut source)
        else:  #198 (line in Coconut source)
            _coconut.match_must_be_total(cap)  #198 (line in Coconut source)

else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('1 cap, radius, tolerance, place, direction', {"cap": 'Cap', "radius": 'float', "tolerance": 'float', "place": 'complex', "direction": 'complex', "return": 'T.List[complex]'})  #199 (line in Coconut source)
    def _cap(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
        """What's at the end of a line that goes in a direction, from its left to its right."""  #198 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #198 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #198 (line in Coconut source)
        if not _coconut_match_check_2:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_match_set_name_radius = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_tolerance = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_direction = _coconut_sentinel  #201 (line in Coconut source)
                radius = _coconut_sentinel  #201 (line in Coconut source)
                tolerance = _coconut_sentinel  #201 (line in Coconut source)
                place = _coconut_sentinel  #201 (line in Coconut source)
                direction = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 1) != ("radius" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tolerance" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("direction" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #201 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("radius")  #201 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tolerance")  #201 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #201 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("direction")  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, CapRound):  #201 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_23, CapRound, 'CapRound', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    _coconut_match_set_name_radius = _coconut_match_temp_24  #201 (line in Coconut source)
                    _coconut_match_set_name_tolerance = _coconut_match_temp_25  #201 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_26  #201 (line in Coconut source)
                    _coconut_match_set_name_direction = _coconut_match_temp_27  #201 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_2 = True  #201 (line in Coconut source)
            if _coconut_match_check_2:  #201 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #201 (line in Coconut source)
                tolerance = _coconut_match_set_name_tolerance  #201 (line in Coconut source)
                place = _coconut_match_set_name_place  #201 (line in Coconut source)
                direction = _coconut_match_set_name_direction  #201 (line in Coconut source)

                return _coconut_tail_call_of(_arc)(place, -1j * radius * direction, 3.141592653589793, radius, tolerance)  #202 (line in Coconut source)

        if not _coconut_match_check_2:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #203 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_sentinel  #203 (line in Coconut source)
                _coconut_match_set_name_radius = _coconut_sentinel  #203 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_sentinel  #203 (line in Coconut source)
                _coconut_match_set_name_direction = _coconut_sentinel  #203 (line in Coconut source)
                length = _coconut_sentinel  #203 (line in Coconut source)
                radius = _coconut_sentinel  #203 (line in Coconut source)
                place = _coconut_sentinel  #203 (line in Coconut source)
                direction = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 5) and ("radius" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("place" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("direction" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #203 (line in Coconut source)
                _coconut_match_set_name_radius = _coconut_match_args[1]  #203 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("place")  #203 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("direction")  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, CapStraight):  #203 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_29, CapStraight, 'CapStraight', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_30  #203 (line in Coconut source)
                    _coconut_match_set_name_direction = _coconut_match_temp_31  #203 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #203 (line in Coconut source)
                        _coconut_match_set_name_length = _coconut_match_temp_32[0]  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_2 = True  #203 (line in Coconut source)
            if _coconut_match_check_2:  #203 (line in Coconut source)
                length = _coconut_match_set_name_length  #203 (line in Coconut source)
                radius = _coconut_match_set_name_radius  #203 (line in Coconut source)
                place = _coconut_match_set_name_place  #203 (line in Coconut source)
                direction = _coconut_match_set_name_direction  #203 (line in Coconut source)

                ahead = place + direction * radius * length  #204 (line in Coconut source)
                return [ahead - 1j * radius * direction, ahead + 1j * radius * direction] if length else []  #205 (line in Coconut source)


# Dashes:



        if _coconut_match_check_2 is False:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cap:', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)




def dashCurves(  #211 (line in Coconut source)
    offset: float,  #212 (line in Coconut source)
    pattern: DashPattern,  #213 (line in Coconut source)
    width: float,  #214 (line in Coconut source)
    join: Join,  #215 (line in Coconut source)
    caps: (_coconut.typing.Tuple[Cap, Cap]),  #216 (line in Coconut source)
    curves: _coconut.typing.Iterable[Curve],  #217 (line in Coconut source)
    tolerance: float=_TOLERANCE,  #218 (line in Coconut source)
    ) -> T.List[T.List[Curve]]:  #219 (line in Coconut source)
    """The outlines of each dash. A pattern starts again with each run of curves."""  #220 (line in Coconut source)
    if sum(pattern) <= 0:  #221 (line in Coconut source)
        return [strokeCurves(width, join, caps, curves, tolerance),]  #222 (line in Coconut source)
    return [  #223 (line in Coconut source)
        _outline(width / 2, join, caps, groups, False, tolerance)  #224 (line in Coconut source)
        for run in subpaths(curves)  #225 (line in Coconut source)
        for groups in _dashes(offset, pattern, _polyline(run, tolerance))]  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashCurves)  #211 (line in Coconut source)


def _polyline(run: _coconut.typing.Sequence[Curve], tolerance: float) -> T.List[complex]:  #230 (line in Coconut source)
    """The points of lines that are near to joined curves, without any that are in the same place."""  #231 (line in Coconut source)
    points = [run[0][0], *(point for curve in run for point in flattened(curve, tolerance)[1:])]  #232 (line in Coconut source)
    return [points[0], *(after for before, after in zip(points, points[1:]) if after != before)]  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_polyline)  #230 (line in Coconut source)


def _dashes(offset: float, pattern: DashPattern, points: T.List[complex]) -> T.List[T.List[Samples]]:  #236 (line in Coconut source)
    """The parts of lines that are drawn: each is a list of the lines in it."""  #237 (line in Coconut source)
    lengths = [abs(after - before) for before, after in zip(points, points[1:])]  #238 (line in Coconut source)
    if not lengths:  #239 (line in Coconut source)
        return []  #240 (line in Coconut source)
    along = (list)(scan((_coconut.operator.add), lengths, 0.0))  #241 (line in Coconut source)
    total = along[-1]  #242 (line in Coconut source)
# (a pattern with an odd number of lengths is the other way around the second time)
    whole = [*pattern, *pattern] if len(pattern) % 2 else list(pattern)  #244 (line in Coconut source)
    edges = scan((_coconut.operator.add), cycle(whole), -(offset % sum(whole)))  #245 (line in Coconut source)
# (every second length is a gap)
    dashes = zip(*[iter(edges),] * 2)  #247 (line in Coconut source)
    return [  #248 (line in Coconut source)
        _between(points, along, max(start, 0.0), min(end, total))  #249 (line in Coconut source)
        for start, end in takewhile(lambda dash: dash[0] < total, dashes)  #250 (line in Coconut source)
        if end >= 0]  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dashes)  #236 (line in Coconut source)


def _between(points: T.List[complex], along: T.List[float], start: float, end: float) -> T.List[Samples]:  #255 (line in Coconut source)
    """The part of some lines that's between two distances."""  #256 (line in Coconut source)
    first = max(0, min(bisect_right(along, start) - 1, len(points) - 2))  #257 (line in Coconut source)
    last = max(first, min(bisect_left(along, end) - 1, len(points) - 2))  #258 (line in Coconut source)

    def place(i: int, distance: float) -> complex:  #260 (line in Coconut source)
        size = along[i + 1] - along[i]  #261 (line in Coconut source)
        return points[i] + (points[i + 1] - points[i]) * ((distance - along[i]) / size)  #262 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(place, None, lambda: {"int": lambda: int, "float": lambda: float, "complex": lambda: complex})  #260 (line in Coconut source)


    corners = [place(first, start), *points[first + 1:last + 1], place(last, end)]  #264 (line in Coconut source)
    return [  #265 (line in Coconut source)
        [(one, direction), (other, direction)]  #266 (line in Coconut source)
        for i, (one, other) in enumerate(zip(corners, corners[1:]), first)  #267 (line in Coconut source)
        for direction in [(points[i + 1] - points[i]) / (along[i + 1] - along[i]),]]  #268 (line in Coconut source)


# For shapes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_between)  #255 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def strokize(width: StrokeWidth, join: Join, caps: (_coconut.typing.Tuple[Cap, Cap]), shape: Shape) -> T.List[Primitive]:  #275 (line in Coconut source)
    """
    strokize :: Geometry geom => StrokeWidth -> Join -> (Cap, Cap) -> geom -> [Primitive]
    -- what's around the shape that a pen of some width draws, to be filled
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(primitivesOf)(strokeCurves(width, join, caps, curvesOf(toPrimitives(shape))))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strokize)  #275 (line in Coconut source)


def dashedStrokize(  #283 (line in Coconut source)
    offset: float, pattern: DashPattern, width: StrokeWidth, join: Join, caps: (_coconut.typing.Tuple[Cap, Cap]), shape: Shape  #284 (line in Coconut source)
    ) -> T.List[T.List[Primitive]]:  #285 (line in Coconut source)
    """
    dashedStrokize
        :: Geometry geom
        => Float -> DashPattern -> StrokeWidth -> Join -> (Cap, Cap) -> geom -> [[Primitive]]
    -- what's around each dash. The pattern starts at an offset
    """  #291 (line in Coconut source)
    return [primitivesOf(dash) for dash in dashCurves(offset, pattern, width, join, caps, curvesOf(toPrimitives(shape)))]  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dashedStrokize)  #283 (line in Coconut source)


def approximatePathLength(path: Path) -> float:  #295 (line in Coconut source)
    """
    approximatePathLength :: Path -> Float
    """  #298 (line in Coconut source)
    return sum(  #299 (line in Coconut source)
        (abs(after - before)  #300 (line in Coconut source)
        for curve in curvesOf(toPrimitives(path))  #301 (line in Coconut source)
        for points in [flattened(curve),]  #302 (line in Coconut source)
        for before, after in zip(points, points[1:])))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(approximatePathLength)  #295 (line in Coconut source)


__all__ = [  #307 (line in Coconut source)
    "Curve",  #308 (line in Coconut source)
    "Samples",  #309 (line in Coconut source)
    "StrokeWidth",  #310 (line in Coconut source)
    "curvesOf",  #311 (line in Coconut source)
    "primitivesOf",  #312 (line in Coconut source)
    "subpaths",  #313 (line in Coconut source)
    "pointAt",  #314 (line in Coconut source)
    "flattened",  #315 (line in Coconut source)
    "sampled",  #316 (line in Coconut source)
    "strokeCurves",  #317 (line in Coconut source)
    "dashCurves",  #318 (line in Coconut source)
    "strokize",  #319 (line in Coconut source)
    "dashedStrokize",  #320 (line in Coconut source)
    "approximatePathLength"]  #321 (line in Coconut source)
