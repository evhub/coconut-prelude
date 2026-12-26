#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5ae77062

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_linear.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear: vectors, matrices, quaternions, points, and lines.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import cmath  #5 (line in Coconut source)
import math  #6 (line in Coconut source)
import random  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
from fractions import Fraction  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude import Just  #13 (line in Coconut source)
from prelude import abs  #13 (line in Coconut source)
from prelude import bind  #13 (line in Coconut source)
from prelude import cos  #13 (line in Coconut source)
from prelude import exp  #13 (line in Coconut source)
from prelude import fmap  #13 (line in Coconut source)
from prelude import log  #13 (line in Coconut source)
from prelude import nothing  #13 (line in Coconut source)
from prelude import pi  #13 (line in Coconut source)
from prelude import pure  #13 (line in Coconut source)
from prelude import read  #13 (line in Coconut source)
from prelude import signum  #13 (line in Coconut source)
from prelude import sin  #13 (line in Coconut source)
from prelude import sqrt  #13 (line in Coconut source)
from prelude import toList  #13 (line in Coconut source)
from prelude import traverse  #13 (line in Coconut source)
from prelude.base.num import acos  #31 (line in Coconut source)
from prelude.base.num import acosh  #31 (line in Coconut source)
from prelude.base.num import asin  #31 (line in Coconut source)
from prelude.base.num import asinh  #31 (line in Coconut source)
from prelude.base.num import atan  #31 (line in Coconut source)
from prelude.base.num import atanh  #31 (line in Coconut source)
from prelude.base.num import cosh  #31 (line in Coconut source)
from prelude.base.num import sinh  #31 (line in Coconut source)
from prelude.base.num import tan  #31 (line in Coconut source)
from prelude.base.num import tanh  #31 (line in Coconut source)
from prelude.Control.Lens import over  #32 (line in Coconut source)
from prelude.Control.Lens import set  #32 (line in Coconut source)
from prelude.Control.Lens import view  #32 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #33 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #34 (line in Coconut source)
from prelude.Data.Functor.Rep import index  #35 (line in Coconut source)
from prelude.Data.Functor.Rep import tabulate  #35 (line in Coconut source)
from prelude.Linear import _ijk  #36 (line in Coconut source)
from prelude.Linear import _m33  #36 (line in Coconut source)
from prelude.Linear import _w  #36 (line in Coconut source)
from prelude.Linear import _x  #36 (line in Coconut source)
from prelude.Linear import _xy  #36 (line in Coconut source)
from prelude.Linear import _y  #36 (line in Coconut source)
from prelude.Linear import _yx  #36 (line in Coconut source)
from prelude.Linear import _zx  #36 (line in Coconut source)
from prelude.Linear import _zyx  #36 (line in Coconut source)
from prelude.Linear import E  #36 (line in Coconut source)
from prelude.Linear import Covector  #36 (line in Coconut source)
from prelude.Linear import Quaternion  #36 (line in Coconut source)
from prelude.Linear import V0  #36 (line in Coconut source)
from prelude.Linear import V1  #36 (line in Coconut source)
from prelude.Linear import V2  #36 (line in Coconut source)
from prelude.Linear import V3  #36 (line in Coconut source)
from prelude.Linear import V4  #36 (line in Coconut source)
from prelude.Linear import absi  #36 (line in Coconut source)
from prelude.Linear import acosq  #36 (line in Coconut source)
from prelude.Linear import adjoint  #36 (line in Coconut source)
from prelude.Linear import angle  #36 (line in Coconut source)
from prelude.Linear import asinq  #36 (line in Coconut source)
from prelude.Linear import axisAngle  #36 (line in Coconut source)
from prelude.Linear import backwardSub  #36 (line in Coconut source)
from prelude.Linear import basis  #36 (line in Coconut source)
from prelude.Linear import basisFor  #36 (line in Coconut source)
from prelude.Linear import column  #36 (line in Coconut source)
from prelude.Linear import cross  #36 (line in Coconut source)
from prelude.Linear import crossZ  #36 (line in Coconut source)
from prelude.Linear import det22  #36 (line in Coconut source)
from prelude.Linear import det33  #36 (line in Coconut source)
from prelude.Linear import det44  #36 (line in Coconut source)
from prelude.Linear import diagonal  #36 (line in Coconut source)
from prelude.Linear import distance  #36 (line in Coconut source)
from prelude.Linear import dot  #36 (line in Coconut source)
from prelude.Linear import ey  #36 (line in Coconut source)
from prelude.Linear import forwardSub  #36 (line in Coconut source)
from prelude.Linear import frobenius  #36 (line in Coconut source)
from prelude.Linear import fromQuaternion  #36 (line in Coconut source)
from prelude.Linear import frustum  #36 (line in Coconut source)
from prelude.Linear import identity  #36 (line in Coconut source)
from prelude.Linear import infinitePerspective  #36 (line in Coconut source)
from prelude.Linear import inv22  #36 (line in Coconut source)
from prelude.Linear import inv33  #36 (line in Coconut source)
from prelude.Linear import inv44  #36 (line in Coconut source)
from prelude.Linear import inverseFrustum  #36 (line in Coconut source)
from prelude.Linear import inverseInfinitePerspective  #36 (line in Coconut source)
from prelude.Linear import inverseOrtho  #36 (line in Coconut source)
from prelude.Linear import inversePerspective  #36 (line in Coconut source)
from prelude.Linear import lerp  #36 (line in Coconut source)
from prelude.Linear import liftI2  #36 (line in Coconut source)
from prelude.Linear import lookAt  #36 (line in Coconut source)
from prelude.Linear import lu  #36 (line in Coconut source)
from prelude.Linear import luDet  #36 (line in Coconut source)
from prelude.Linear import luInv  #36 (line in Coconut source)
from prelude.Linear import luSolve  #36 (line in Coconut source)
from prelude.Linear import m33_to_m44  #36 (line in Coconut source)
from prelude.Linear import mkTransformation  #36 (line in Coconut source)
from prelude.Linear import nearZero  #36 (line in Coconut source)
from prelude.Linear import negated  #36 (line in Coconut source)
from prelude.Linear import norm  #36 (line in Coconut source)
from prelude.Linear import normalize  #36 (line in Coconut source)
from prelude.Linear import normalizePoint  #36 (line in Coconut source)
from prelude.Linear import ortho  #36 (line in Coconut source)
from prelude.Linear import outer  #36 (line in Coconut source)
from prelude.Linear import perp  #36 (line in Coconut source)
from prelude.Linear import perspective  #36 (line in Coconut source)
from prelude.Linear import point  #36 (line in Coconut source)
from prelude.Linear import project  #36 (line in Coconut source)
from prelude.Linear import qd  #36 (line in Coconut source)
from prelude.Linear import quadrance  #36 (line in Coconut source)
from prelude.Linear import rotate  #36 (line in Coconut source)
from prelude.Linear import scaled  #36 (line in Coconut source)
from prelude.Linear import slerp  #36 (line in Coconut source)
from prelude.Linear import sumV  #36 (line in Coconut source)
from prelude.Linear import trace  #36 (line in Coconut source)
from prelude.Linear import translation  #36 (line in Coconut source)
from prelude.Linear import transpose  #36 (line in Coconut source)
from prelude.Linear import triple  #36 (line in Coconut source)
from prelude.Linear import unangle  #36 (line in Coconut source)
from prelude.Linear import unit  #36 (line in Coconut source)
from prelude.Linear import vector  #36 (line in Coconut source)
from prelude.Linear import zero  #36 (line in Coconut source)
from prelude.Linear import _coconut_op_U5e_U2b_U5e  #121 (line in Coconut source)
from prelude.Linear import _coconut_op_U5e_U2d_U5e  #121 (line in Coconut source)
from prelude.Linear import _coconut_op_U2a_U5e  #121 (line in Coconut source)
from prelude.Linear import _coconut_op_U5e_U2a  #121 (line in Coconut source)
from prelude.Linear import _coconut_op_U5e_U2f  #121 (line in Coconut source)
from prelude.Linear import _coconut_op_U21_U2a_U21  #128 (line in Coconut source)
from prelude.Linear import _coconut_op_U21_U2b_U21  #128 (line in Coconut source)
from prelude.Linear import _coconut_op_U21_U2d_U21  #128 (line in Coconut source)
from prelude.Linear import _coconut_op_U21_U2a  #128 (line in Coconut source)
from prelude.Linear import _coconut_op_U2a_U21  #128 (line in Coconut source)
from prelude.Linear import _coconut_op_U21_U21_U2a  #128 (line in Coconut source)
from prelude.Linear import _coconut_op_U2a_U21_U21  #128 (line in Coconut source)
from prelude.Linear import _coconut_op_U21_U21_U2f  #128 (line in Coconut source)
from prelude.Linear import _coconut_op_U24_U2a  #128 (line in Coconut source)
from prelude.Linear.Affine import P  #139 (line in Coconut source)
from prelude.Linear.Affine import _Point  #139 (line in Coconut source)
from prelude.Linear.Affine import distanceA  #139 (line in Coconut source)
from prelude.Linear.Affine import origin  #139 (line in Coconut source)
from prelude.Linear.Affine import qdA  #139 (line in Coconut source)
from prelude.Linear.Affine import relative  #139 (line in Coconut source)
from prelude.Linear.Affine import _coconut_op_U2e_U2d_U2e  #140 (line in Coconut source)
from prelude.Linear.Affine import _coconut_op_U2e_U2b_U5e  #140 (line in Coconut source)
from prelude.Linear.Affine import _coconut_op_U2e_U2d_U5e  #140 (line in Coconut source)
from prelude.Linear.Plucker import Clockwise  #141 (line in Coconut source)
from prelude.Linear.Plucker import Coplanar  #141 (line in Coconut source)
from prelude.Linear.Plucker import Counterclockwise  #141 (line in Coconut source)
from prelude.Linear.Plucker import Plucker  #141 (line in Coconut source)
from prelude.Linear.Plucker import closestToOrigin  #141 (line in Coconut source)
from prelude.Linear.Plucker import coincides  #141 (line in Coconut source)
from prelude.Linear.Plucker import coincides_  #141 (line in Coconut source)
from prelude.Linear.Plucker import intersects  #141 (line in Coconut source)
from prelude.Linear.Plucker import isLine  #141 (line in Coconut source)
from prelude.Linear.Plucker import isotropic  #141 (line in Coconut source)
from prelude.Linear.Plucker import p01  #141 (line in Coconut source)
from prelude.Linear.Plucker import p10  #141 (line in Coconut source)
from prelude.Linear.Plucker import p12  #141 (line in Coconut source)
from prelude.Linear.Plucker import p21  #141 (line in Coconut source)
from prelude.Linear.Plucker import parallel  #141 (line in Coconut source)
from prelude.Linear.Plucker import passes  #141 (line in Coconut source)
from prelude.Linear.Plucker import plucker  #141 (line in Coconut source)
from prelude.Linear.Plucker import plucker3D  #141 (line in Coconut source)
from prelude.Linear.Plucker import quadranceToOrigin  #141 (line in Coconut source)
from prelude.Linear.V import V  #162 (line in Coconut source)
from prelude.Linear.V import dim  #162 (line in Coconut source)
from prelude.Linear.V import fromV  #162 (line in Coconut source)
from prelude.Linear.V import fromVector  #162 (line in Coconut source)
from prelude.Linear.V import toV  #162 (line in Coconut source)
from prelude.Numeric.AD import diff  #163 (line in Coconut source)
from prelude.Numeric.AD import grad  #163 (line in Coconut source)
from prelude.Numeric.AD import jacobian  #163 (line in Coconut source)
from prelude.tests.helpers import raised  #164 (line in Coconut source)


