#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x553de96c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Linear/Projection.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear.Projection: the matrices that computer graphics projects a scene with, for
the coordinates that OpenGL uses.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.num import tan  #8 (line in Coconut source)
from prelude.Linear.Matrix import M44  #9 (line in Coconut source)
from prelude.Linear.Metric import dot  #10 (line in Coconut source)
from prelude.Linear.Metric import normalize  #10 (line in Coconut source)
from prelude.Linear.V3 import V3  #11 (line in Coconut source)
from prelude.Linear.V3 import cross  #11 (line in Coconut source)
from prelude.Linear.V4 import V4  #12 (line in Coconut source)
from prelude.Linear.V4 import _extended  #12 (line in Coconut source)


@_coconut_tco  #15 (line in Coconut source)
def lookAt(eye: V3[T.Any], center: V3[T.Any], up: V3[T.Any]) -> M44[T.Any]:  #15 (line in Coconut source)
    """
    lookAt :: (Epsilon a, Floating a) => V3 a -> V3 a -> V3 a -> M44 a
    -- looks from eye towards center, with up at the top
    """  #19 (line in Coconut source)
    _coconut_where_z_0 = normalize(center - eye)  #26 (line in Coconut source)
    _coconut_where_x_0 = normalize(cross(_coconut_where_z_0, up))  #27 (line in Coconut source)
    _coconut_where_y_0 = cross(_coconut_where_x_0, _coconut_where_z_0)  #28 (line in Coconut source)


    return _coconut_tail_call_of(V4)(  #20 (line in Coconut source)
        _extended(_coconut_where_x_0, -dot(_coconut_where_x_0, eye)),  #21 (line in Coconut source)
        _extended(_coconut_where_y_0, -dot(_coconut_where_y_0, eye)),  #22 (line in Coconut source)
        _extended(-_coconut_where_z_0, dot(_coconut_where_z_0, eye)),  #23 (line in Coconut source)
        V4(0, 0, 0, 1))  #24 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookAt)  #15 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def perspective(fovy: T.Any, aspect: T.Any, near: T.Any, far: T.Any) -> M44[T.Any]:  #31 (line in Coconut source)
    """
    perspective :: Floating a => a -> a -> a -> a -> M44 a
    -- given the angle of what can be seen from bottom to top (in radians), its
    --  width over its height, and how far away what can be seen starts and ends
    """  #36 (line in Coconut source)
    _coconut_where_half_0 = tan(fovy / 2)  #43 (line in Coconut source)


    return _coconut_tail_call_of(V4)(  #37 (line in Coconut source)
        V4(1 / (aspect * _coconut_where_half_0), 0, 0, 0),  #38 (line in Coconut source)
        V4(0, 1 / _coconut_where_half_0, 0, 0),  #39 (line in Coconut source)
        V4(0, 0, -(far + near) / (far - near), 1 / (0.5 / far - 0.5 / near)),  #40 (line in Coconut source)
        V4(0, 0, -1, 0))  #41 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(perspective)  #31 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def inversePerspective(  #46 (line in Coconut source)
    fovy: T.Any,  #47 (line in Coconut source)
    aspect: T.Any,  #48 (line in Coconut source)
    near: T.Any,  #49 (line in Coconut source)
    far: T.Any  #50 (line in Coconut source)
    ) -> M44[T.Any]:  #51 (line in Coconut source)
    """
    inversePerspective :: Floating a => a -> a -> a -> a -> M44 a
    """  #54 (line in Coconut source)
    _coconut_where_half_1 = tan(fovy / 2)  #61 (line in Coconut source)


    return _coconut_tail_call_of(V4)(  #55 (line in Coconut source)
        V4(aspect * _coconut_where_half_1, 0, 0, 0),  #56 (line in Coconut source)
        V4(0, _coconut_where_half_1, 0, 0),  #57 (line in Coconut source)
        V4(0, 0, 0, -1),  #58 (line in Coconut source)
        V4(0, 0, 0.5 / far - 0.5 / near, 0.5 / near + 0.5 / far))  #59 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inversePerspective)  #46 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def infinitePerspective(fovy: T.Any, aspect: T.Any, near: T.Any) -> M44[T.Any]:  #64 (line in Coconut source)
    """
    infinitePerspective :: Floating a => a -> a -> a -> M44 a
    -- perspective, where there's no end to how far can be seen
    """  #68 (line in Coconut source)
    _coconut_where_half_2 = tan(fovy / 2)  #75 (line in Coconut source)


    return _coconut_tail_call_of(V4)(  #69 (line in Coconut source)
        V4(1 / (aspect * _coconut_where_half_2), 0, 0, 0),  #70 (line in Coconut source)
        V4(0, 1 / _coconut_where_half_2, 0, 0),  #71 (line in Coconut source)
        V4(0, 0, -1, -2 * near),  #72 (line in Coconut source)
        V4(0, 0, -1, 0))  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(infinitePerspective)  #64 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def inverseInfinitePerspective(fovy: T.Any, aspect: T.Any, near: T.Any) -> M44[T.Any]:  #78 (line in Coconut source)
    """
    inverseInfinitePerspective :: Floating a => a -> a -> a -> M44 a
    """  #81 (line in Coconut source)
    _coconut_where_half_3 = tan(fovy / 2)  #88 (line in Coconut source)


    return _coconut_tail_call_of(V4)(  #82 (line in Coconut source)
        V4(aspect * _coconut_where_half_3, 0, 0, 0),  #83 (line in Coconut source)
        V4(0, _coconut_where_half_3, 0, 0),  #84 (line in Coconut source)
        V4(0, 0, 0, -1),  #85 (line in Coconut source)
        V4(0, 0, -0.5 / near, 0.5 / near))  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverseInfinitePerspective)  #78 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def frustum(l: T.Any, r: T.Any, b: T.Any, t: T.Any, n: T.Any, f: T.Any) -> M44[T.Any]:  #91 (line in Coconut source)
    """
    frustum :: Floating a => a -> a -> a -> a -> a -> a -> M44 a
    -- perspective, given the left, right, bottom, and top of what's seen at the
    --  near end, and how far away the near and far ends are
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(V4)(  #97 (line in Coconut source)
        V4(2 * n / (r - l), 0, (r + l) / (r - l), 0),  #98 (line in Coconut source)
        V4(0, 2 * n / (t - b), (t + b) / (t - b), 0),  #99 (line in Coconut source)
        V4(0, 0, -(f + n) / (f - n), -2 * f * n / (f - n)),  #100 (line in Coconut source)
        V4(0, 0, -1, 0))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(frustum)  #91 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def inverseFrustum(  #105 (line in Coconut source)
    l: T.Any,  #106 (line in Coconut source)
    r: T.Any,  #107 (line in Coconut source)
    b: T.Any,  #108 (line in Coconut source)
    t: T.Any,  #109 (line in Coconut source)
    n: T.Any,  #110 (line in Coconut source)
    f: T.Any  #111 (line in Coconut source)
    ) -> M44[T.Any]:  #112 (line in Coconut source)
    """
    inverseFrustum :: Floating a => a -> a -> a -> a -> a -> a -> M44 a
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(V4)(  #116 (line in Coconut source)
        V4((r - l) / (2 * n), 0, 0, (r + l) / (2 * n)),  #117 (line in Coconut source)
        V4(0, (t - b) / (2 * n), 0, (t + b) / (2 * n)),  #118 (line in Coconut source)
        V4(0, 0, 0, -1),  #119 (line in Coconut source)
        V4(0, 0, (n - f) / (2 * n * f), (f + n) / (2 * n * f)))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverseFrustum)  #105 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def ortho(l: T.Any, r: T.Any, b: T.Any, t: T.Any, n: T.Any, f: T.Any) -> M44[T.Any]:  #124 (line in Coconut source)
    """
    ortho :: Fractional a => a -> a -> a -> a -> a -> a -> M44 a
    -- a projection where what's further away isn't smaller, given the left,
    --  right, bottom, top, near, and far ends of what can be seen
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(V4)(  #130 (line in Coconut source)
        V4(2 / (r - l), 0, 0, (r + l) / (l - r)),  #131 (line in Coconut source)
        V4(0, 2 / (t - b), 0, (t + b) / (b - t)),  #132 (line in Coconut source)
        V4(0, 0, 2 / (n - f), (f + n) / (n - f)),  #133 (line in Coconut source)
        V4(0, 0, 0, 1))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ortho)  #124 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def inverseOrtho(  #138 (line in Coconut source)
    l: T.Any,  #139 (line in Coconut source)
    r: T.Any,  #140 (line in Coconut source)
    b: T.Any,  #141 (line in Coconut source)
    t: T.Any,  #142 (line in Coconut source)
    n: T.Any,  #143 (line in Coconut source)
    f: T.Any  #144 (line in Coconut source)
    ) -> M44[T.Any]:  #145 (line in Coconut source)
    """
    inverseOrtho :: Fractional a => a -> a -> a -> a -> a -> a -> M44 a
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(V4)(  #149 (line in Coconut source)
        V4((r - l) / 2, 0, 0, (l + r) / 2),  #150 (line in Coconut source)
        V4(0, (t - b) / 2, 0, (b + t) / 2),  #151 (line in Coconut source)
        V4(0, 0, (n - f) / 2, -(n + f) / 2),  #152 (line in Coconut source)
        V4(0, 0, 0, 1))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inverseOrtho)  #138 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "lookAt",  #158 (line in Coconut source)
    "perspective",  #159 (line in Coconut source)
    "inversePerspective",  #160 (line in Coconut source)
    "infinitePerspective",  #161 (line in Coconut source)
    "inverseInfinitePerspective",  #162 (line in Coconut source)
    "frustum",  #163 (line in Coconut source)
    "inverseFrustum",  #164 (line in Coconut source)
    "ortho",  #165 (line in Coconut source)
    "inverseOrtho"]  #166 (line in Coconut source)
