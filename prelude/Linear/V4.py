#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb959f91a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Linear/V4.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear.V4: vectors with four elements, such as the homogeneous coordinates
that 4x4 matrices of 3D transformations work on.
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

from prelude.Linear.Internal import E  #8 (line in Coconut source)
from prelude.Linear.Internal import Vector  #8 (line in Coconut source)
from prelude.Linear.Internal import component  #8 (line in Coconut source)
from prelude.Linear.Internal import components  #8 (line in Coconut source)
from prelude.Linear.V2 import V2  #9 (line in Coconut source)
from prelude.Linear.V3 import V3  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _x  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _y  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _xy  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _yx  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _z  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _xz  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _yz  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _zx  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _zy  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _xyz  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _xzy  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _yxz  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _yzx  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _zxy  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import _zyx  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import ex  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import ey  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Linear.V3 import ez  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #31 (line in Coconut source)
from prelude.base.deriving import Ord  #31 (line in Coconut source)
from prelude.base.deriving import Read  #31 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #44 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_V4(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0', '_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('x', 'y', 'z', 'w')  #35 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', y: '_coconut_typevar_A_0', z: '_coconut_typevar_A_0', w: '_coconut_typevar_A_0'):  #35 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_0':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def z(self) -> '_coconut_typevar_A_0':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def w(self) -> '_coconut_typevar_A_0':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields_V4(_coconut.NamedTuple("V4", [("x", '_coconut_typevar_A_0'), ("y", '_coconut_typevar_A_0'), ("z", '_coconut_typevar_A_0'), ("w", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
@deriving(Ord, Read)  #34 (line in Coconut source)
class V4(_coconut_data_fields_V4[_coconut_typevar_A_0], Vector[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
    """
    data V4 a = V4 !a !a !a !a
    """  #38 (line in Coconut source)

    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('x', 'y', 'z', 'w')  #35 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        x: _coconut_typevar_A_0  #35 (line in Coconut source)
        y: _coconut_typevar_A_0  #35 (line in Coconut source)
        z: _coconut_typevar_A_0  #35 (line in Coconut source)
        w: _coconut_typevar_A_0  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, z, w,) = _coconut.data_field_getters(4)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

    @_coconut_tco  #40 (line in Coconut source)
    def __fmap__(  #40 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> V4[_coconut_typevar_B_0]:  #41 (line in Coconut source)
        return _coconut_tail_call_of(V4)(  #40 (line in Coconut source)
            func(self.x), func(self.y), func(self.z), func(self.w))  #41 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __bind__(  #44 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0],  #45 (line in Coconut source)
        V4[_coconut_typevar_B_1]]) -> V4[_coconut_typevar_B_1]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(V4)(  #44 (line in Coconut source)
            func(self.x).x, func(self.y).y, func(self.z).z, func(self.w).w)  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'z', 'w'))  #44 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def _extended(v: V3[T.Any], w: T.Any) -> V4[T.Any]:  #49 (line in Coconut source)
    return _coconut_tail_call_of(V4)(v.x, v.y, v.z, w)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extended)  #49 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def vector(v: V3[T.Any]) -> V4[T.Any]:  #52 (line in Coconut source)
    """
    vector :: Num a => V3 a -> V4 a
    -- a direction in homogeneous coordinates, which moving doesn't change
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(_extended)(v, 0)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vector)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def point(v: V3[T.Any]) -> V4[T.Any]:  #60 (line in Coconut source)
    """
    point :: Num a => V3 a -> V4 a
    -- a place in homogeneous coordinates
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(_extended)(v, 1)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(point)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def normalizePoint(v: V4[T.Any]) -> V3[T.Any]:  #68 (line in Coconut source)
    """
    normalizePoint :: Fractional a => V4 a -> V3 a
    -- the place that some homogeneous coordinates are for
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(V3)(v.x / v.w, v.y / v.w, v.z / v.w)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalizePoint)  #68 (line in Coconut source)


_w = component("w")  #76 (line in Coconut source)
_xw = components(V2, "xw")  #77 (line in Coconut source)
_yw = components(V2, "yw")  #78 (line in Coconut source)
_zw = components(V2, "zw")  #79 (line in Coconut source)
_wx = components(V2, "wx")  #80 (line in Coconut source)
_wy = components(V2, "wy")  #81 (line in Coconut source)
_wz = components(V2, "wz")  #82 (line in Coconut source)
_xyw = components(V3, "xyw")  #83 (line in Coconut source)
_xzw = components(V3, "xzw")  #84 (line in Coconut source)
_xwy = components(V3, "xwy")  #85 (line in Coconut source)
_xwz = components(V3, "xwz")  #86 (line in Coconut source)
_yxw = components(V3, "yxw")  #87 (line in Coconut source)
_yzw = components(V3, "yzw")  #88 (line in Coconut source)
_ywx = components(V3, "ywx")  #89 (line in Coconut source)
_ywz = components(V3, "ywz")  #90 (line in Coconut source)
_zxw = components(V3, "zxw")  #91 (line in Coconut source)
_zyw = components(V3, "zyw")  #92 (line in Coconut source)
_zwx = components(V3, "zwx")  #93 (line in Coconut source)
_zwy = components(V3, "zwy")  #94 (line in Coconut source)
_wxy = components(V3, "wxy")  #95 (line in Coconut source)
_wxz = components(V3, "wxz")  #96 (line in Coconut source)
_wyx = components(V3, "wyx")  #97 (line in Coconut source)
_wyz = components(V3, "wyz")  #98 (line in Coconut source)
_wzx = components(V3, "wzx")  #99 (line in Coconut source)
_wzy = components(V3, "wzy")  #100 (line in Coconut source)
_xyzw = components(V4, "xyzw")  #101 (line in Coconut source)
_xywz = components(V4, "xywz")  #102 (line in Coconut source)
_xzyw = components(V4, "xzyw")  #103 (line in Coconut source)
_xzwy = components(V4, "xzwy")  #104 (line in Coconut source)
_xwyz = components(V4, "xwyz")  #105 (line in Coconut source)
_xwzy = components(V4, "xwzy")  #106 (line in Coconut source)
_yxzw = components(V4, "yxzw")  #107 (line in Coconut source)
_yxwz = components(V4, "yxwz")  #108 (line in Coconut source)
_yzxw = components(V4, "yzxw")  #109 (line in Coconut source)
_yzwx = components(V4, "yzwx")  #110 (line in Coconut source)
_ywxz = components(V4, "ywxz")  #111 (line in Coconut source)
_ywzx = components(V4, "ywzx")  #112 (line in Coconut source)
_zxyw = components(V4, "zxyw")  #113 (line in Coconut source)
_zxwy = components(V4, "zxwy")  #114 (line in Coconut source)
_zyxw = components(V4, "zyxw")  #115 (line in Coconut source)
_zywx = components(V4, "zywx")  #116 (line in Coconut source)
_zwxy = components(V4, "zwxy")  #117 (line in Coconut source)
_zwyx = components(V4, "zwyx")  #118 (line in Coconut source)
_wxyz = components(V4, "wxyz")  #119 (line in Coconut source)
_wxzy = components(V4, "wxzy")  #120 (line in Coconut source)
_wyxz = components(V4, "wyxz")  #121 (line in Coconut source)
_wyzx = components(V4, "wyzx")  #122 (line in Coconut source)
_wzxy = components(V4, "wzxy")  #123 (line in Coconut source)
_wzyx = components(V4, "wzyx")  #124 (line in Coconut source)

ew: E = E(_w)  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


__all__ = [  #129 (line in Coconut source)
    "V4",  #130 (line in Coconut source)
    "vector",  #131 (line in Coconut source)
    "point",  #132 (line in Coconut source)
    "normalizePoint",  #133 (line in Coconut source)
    "_x",  #134 (line in Coconut source)
    "_y",  #135 (line in Coconut source)
    "_xy",  #136 (line in Coconut source)
    "_yx",  #137 (line in Coconut source)
    "_z",  #138 (line in Coconut source)
    "_xz",  #139 (line in Coconut source)
    "_yz",  #140 (line in Coconut source)
    "_zx",  #141 (line in Coconut source)
    "_zy",  #142 (line in Coconut source)
    "_xyz",  #143 (line in Coconut source)
    "_xzy",  #144 (line in Coconut source)
    "_yxz",  #145 (line in Coconut source)
    "_yzx",  #146 (line in Coconut source)
    "_zxy",  #147 (line in Coconut source)
    "_zyx",  #148 (line in Coconut source)
    "ex",  #149 (line in Coconut source)
    "ey",  #150 (line in Coconut source)
    "ez",  #151 (line in Coconut source)
    "_w",  #152 (line in Coconut source)
    "_xw",  #153 (line in Coconut source)
    "_yw",  #154 (line in Coconut source)
    "_zw",  #155 (line in Coconut source)
    "_wx",  #156 (line in Coconut source)
    "_wy",  #157 (line in Coconut source)
    "_wz",  #158 (line in Coconut source)
    "_xyw",  #159 (line in Coconut source)
    "_xzw",  #160 (line in Coconut source)
    "_xwy",  #161 (line in Coconut source)
    "_xwz",  #162 (line in Coconut source)
    "_yxw",  #163 (line in Coconut source)
    "_yzw",  #164 (line in Coconut source)
    "_ywx",  #165 (line in Coconut source)
    "_ywz",  #166 (line in Coconut source)
    "_zxw",  #167 (line in Coconut source)
    "_zyw",  #168 (line in Coconut source)
    "_zwx",  #169 (line in Coconut source)
    "_zwy",  #170 (line in Coconut source)
    "_wxy",  #171 (line in Coconut source)
    "_wxz",  #172 (line in Coconut source)
    "_wyx",  #173 (line in Coconut source)
    "_wyz",  #174 (line in Coconut source)
    "_wzx",  #175 (line in Coconut source)
    "_wzy",  #176 (line in Coconut source)
    "_xyzw",  #177 (line in Coconut source)
    "_xywz",  #178 (line in Coconut source)
    "_xzyw",  #179 (line in Coconut source)
    "_xzwy",  #180 (line in Coconut source)
    "_xwyz",  #181 (line in Coconut source)
    "_xwzy",  #182 (line in Coconut source)
    "_yxzw",  #183 (line in Coconut source)
    "_yxwz",  #184 (line in Coconut source)
    "_yzxw",  #185 (line in Coconut source)
    "_yzwx",  #186 (line in Coconut source)
    "_ywxz",  #187 (line in Coconut source)
    "_ywzx",  #188 (line in Coconut source)
    "_zxyw",  #189 (line in Coconut source)
    "_zxwy",  #190 (line in Coconut source)
    "_zyxw",  #191 (line in Coconut source)
    "_zywx",  #192 (line in Coconut source)
    "_zwxy",  #193 (line in Coconut source)
    "_zwyx",  #194 (line in Coconut source)
    "_wxyz",  #195 (line in Coconut source)
    "_wxzy",  #196 (line in Coconut source)
    "_wyxz",  #197 (line in Coconut source)
    "_wyzx",  #198 (line in Coconut source)
    "_wzxy",  #199 (line in Coconut source)
    "_wzyx",  #200 (line in Coconut source)
    "ew"]  #201 (line in Coconut source)