def close(u: T.Any, v: T.Any, tolerance: float=1e-9) -> bool:  #167 (line in Coconut source)
    """Whether two vectors, matrices, or numbers are nearly the same."""  #168 (line in Coconut source)
    _coconut_where_us_0, _coconut_where_vs_0 = (list(toList(x)) if (hasattr)(x, "__iter__") else [] for x in (u, v))  #174 (line in Coconut source)


    return (  #169 (line in Coconut source)
        len(_coconut_where_us_0) == len(_coconut_where_vs_0) and all(map(_coconut_complex_partial(close, {2: tolerance}, 3, ()), _coconut_where_us_0, _coconut_where_vs_0)) if  #170 (line in Coconut source)
        (hasattr)(u, "__iter__")  #171 (line in Coconut source)
        else abs(u - v) <= tolerance * max(1, abs(u), abs(v)))  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(close)  #167 (line in Coconut source)


def test_vectors_are_numbers() -> None:  #177 (line in Coconut source)
    assert V2(1, 2) + V2(3, 4) == V2(4, 6) and V2(1, 2) * V2(3, 4) == V2(3, 8)  #178 (line in Coconut source)
    assert (  #179 (line in Coconut source)
        2 * V2(1, 2) == V2(1, 2) * 2 == V2(2, 4)  #180 (line in Coconut source)
        and 1 - V2(1, 2) == V2(0, -1)  #181 (line in Coconut source)
        and V2(1, 2) / 2 == V2(0.5, 1.0))  #182 (line in Coconut source)
    assert (  #184 (line in Coconut source)
        -V3(1, -2, 0) == V3(-1, 2, 0)  #185 (line in Coconut source)
        and abs(V3(1, -2, 0)) == V3(1, 2, 0)  #186 (line in Coconut source)
        and signum(V3(1, -2, 0)) == V3(1, -1, 0))  #187 (line in Coconut source)
    assert (  #189 (line in Coconut source)
        sqrt(V2(4, 9)) == V2(2.0, 3.0)  #190 (line in Coconut source)
        and exp(V1(0)) == V1(1.0)  #191 (line in Coconut source)
        and 2**V2(1, 3) == V2(2, 8))  #192 (line in Coconut source)
    assert V0() + V0() == V0() and V2(True, False) == V2(1, 0)  #194 (line in Coconut source)
    assert all(  #195 (line in Coconut source)
        ((isinstance)(raised(thunk), TypeError)  #196 (line in Coconut source)
        for thunk in ((_coconut_implicit_lambda(lambda _=None: V2(1, 2) + V3(1, 2, 3))), (_coconut_implicit_lambda(lambda _=None: V2(1, 2) + (1, 2))))))  #197 (line in Coconut source)
    assert sum([V2(1, 2), V2(3, 4)]) == V2(4, 6)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vectors_are_numbers)  #177 (line in Coconut source)


def test_vectors_are_containers() -> None:  #202 (line in Coconut source)
    assert fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), V2(1, 2)) == V2(2, 3) and list(toList(V3(1, 2, 3))) == [1, 2, 3]  #203 (line in Coconut source)
    assert traverse(lambda x: Just(x) if x > 0 else nothing, V2(1, 2)) == Just(V2(1, 2))  #204 (line in Coconut source)
    assert traverse(lambda x: Just(x) if x > 0 else nothing, V2(1, -2)) == nothing  #205 (line in Coconut source)
    assert bind(V2(1, 2), lambda x: V2(x, 10 * x)) == V2(1, 20)  #206 (line in Coconut source)
    assert index(V2(5, 6), "y") == 6 == index(V2(5, 6), ey) and tabulate(V3, ord) == V3(  #207 (line in Coconut source)
        120, 121, 122)  #208 (line in Coconut source)
    assert repr(V2(1, 2)) == "V2(x=1, y=2)"  #210 (line in Coconut source)
    assert sorted([V2(2, 1), V2(1, 5)]) == [V2(1, 5), V2(2, 1)] and read("V2 1 2") == V2(  #211 (line in Coconut source)
        1, 2)  #212 (line in Coconut source)
    assert {V2(1, 2): "a"}[V2(1, 2)] == "a"  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vectors_are_containers)  #202 (line in Coconut source)


def test_optics() -> None:  #217 (line in Coconut source)
    v = V4(1, 2, 3, 4)  #218 (line in Coconut source)
    assert (view(_x, v), view(_w, v), view(_zx, v), view(_zyx, v)) == (  #219 (line in Coconut source)
        1, 4, V2(3, 1), V3(3, 2, 1))  #220 (line in Coconut source)
    assert set(_yx, V2(10, 20), v) == V4(20, 10, 3, 4)  #222 (line in Coconut source)
    assert over(_xy, negated, v) == V4(-1, -2, 3, 4) and over(_y, (_coconut_complex_partial(_coconut.operator.mul, {1: 5}, 2, ())), V2(1, 2)) == V2(  #223 (line in Coconut source)
        1, 10)  #224 (line in Coconut source)
    assert view(ey.el, v) == 2 and (isinstance)(ey, E)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_optics)  #217 (line in Coconut source)


def test_additive() -> None:  #229 (line in Coconut source)
    assert (_coconut_op_U5e_U2b_U5e)(V2(1, 2), V2(3, 4)) == V2(4, 6) and (_coconut_op_U5e_U2d_U5e)(V2(1, 2), V2(3, 4)) == V2(-2, -2)  #230 (line in Coconut source)
    assert (_coconut_op_U2a_U5e)(2, V2(1, 2)) == (_coconut_op_U5e_U2a)(V2(1, 2), 2) == V2(2, 4) and (_coconut_op_U5e_U2f)(V2(2, 4), 2) == V2(1, 2)  #231 (line in Coconut source)
    # what's missing is 0, for what can be any size:
    assert (_coconut_op_U5e_U2b_U5e)([1, 2], [10,]) == [11, 2] and (_coconut_op_U5e_U2d_U5e)([1,], [10, 20]) == [-9, -20]  #233 (line in Coconut source)
    assert ((_coconut_op_U5e_U2b_U5e)(  #234 (line in Coconut source)
        {"a": 1}, {"a": 2, "b": 3}) == {"a": 3, "b": 3}  #235 (line in Coconut source)
        and (_coconut_op_U5e_U2d_U5e)({"a": 1}, {"b": 3}) == {"a": 1, "b": -3})  #236 (line in Coconut source)
    assert ((_coconut_op_U5e_U2b_U5e)(Just(1),  #238 (line in Coconut source)
        Just(2)) == Just(3)  #239 (line in Coconut source)
        and (_coconut_op_U5e_U2b_U5e)(Just(1), nothing) == Just(1)  #240 (line in Coconut source)
        and (_coconut_op_U5e_U2d_U5e)(nothing, Just(1)) == Just(-1))  #241 (line in Coconut source)
    assert (  #243 (line in Coconut source)
        ((_coconut_op_U5e_U2b_U5e)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ()))))(5) == 16  #244 (line in Coconut source)
        and (_coconut_op_U5e_U2b_U5e)((1 + 2j), (3 + 4j)) == 4 + 6j  #245 (line in Coconut source)
        and (_coconut_op_U2a_U5e)(2, (1 + 2j)) == 2 + 4j)  #246 (line in Coconut source)
    assert (_coconut_op_U5e_U2b_U5e)(Compose([[1,], [2, 3]]), Compose([[10, 20],])) == Compose([[11, 20], [2, 3]])  #248 (line in Coconut source)
    assert (_coconut_op_U5e_U2d_U5e)(Pair([1,], V2(1, 2)), Pair([1, 2], V2(1, 1))) == Pair([0, -2], V2(0, 1))  #249 (line in Coconut source)
    assert (  #250 (line in Coconut source)
        liftI2((_coconut.operator.mul), {"a": 2, "b": 3}, {"b": 4}) == {"b": 12}  #251 (line in Coconut source)
        and liftI2((_coconut.operator.mul), [1, 2, 3], [4, 5]) == [4, 10])  #252 (line in Coconut source)
    assert (zero(V2), zero(V3(1, 2, 3)), zero([1,]), zero({1: 2}), zero(Just(1)), zero(1j)) == (  #254 (line in Coconut source)
        V2(0, 0), V3(0, 0, 0), [], {}, nothing, 0)  #255 (line in Coconut source)
    assert (  #257 (line in Coconut source)
        lerp(0.25, V2(4, 0), V2(0, 4)) == V2(3.0, 1.0)  #258 (line in Coconut source)
        and lerp(0.25, P(V2(4, 0)), P(V2(0, 4))) == P(V2(3.0, 1.0)))  #259 (line in Coconut source)
    assert sumV([V2(1, 2), V2(3, 4), V2(5, 6)]) == V2(9, 12)  #261 (line in Coconut source)
    assert V2(1, 2) + zero(V2) == V2(1, 2)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_additive)  #229 (line in Coconut source)


def test_bases() -> None:  #265 (line in Coconut source)
    assert basis(V2) == [V2(1, 0), V2(0, 1)] and basisFor([5, 6]) == [[1, 0], [0, 1]]  #266 (line in Coconut source)
    assert scaled(V2(2, 3)) == V2(V2(2, 0), V2(0, 3)) and unit(V3, _y) == V3(0, 1, 0)  #267 (line in Coconut source)
    assert outer(V2(1, 2), V3(1, 10, 100)) == V2(V3(1, 10, 100), V3(2, 20, 200))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bases)  #265 (line in Coconut source)


def test_metric() -> None:  #271 (line in Coconut source)
    assert (  #272 (line in Coconut source)
        dot(V3(1, 2, 3), V3(4, 5, 6)) == 32 == dot([1, 2, 3], [4, 5, 6, 7])  #273 (line in Coconut source)
        and dot({"a": 2}, {"a": 3, "b": 4}) == 6)  #274 (line in Coconut source)
    assert (  #276 (line in Coconut source)
        norm(V2(3, 4)) == 5 == norm([3, 4])  #277 (line in Coconut source)
        and norm(3 + 4j) == 5  #278 (line in Coconut source)
        and quadrance(V2(3, 4)) == 25)  #279 (line in Coconut source)
    assert distance(V2(1, 1), V2(4, 5)) == 5 and qd(V2(1, 1), V2(4, 5)) == 25  #281 (line in Coconut source)
    assert (  #282 (line in Coconut source)
        close(normalize(V2(3, 4)), V2(0.6, 0.8))  #283 (line in Coconut source)
        and normalize(V2(0, 0)) == V2(0, 0)  #284 (line in Coconut source)
        and normalize(V2(1, 0)) == V2(1, 0))  #285 (line in Coconut source)
    assert (  #287 (line in Coconut source)
        project(V2(1, 0), V2(3, 4)) == V2(3, 0)  #288 (line in Coconut source)
        and nearZero(1e-13)  #289 (line in Coconut source)
        and nearZero(V2(1e-7, 0))  #290 (line in Coconut source)
        and not nearZero(V2(1, 0)))  #291 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: dot(V2(1, 2), V3(1, 2, 3)))), TypeError)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_metric)  #271 (line in Coconut source)


def test_directions() -> None:  #296 (line in Coconut source)
    assert (  #297 (line in Coconut source)
        cross(V3(1, 0, 0), V3(0, 1, 0)) == V3(0, 0, 1)  #298 (line in Coconut source)
        and triple(V3(1, 0, 0), V3(0, 2, 0), V3(0, 0, 3)) == 6)  #299 (line in Coconut source)
    assert perp(V2(1, 0)) == V2(0, 1) and crossZ(V2(1, 0), V2(0, 1)) == 1  #301 (line in Coconut source)
    assert close(unangle(angle(4.0)), 4.0) and close(angle(pi / 2), V2(0, 1))  #302 (line in Coconut source)
    assert (  #303 (line in Coconut source)
        vector(V3(1, 2, 3)) == V4(1, 2, 3, 0)  #304 (line in Coconut source)
        and normalizePoint(V4(2, 4, 6, 2)) == V3(1, 2, 3))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_directions)  #296 (line in Coconut source)


def test_matrices() -> None:  #309 (line in Coconut source)
    m = V2(V2(1, 2), V2(3, 4))  #310 (line in Coconut source)
    assert ((_coconut_op_U21_U2a)(  #311 (line in Coconut source)
        m, V2(1, 1)) == V2(3, 7)  #312 (line in Coconut source)
        and (_coconut_op_U2a_U21)(V2(1, 1), m) == V2(4, 6)  #313 (line in Coconut source)
        and (_coconut_op_U21_U2a_U21)(m, m) == V2(V2(7, 10), V2(15, 22)))  #314 (line in Coconut source)
    assert (_coconut_op_U21_U2a_U21)(V2(V3(1, 2, 3), V3(4, 5, 6)), V3(V2(1, 2), V2(3, 4), V2(5, 6))) == V2(  #316 (line in Coconut source)
        V2(22, 28), V2(49, 64))  #317 (line in Coconut source)
    assert (_coconut_op_U21_U2a_U21)([[1, 2, 3],], [[1,], [2,], [3,]]) == [[14,],] and (_coconut_op_U21_U2a)([[1, 2], [3, 4]], [1, 1]) == [  #319 (line in Coconut source)
        3, 7]  #320 (line in Coconut source)
    assert (_coconut_op_U21_U2a_U21)(m, identity(V2)) == m == (_coconut_op_U21_U2a_U21)(identity(V2), m) and identity([0, 0]) == [  #322 (line in Coconut source)
        [1, 0], [0, 1]]  #323 (line in Coconut source)
    assert ((_coconut_op_U21_U2b_U21)(  #325 (line in Coconut source)
        m, m) == (_coconut_op_U21_U21_U2a)(m, 2) == (_coconut_op_U2a_U21_U21)(2, m)  #326 (line in Coconut source)
        and (_coconut_op_U21_U2d_U21)(m, m) == V2(zero(V2), zero(V2))  #327 (line in Coconut source)
        and (_coconut_op_U21_U21_U2f)(((_coconut_op_U21_U21_U2a)(m, 2)), 2) == m)  #328 (line in Coconut source)
    # sparse matrices are mappings:
    assert (_coconut_op_U21_U2a_U21)({"a": {"x": 2}}, {"x": {"q": 5}, "y": {"r": 1}}) == {"a": {"q": 10}}  #331 (line in Coconut source)
    assert transpose(V2(V3(1, 2, 3), V3(4, 5, 6))) == V3(V2(1, 4), V2(2, 5), V2(3, 6)) and transpose([[1, 2],]) == [[1,], [2,]]  #332 (line in Coconut source)
    assert adjoint(V2(V2(1j, 2), V2(3, 4))) == V2(V2(-1j, 3), V2(2, 4))  #335 (line in Coconut source)
    assert (  #336 (line in Coconut source)
        (trace(m), diagonal(m), frobenius(m)) == (5, V2(1, 4), 30)  #337 (line in Coconut source)
        and trace([[1, 2], [3, 4]]) == 5)  #338 (line in Coconut source)
    assert view(column(_y), m) == V2(2, 4) and set(column(_x), V2(8, 9), m) == V2(  #340 (line in Coconut source)
        V2(8, 2), V2(9, 4))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_matrices)  #309 (line in Coconut source)


def test_transformations() -> None:  #345 (line in Coconut source)
    move = mkTransformation(axisAngle(V3(0, 0, 1), pi / 2), V3(0, 0, 5))  #346 (line in Coconut source)
    assert close((_coconut_op_U21_U2a)(move, point(V3(1, 0, 0))), V4(0, 1, 5, 1)) and close((_coconut_op_U21_U2a)(  #347 (line in Coconut source)
        move, vector(V3(1, 0, 0))), V4(0, 1, 0, 0))  #348 (line in Coconut source)
    assert view(translation, move) == V3(0, 0, 5) and view(translation, set(translation, V3(1, 2, 3), move)) == V3(  #350 (line in Coconut source)
        1, 2, 3)  #351 (line in Coconut source)
    assert close(view(_m33, move), V3(V3(0, -1, 0), V3(1, 0, 0), V3(0, 0, 1)))  #353 (line in Coconut source)
    assert m33_to_m44(identity(V3)) == identity(V4)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_transformations)  #345 (line in Coconut source)


def test_determinants_and_inverses() -> None:  #357 (line in Coconut source)
    m2 = V2(V2(1, 2), V2(3, 4))  #358 (line in Coconut source)
    m3 = V3(V3(0, 2, 3), V3(4, 5, 6), V3(7, 8, 10))  #359 (line in Coconut source)
    m4 = V4(V4(0, 2, 3, 1), V4(4, 5, 6, 0), V4(7, 8, 10, 2), V4(1, 0, 2, 5))  #360 (line in Coconut source)
    small = [  #361 (line in Coconut source)
        (m2, det22, inv22, identity(V2)),  #362 (line in Coconut source)
        (m3, det33, inv33, identity(V3)),  #363 (line in Coconut source)
        (m4, det44, inv44, identity(V4))]  #364 (line in Coconut source)
    assert [det(m) for m, det, _, _ in small] == [-2, -5, 17]  #366 (line in Coconut source)
    assert all(  #367 (line in Coconut source)
        (close((_coconut_op_U21_U2a_U21)(m, inverse(m)), one) and close((_coconut_op_U21_U2a_U21)(inverse(m), m), one)  #368 (line in Coconut source)
        for m, _, inverse, one in small))  #369 (line in Coconut source)
    # and by LU decomposition, for any size; these have 0 at the top left, or somewhere that turns into one:
    assert all(  #372 (line in Coconut source)
        (close(luDet(m), det(m)) and close(luInv(m), inverse(m))  #373 (line in Coconut source)
        for m, det, inverse, _ in small))  #374 (line in Coconut source)
    exact = [  #376 (line in Coconut source)
        [Fraction(x) for x in row]  #377 (line in Coconut source)
        for row in (  #378 (line in Coconut source)
            [0, 2, 1, 3, 1],  #379 (line in Coconut source)
            [1, 2, 0, 1, 4],  #380 (line in Coconut source)
            [2, 4, 1, 0, 1],  #381 (line in Coconut source)
            [0, 1, 5, 2, 2],  #382 (line in Coconut source)
            [3, 1, 1, 1, 1])]  #383 (line in Coconut source)
    answer = luSolve(exact, [1, 2, 3, 4, 5])  #386 (line in Coconut source)
    assert (_coconut_op_U21_U2a)(exact, answer) == [1, 2, 3, 4, 5] and (_coconut_op_U21_U2a_U21)(exact, luInv(exact)) == identity(  #387 (line in Coconut source)
        exact)  #388 (line in Coconut source)
    assert luDet([[1, 2], [2, 4]]) == 0  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_determinants_and_inverses)  #357 (line in Coconut source)


def test_lu() -> None:  #393 (line in Coconut source)
    m = V3(V3(2, -1, 0), V3(-1, 2, -1), V3(0, -1, 2))  #394 (line in Coconut source)
    lower, upper = lu(m)  #395 (line in Coconut source)
    assert (  #396 (line in Coconut source)
        close((_coconut_op_U21_U2a_U21)(lower, upper), m)  #397 (line in Coconut source)
        and (lower.x.y, lower.x.z, lower.y.z) == (0, 0, 0)  #398 (line in Coconut source)
        and diagonal(upper) == V3(1, 1, 1))  #399 (line in Coconut source)
    assert close(  #401 (line in Coconut source)
        backwardSub(upper, forwardSub(lower, V3(1, 2, 3))), luSolve(m, V3(1, 2, 3)))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lu)  #393 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def close_quaternions(q: T.Any, r: T.Any) -> bool:  #406 (line in Coconut source)
    return _coconut_tail_call_of(close)(  #406 (line in Coconut source)
        list(q._elements()), list(r._elements()))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(close_quaternions)  #406 (line in Coconut source)


def test_quaternions() -> None:  #411 (line in Coconut source)
    i, j, k = (Quaternion(0, V3(*v)) for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))  #412 (line in Coconut source)
    assert (  #413 (line in Coconut source)
        i * j == k  #414 (line in Coconut source)
        and j * i == -k  #415 (line in Coconut source)
        and i * i == Quaternion(-1, V3(0, 0, 0)) == j**2 == k * k)  #416 (line in Coconut source)
    q = Quaternion(1.0, V3(2.0, 3.0, 4.0))  #418 (line in Coconut source)
    assert (  #419 (line in Coconut source)
        q + 1 == Quaternion(2, q.v)  #420 (line in Coconut source)
        and 2 * q == q * 2 == Quaternion(2, V3(4, 6, 8))  #421 (line in Coconut source)
        and q - q == 0 * q)  #422 (line in Coconut source)
    assert close_quaternions(q * (1 / q), Quaternion(1, V3(0, 0, 0))) and close_quaternions(  #424 (line in Coconut source)
        q / q, Quaternion(1, V3(0, 0, 0)))  #425 (line in Coconut source)
    assert (  #427 (line in Coconut source)
        q.conjugate() == Quaternion(1, V3(-2, -3, -4))  #428 (line in Coconut source)
        and quadrance(q) == 30  #429 (line in Coconut source)
        and close(absi(q), sqrt(29)))  #430 (line in Coconut source)
    assert (view(_x, q), view(_w, q), view(_ijk, q)) == (2, 1, V3(2, 3, 4)) and fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), q) == Quaternion(  #432 (line in Coconut source)
        2, V3(3, 4, 5))  #433 (line in Coconut source)
    assert bind(q, lambda x: Quaternion(x, V3(x, 2 * x, 3 * x))) == Quaternion(  #435 (line in Coconut source)
        1, V3(2, 6, 12))  #436 (line in Coconut source)
    assert close_quaternions(q**3, q * q * q) and close_quaternions(q**-2, 1 / (q * q))  #438 (line in Coconut source)
    assert close_quaternions(q**0.5, sqrt(q)) and close_quaternions(sqrt(q) * sqrt(q), q)  #439 (line in Coconut source)
    assert close_quaternions(  #440 (line in Coconut source)
        sqrt(Quaternion(-4.0, V3(0.0, 0.0, 0.0)))**2, Quaternion(-4, V3(0, 0, 0)))  #441 (line in Coconut source)
    assert close_quaternions(exp(log(q)), q) and close_quaternions(  #443 (line in Coconut source)
        exp(log(Quaternion(-2.0, V3(0.0, 0.0, 0.0)))), Quaternion(-2, V3(0, 0, 0)))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quaternions)  #411 (line in Coconut source)


@pytest.mark.parametrize("func, expected", [  #448 (line in Coconut source)
    (exp, cmath.exp),  #449 (line in Coconut source)
    (log, cmath.log),  #450 (line in Coconut source)
    (sqrt, cmath.sqrt),  #451 (line in Coconut source)
    (sin, cmath.sin),  #452 (line in Coconut source)
    (cos, cmath.cos),  #453 (line in Coconut source)
    (tan, cmath.tan),  #454 (line in Coconut source)
    (asin, cmath.asin),  #455 (line in Coconut source)
    (acos, cmath.acos),  #456 (line in Coconut source)
    (atan, cmath.atan),  #457 (line in Coconut source)
    (sinh, cmath.sinh),  #458 (line in Coconut source)
    (cosh, cmath.cosh),  #459 (line in Coconut source)
    (tanh, cmath.tanh), (asinh, cmath.asinh), (acosh, cmath.acosh), (atanh, cmath.atanh)])  #460 (line in Coconut source)
def test_functions_of_quaternions_are_those_of_complex_numbers(  #462 (line in Coconut source)
    func: T.Any,  #463 (line in Coconut source)
    expected: _coconut.typing.Callable[[complex], complex]  #464 (line in Coconut source)
    ) -> None:  #465 (line in Coconut source)
    along = V3(1.0, 2.0, 2.0) / 3.0  #466 (line in Coconut source)
    assert all(  #467 (line in Coconut source)
        (close_quaternions(  #468 (line in Coconut source)
            func(Quaternion(z.real, along * z.imag)), Quaternion(w.real, along * w.imag))  #469 (line in Coconut source)
        for z in (0.3 + 0.7j, -1.2 + 0.4j, 2.0 + 1.5j) for w in (expected(z),)))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions_of_quaternions_are_those_of_complex_numbers)  #448 (line in Coconut source)


def test_quaternions_along_an_axis() -> None:  #475 (line in Coconut source)
    q, u = Quaternion(2.0, V3(0.0, 0.0, 0.0)), Quaternion(0.0, V3(0.0, 3.0, 0.0))  #476 (line in Coconut source)
    assert close_quaternions(  #477 (line in Coconut source)
        asinq(q, u), Quaternion(cmath.asin(2).real, V3(0, cmath.asin(2).imag, 0)))  #478 (line in Coconut source)
    assert close_quaternions(  #480 (line in Coconut source)
        acosq(q, u), Quaternion(cmath.acos(2).real, V3(0, cmath.acos(2).imag, 0)))  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_quaternions_along_an_axis)  #475 (line in Coconut source)


def test_rotations() -> None:  #485 (line in Coconut source)
    turn = axisAngle(V3(0, 0, 2), pi / 2)  #486 (line in Coconut source)
    assert close(rotate(turn, V3(1, 0, 0)), V3(0, 1, 0)) and close((_coconut_op_U21_U2a)(  #487 (line in Coconut source)
        fromQuaternion(turn), V3(1, 0, 0)), V3(0, 1, 0))  #488 (line in Coconut source)
    other = axisAngle(V3(1, 2, 3), 1.2)  #490 (line in Coconut source)
    v = V3(0.3, -2, 5)  #491 (line in Coconut source)
    assert close(rotate(turn * other, v), rotate(turn, rotate(other, v)))  #492 (line in Coconut source)
    assert close((_coconut_op_U21_U2a)(fromQuaternion(other), v), rotate(other, v)) and close(  #493 (line in Coconut source)
        det33(fromQuaternion(other)), 1)  #494 (line in Coconut source)
    still = axisAngle(V3(0, 0, 1), 0)  #496 (line in Coconut source)
    assert close_quaternions(slerp(still, turn, 0.5), axisAngle(V3(0, 0, 1), pi / 4))  #497 (line in Coconut source)
    assert close_quaternions(slerp(still, turn, 0), still) and close_quaternions(  #498 (line in Coconut source)
        slerp(still, turn, 1), turn)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rotations)  #485 (line in Coconut source)


def test_projections() -> None:  #503 (line in Coconut source)
    pairs = [  #504 (line in Coconut source)
        (perspective(1.2, 1.5, 0.1, 50), inversePerspective(1.2, 1.5, 0.1, 50)),  #505 (line in Coconut source)
        (infinitePerspective(1.2, 1.5, 0.1), inverseInfinitePerspective(1.2, 1.5, 0.1)),  #506 (line in Coconut source)
        (frustum(-1, 2, -3, 4, 1, 10), inverseFrustum(-1, 2, -3, 4, 1, 10)),  #507 (line in Coconut source)
        (ortho(-1, 2, -3, 4, 1, 10), inverseOrtho(-1, 2, -3, 4, 1, 10))]  #508 (line in Coconut source)
    assert [close((_coconut_op_U21_U2a_U21)(m, inverse), identity(V4)) for m, inverse in pairs] == [True,] * 4  #510 (line in Coconut source)
    assert close(  #511 (line in Coconut source)
        perspective(2 * math.atan(0.5), 2, 1, 10), frustum(-1, 1, -0.5, 0.5, 1, 10))  #512 (line in Coconut source)
    # the near and far ends are at -1 and 1:
    assert close([  #515 (line in Coconut source)
            normalizePoint((_coconut_op_U21_U2a)(perspective(1.2, 1.5, 0.1, 50), point(V3(0, 0, z)))).z  #517 (line in Coconut source)
            for z in (-0.1, -50)],  #518 (line in Coconut source)
        [-1, 1])  #520 (line in Coconut source)
    look = lookAt(V3(0, 0, 5), V3(0, 0, 0), V3(0, 1, 0))  #522 (line in Coconut source)
    assert close((_coconut_op_U21_U2a)(look, point(V3(1, 2, 0))), V4(1, 2, -5, 1))  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_projections)  #503 (line in Coconut source)


def test_points() -> None:  #526 (line in Coconut source)
    p, q = P(V2(3, 4)), P(V2(1, 1))  #527 (line in Coconut source)
    assert (_coconut_op_U2e_U2d_U2e)(p, q) == V2(2, 3) and (_coconut_op_U2e_U2b_U5e)(q, V2(2, 3)) == p and (_coconut_op_U2e_U2d_U5e)(p, V2(2, 3)) == q  #528 (line in Coconut source)
    assert (  #529 (line in Coconut source)
        (qdA(P(V2(0, 0)), p), distanceA(P(V2(0, 0)), p)) == (25, 5)  #530 (line in Coconut source)
        and distanceA(V2(0, 0), V2(3, 4)) == 5)  #531 (line in Coconut source)
    assert (  #533 (line in Coconut source)
        origin(V2) == P(V2(0, 0)) and view(_x, p) == 3 and set(_y, 9, p) == P(V2(3, 9)))  #534 (line in Coconut source)
    assert (  #536 (line in Coconut source)
        view(relative(q), p) == V2(2, 3)  #537 (line in Coconut source)
        and view(_Point, V2(3, 4)) == p  #538 (line in Coconut source)
        and repr(p) == f"P({V2(3, 4)!r})")  #539 (line in Coconut source)
    assert over(relative(q), (_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), p) == P(V2(5, 7)) and fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), p) == P(V2(4, 5))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_points)  #526 (line in Coconut source)


def test_lines() -> None:  #544 (line in Coconut source)
    o, x, y, z = V3(0, 0, 0), V3(1, 0, 0), V3(0, 1, 0), V3(0, 0, 1)  #545 (line in Coconut source)
    across, up = plucker3D(o, x), plucker3D(o, y)  #546 (line in Coconut source)
    assert intersects(across, up) and passes(across, up) == Coplanar() and isLine(across)  #547 (line in Coconut source)
    beside = plucker3D(z, z + y)  #548 (line in Coconut source)
    assert not intersects(across, beside) and passes(across, beside) != passes(  #549 (line in Coconut source)
        across, plucker3D(z + y, z))  #550 (line in Coconut source)
    assert {passes(across, beside), passes(across, plucker3D(z + y, z))} == {  #552 (line in Coconut source)
        Clockwise(), Counterclockwise()}  #553 (line in Coconut source)
    assert (  #555 (line in Coconut source)
        parallel(across, plucker3D(y, y + x))  #556 (line in Coconut source)
        and not intersects(across, plucker3D(y, y + x))  #557 (line in Coconut source)
        and not parallel(across, up))  #558 (line in Coconut source)
    line = plucker3D(V3(5, 2, 0), V3(-3, 2, 0))  #560 (line in Coconut source)
    assert quadranceToOrigin(line) == 4 and close(closestToOrigin(line), V3(0, 2, 0))  #561 (line in Coconut source)
    assert (  #562 (line in Coconut source)
        coincides(line, -line)  #563 (line in Coconut source)
        and coincides_(line, 2 * line)  #564 (line in Coconut source)
        and not coincides_(line, -line)  #565 (line in Coconut source)
        and not coincides(line, across))  #566 (line in Coconut source)
    a, b = (  #568 (line in Coconut source)
        plucker(point(u), point(v))  #569 (line in Coconut source)
        for u, v in ((V3(1, 2, 3), V3(4, 6, 8)), (V3(1, 2, 3), V3(0, 1, 7))))  #570 (line in Coconut source)
    assert (  #572 (line in Coconut source)
        isotropic(a)  #573 (line in Coconut source)
        and isotropic(b)  #574 (line in Coconut source)
        and isotropic(a + b)  #575 (line in Coconut source)
        and not isotropic(Plucker(1, 0, 0, 0, 0, 1)))  #576 (line in Coconut source)
    assert (  #578 (line in Coconut source)
        view(p10, a) == -view(p01, a)  #579 (line in Coconut source)
        and view(p21, a) == -view(p12, a)  #580 (line in Coconut source)
        and view(p21, set(p21, 7, a)) == 7)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lines)  #544 (line in Coconut source)


def test_covectors() -> None:  #585 (line in Coconut source)
    first = Covector(lambda k: k("x"))  #586 (line in Coconut source)
    assert ((_coconut_op_U24_U2a)(  #587 (line in Coconut source)
        first, V2(3, 4)) == 3  #588 (line in Coconut source)
        and (_coconut_op_U24_U2a)((first + pure("y")), V2(3, 4)) == 7  #589 (line in Coconut source)
        and (_coconut_op_U24_U2a)((-first), V2(3, 4)) == -3)  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_covectors)  #585 (line in Coconut source)


def test_vectors_of_any_size() -> None:  #594 (line in Coconut source)
    v = V([1, 2, 3])  #595 (line in Coconut source)
    assert (  #596 (line in Coconut source)
        v + V([10, 20, 30]) == V([11, 22, 33])  #597 (line in Coconut source)
        and 2 * v == V([2, 4, 6])  #598 (line in Coconut source)
        and dim(v) == 3 == len(v))  #599 (line in Coconut source)
    assert dot(v, v) == 14 and fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), v) == V([2, 3, 4]) and list(v) == [1, 2, 3]  #601 (line in Coconut source)
    assert (fromVector(2, [1, 2]), fromVector(3, [1, 2])) == (Just(V([1, 2])), nothing)  #602 (line in Coconut source)
    assert (  #603 (line in Coconut source)
        toV(V2(1, 2)) == V([1, 2])  #604 (line in Coconut source)
        and fromV(V2, V([1, 2])) == V2(1, 2)  #605 (line in Coconut source)
        and sorted([V([2,]), V([1,])]) == [V([1,]), V([2,])])  #606 (line in Coconut source)
    assert ((_coconut_op_U21_U2a)(  #608 (line in Coconut source)
        identity(v), v) == v  #609 (line in Coconut source)
        and luDet(V([V([1, 2]), V([3, 4])])) == -2  #610 (line in Coconut source)
        and bind(v, lambda x: V([x, 2 * x, 3 * x])) == V([1, 4, 9]))  #611 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: v + V([1,]))), TypeError)  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vectors_of_any_size)  #594 (line in Coconut source)


def test_with_derivatives() -> None:  #616 (line in Coconut source)
    assert grad(quadrance, V3(1, 2, 3)) == V3(2, 4, 6) and close(  #617 (line in Coconut source)
        grad(norm, V2(3.0, 4.0)), V2(0.6, 0.8))  #618 (line in Coconut source)
    assert jacobian(lambda v: cross(v, V3(0, 0, 1)), V3(1, 2, 3)) == V3(  #620 (line in Coconut source)
        V3(0, 1, 0), V3(-1, 0, 0), V3(0, 0, 0))  #621 (line in Coconut source)
    # how fast something that's turning goes:
    assert close(diff(lambda t: rotate(axisAngle(V3(0, 0, 1), t), V3(1, 0, 0)).y, 0.0), 1)  #624 (line in Coconut source)
    assert close(diff(lambda t: det22(V2(V2(t, 1), V2(2, t))), 3), 6)  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_with_derivatives)  #616 (line in Coconut source)


def test_many_random_systems() -> None:  #628 (line in Coconut source)
    gen = random.Random(1)  #629 (line in Coconut source)
    systems = [(  #630 (line in Coconut source)
            [[gen.gauss(0, 1) for _ in range(n)] for _ in range(n)],  #632 (line in Coconut source)
            [gen.gauss(0, 1) for _ in range(n)])  #633 (line in Coconut source)
        for n in (1, 2, 5, 12, 25)]  #635 (line in Coconut source)
    assert all((close((_coconut_op_U21_U2a)(m, luSolve(m, v)), v, 1e-7) for m, v in systems))  #637 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_random_systems)  #628 (line in Coconut source)
