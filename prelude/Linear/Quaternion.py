#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7b7a8053

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Linear/Quaternion.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear.Quaternion: quaternions, which are numbers with three imaginary parts, and
stand for rotations in three dimensions.

    turn = axisAngle(V3(0.0, 0.0, 1.0), pi / 2)     # a quarter turn around z
    rotate(turn, V3(1.0, 0.0, 0.0))                 # V3(0.0, 1.0, 0.0), nearly
    slerp(q, r, 0.5)                                # halfway between two

exp, sqrt, and the prelude's other functions of numbers work on them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import builtins as _builtins  #12 (line in Coconut source)
import cmath as _cmath  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.base.deriving import Ord  #16 (line in Coconut source)
from prelude.base.deriving import Read  #16 (line in Coconut source)
from prelude.base.num import acos  #17 (line in Coconut source)
from prelude.base.num import atan2  #17 (line in Coconut source)
from prelude.base.num import cos  #17 (line in Coconut source)
from prelude.base.num import cosh  #17 (line in Coconut source)
from prelude.base.num import exp  #17 (line in Coconut source)
from prelude.base.num import log  #17 (line in Coconut source)
from prelude.base.num import pi  #17 (line in Coconut source)
from prelude.base.num import sin  #17 (line in Coconut source)
from prelude.base.num import sinh  #17 (line in Coconut source)
from prelude.base.num import sqrt  #17 (line in Coconut source)
from prelude.base.num import tan  #17 (line in Coconut source)
from prelude.base.num import tanh  #17 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #18 (line in Coconut source)
from prelude.Linear.Internal import E  #19 (line in Coconut source)
from prelude.Linear.Internal import Vector  #19 (line in Coconut source)
from prelude.Linear.Internal import component  #19 (line in Coconut source)
from prelude.Linear.Metric import dot  #20 (line in Coconut source)
from prelude.Linear.Metric import norm  #20 (line in Coconut source)
from prelude.Linear.Metric import normalize  #20 (line in Coconut source)
from prelude.Linear.Metric import quadrance  #20 (line in Coconut source)
from prelude.Linear.V3 import V3  #21 (line in Coconut source)
from prelude.Linear.V3 import cross  #21 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U2a_U5e  #22 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #52 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_Quaternion(_coconut.data_ops, _coconut.typing.Tuple['_coconut_typevar_A_0', 'V3[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
        __match_args__ = ('e', 'v')  #26 (line in Coconut source)
        def __new__(cls, e: '_coconut_typevar_A_0', v: 'V3[_coconut_typevar_A_0]'):  #26 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def e(self) -> '_coconut_typevar_A_0':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def v(self) -> 'V3[_coconut_typevar_A_0]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_Quaternion(_coconut.typing.NamedTuple("Quaternion", [("e", '_coconut_typevar_A_0'), ("v", 'V3[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
@deriving(Ord, Read)  #25 (line in Coconut source)
class Quaternion(_coconut_data_fields_Quaternion[_coconut_typevar_A_0], Vector[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    data Quaternion a = Quaternion !a !(V3 a)
    -- the real part, and the imaginary ones. Unlike other vectors, quaternions
    --  have a product of their own, and a number by itself is only the real part.
    """  #31 (line in Coconut source)

    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('e', 'v')  #26 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        e: _coconut_typevar_A_0  #26 (line in Coconut source)
        v: V3[_coconut_typevar_A_0]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (e, v,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

    @classmethod  #33 (line in Coconut source)
    def _positions(cls) -> T.Tuple[str, ...]:  #34 (line in Coconut source)
        return ("e", "i", "j", "k")  #34 (line in Coconut source)


    def _elements(self) -> T.Tuple[T.Any, ...]:  #36 (line in Coconut source)
        return (self.e, *self.v._elements())  #36 (line in Coconut source)


    @classmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def _of(cls, elements: _coconut.typing.Iterable[T.Any]) -> Quaternion[T.Any]:  #39 (line in Coconut source)
        _coconut_where_e_0, *_coconut_where_v_0 = elements  #41 (line in Coconut source)

        return _coconut_tail_call_of(Quaternion)(_coconut_where_e_0, V3(*_coconut_where_v_0))  #40 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def _with(self, elements: _coconut.typing.Iterable[T.Any]) -> Quaternion[T.Any]:  #43 (line in Coconut source)
        return _coconut_tail_call_of(self._of)(elements)  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def _coerce(self, x: T.Any) -> Quaternion[T.Any]:  #45 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(x, V3(0, 0, 0))  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def _component(self, name: str) -> T.Any:  #47 (line in Coconut source)
        if name == "w":  #47 (line in Coconut source)
            return self.e  #47 (line in Coconut source)
        return _coconut_tail_call_of(self.v._component)(name)  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def _with_component(self, name: str, x: T.Any) -> Quaternion[T.Any]:  #49 (line in Coconut source)
        if name == "w":  #50 (line in Coconut source)
            return _coconut_tail_call_of(Quaternion)(x, self.v)  #50 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(self.e, self.v._with_component(name, x))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Quaternion[_coconut_typevar_B_0]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(func(self.e), self.v.__fmap__(func))  #52 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #54 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  # type: ignore[override]  #54 (line in Coconut source)
        return _coconut_tail_call_of(self._times)(other, self, other)  # type: ignore[override]  #54 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #56 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  # type: ignore[override]  #56 (line in Coconut source)
        return _coconut_tail_call_of(self._times)(other, other, self)  # type: ignore[override]  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def _times(self, other: T.Any, x: T.Any, y: T.Any) -> T.Any:  #58 (line in Coconut source)
        if (isinstance)(other, Quaternion):  #60 (line in Coconut source)
            return _coconut_tail_call_of(_product)(x, y)  #60 (line in Coconut source)
        if (hasattr)(other, "__iter__"):  #61 (line in Coconut source)
            return NotImplemented  #61 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_coconut_partial((_coconut.operator.mul), other))  #62 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #65 (line in Coconut source)
        if (isinstance)(other, Quaternion):  #67 (line in Coconut source)
            return _coconut_tail_call_of(_product)(self, other._reciprocal())  #67 (line in Coconut source)
        if (hasattr)(other, "__iter__"):  #68 (line in Coconut source)
            return NotImplemented  #68 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(lambda x: x / other)  #69 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Any:  #72 (line in Coconut source)
        return _coconut_tail_call_of(self._reciprocal().__mul__)(other)  #72 (line in Coconut source)


    def _reciprocal(self) -> T.Any:  #74 (line in Coconut source)
        return self.conjugate() / quadrance(self)  #74 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __pow__(self, other: T.Any) -> T.Any:  #76 (line in Coconut source)
        return _coconut_tail_call_of(_power)(self, other)  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> T.Any:  #78 (line in Coconut source)
        return _coconut_tail_call_of(exp)(self * log(other))  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def conjugate(self) -> Quaternion[T.Any]:  #80 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(self.e, -self.v)  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __abs__(self) -> T.Any:  #82 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(sqrt(quadrance(self)), V3(0, 0, 0))  #82 (line in Coconut source)


    def __signum__(self) -> T.Any:  #84 (line in Coconut source)
        _coconut_where_m_0 = quadrance(self)  #85 (line in Coconut source)

        return (self if _coconut_where_m_0 == 0 else self / sqrt(_coconut_where_m_0))  #84 (line in Coconut source)


    @_coconut_tco  #87 (line in Coconut source)
    def __exp__(self) -> T.Any:  #87 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(self, exp, lambda e, ai: (exp(e) * cos(ai), exp(e) * sin(ai)))  #87 (line in Coconut source)


    @_coconut_tco  #89 (line in Coconut source)
    def __log__(self) -> T.Any:  #89 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(self, _log_real, lambda e, ai: (log(_size(e, ai)), atan2(ai, e)))  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __sqrt__(self) -> T.Any:  #92 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(self, _sqrt_real, lambda e, ai: (sqrt((_size(e, ai) + e) / 2), sqrt((_size(e, ai) - e) / 2)))  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __sin__(self) -> T.Any:  #95 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(self, sin, lambda e, ai: (sin(e) * cosh(ai), cos(e) * sinh(ai)))  #95 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __cos__(self) -> T.Any:  #97 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(self, cos, lambda e, ai: (cos(e) * cosh(ai), -sin(e) * sinh(ai)))  #97 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __tan__(self) -> T.Any:  #99 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(self, tan, lambda e, ai: _scaled_down(cos(e)**2 + sinh(ai)**2, sin(e) * cos(e), sinh(ai) * cosh(ai)))  #100 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def __sinh__(self) -> T.Any:  #102 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(self, sinh, lambda e, ai: (sinh(e) * cos(ai), cosh(e) * sin(ai)))  #102 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def __cosh__(self) -> T.Any:  #104 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(self, cosh, lambda e, ai: (cosh(e) * cos(ai), sinh(e) * sin(ai)))  #104 (line in Coconut source)


    @_coconut_tco  #106 (line in Coconut source)
    def __tanh__(self) -> T.Any:  #106 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(self, tanh, lambda e, ai: _scaled_down(sinh(e)**2 + cos(ai)**2, sinh(e) * cosh(e), sin(ai) * cos(ai)))  #107 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def __asin__(self) -> T.Any:  #109 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.asin, self, _first_axis)  #109 (line in Coconut source)


    @_coconut_tco  #111 (line in Coconut source)
    def __acos__(self) -> T.Any:  #111 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.acos, self, _first_axis)  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __atan__(self) -> T.Any:  #113 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.atan, self, _first_axis)  #113 (line in Coconut source)


    @_coconut_tco  #115 (line in Coconut source)
    def __asinh__(self) -> T.Any:  #115 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.asinh, self, _first_axis)  #115 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def __acosh__(self) -> T.Any:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.acosh, self, _first_axis)  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __atanh__(self) -> T.Any:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.atanh, self, _first_axis)  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __log1p__(self) -> T.Any:  #121 (line in Coconut source)
        return _coconut_tail_call_of(log)(1 + self)  #121 (line in Coconut source)


    def __expm1__(self) -> T.Any:  #123 (line in Coconut source)
        return exp(self) - 1  #123 (line in Coconut source)


# Arithmetic:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('e', 'v'))  #123 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def _product(q: Quaternion[T.Any], r: Quaternion[T.Any]) -> Quaternion[T.Any]:  #129 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(q.e * r.e - dot(q.v, r.v), cross(q.v, r.v) + r.v * q.e + q.v * r.e)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product)  #129 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _power(q: T.Any, n: T.Any) -> T.Any:  #133 (line in Coconut source)
    """q ** n, which for an int is a product, and so is exact."""  #134 (line in Coconut source)
    if (isinstance)(n, int):  #135 (line in Coconut source)
        return _coconut_tail_call_of(_repeated)(q if n >= 0 else 1 / q, _builtins.abs(n))  #136 (line in Coconut source)
    return _coconut_tail_call_of(exp)(n * log(q))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_power)  #133 (line in Coconut source)


if TYPE_CHECKING:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def _repeated(q: T.Any, n: int) -> T.Any:  #140 (line in Coconut source)

        if n == 0:  #142 (line in Coconut source)
            return q._coerce(1)  #142 (line in Coconut source)
        _coconut_case_q_0 = q  #143 (line in Coconut source)
        if n % 2 == 0:  #143 (line in Coconut source)
            return _repeated(_coconut_case_q_0 * _coconut_case_q_0, n // 2)  #143 (line in Coconut source)
        return q * _repeated(q * q, n // 2)  #144 (line in Coconut source)


# Functions of a quaternion are those of the complex number that has the length of
#  its imaginary part as an imaginary part, which stays in the same direction:


else:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    @_coconut_match_params('0 q, n', {"q": 'T.Any', "n": 'int', "return": 'T.Any'})  #141 (line in Coconut source)
    def _repeated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #140 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #140 (line in Coconut source)
        while True:  #140 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #140 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #140 (line in Coconut source)
            if not _coconut_match_check_0:  #142 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("q" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                    if _coconut_match_args[1] == 0:  #142 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_args[0]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_match_check_0:  #142 (line in Coconut source)
                    q = _coconut_match_set_name_q  #142 (line in Coconut source)

                    return _coconut_tail_call_of(q._coerce)(1)  #142 (line in Coconut source)

            if not _coconut_match_check_0:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("q" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("q")  #143 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #143 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_0  #143 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_match_check_0:  #143 (line in Coconut source)
                    q = _coconut_match_set_name_q  #143 (line in Coconut source)
                    n = _coconut_match_set_name_n  #143 (line in Coconut source)
                    if n % 2 == 0:  #143 (line in Coconut source)

                        try:  #143 (line in Coconut source)
                            _coconut_tre_check_0 = _repeated is _coconut_recursive_func_0  #143 (line in Coconut source)
                        except _coconut.NameError:  #143 (line in Coconut source)
                            _coconut_tre_check_0 = False  #143 (line in Coconut source)
                        if _coconut_tre_check_0:  #143 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(q * q, n // 2)  #143 (line in Coconut source)
                            continue  #143 (line in Coconut source)
                        else:  #143 (line in Coconut source)
                            return _coconut_tail_call_of(_repeated)(q * q, n // 2)  #143 (line in Coconut source)

                    else:  #143 (line in Coconut source)
                        _coconut_match_check_0 = False  #143 (line in Coconut source)

            if not _coconut_match_check_0:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("q" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("q")  #144 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #144 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_2  #144 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_0 = True  #144 (line in Coconut source)
                if _coconut_match_check_0:  #144 (line in Coconut source)
                    q = _coconut_match_set_name_q  #144 (line in Coconut source)
                    n = _coconut_match_set_name_n  #144 (line in Coconut source)

                    return q * _repeated(q * q, n // 2)  #144 (line in Coconut source)







            if _coconut_match_check_0 is False:  #140 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _repeated:', _coconut_match_args, _coconut_match_kwargs)  #140 (line in Coconut source)
            return None  #140 (line in Coconut source)

    _coconut_recursive_func_0 = _repeated  #140 (line in Coconut source)



@_coconut_tco  #151 (line in Coconut source)
def _parts(q: Quaternion[T.Any], real: _coconut.typing.Callable[[T.Any], T.Any], func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #151 (line in Coconut source)
    """func of the real part and the length of the imaginary one, or real of a number with no imaginary part."""  #152 (line in Coconut source)
    size = quadrance(q.v)  #153 (line in Coconut source)
    if size == 0:  #154 (line in Coconut source)
        x = real(q.e)  #155 (line in Coconut source)
        if (isinstance)(x, Quaternion):  #156 (line in Coconut source)
            return x  #156 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(x, q.v)  #156 (line in Coconut source)
    length = sqrt(size)  #157 (line in Coconut source)
    e, along = func(q.e, length)  #158 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(e, q.v * (along / length))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #151 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _size(e: T.Any, ai: T.Any) -> T.Any:  #162 (line in Coconut source)
    return _coconut_tail_call_of(sqrt)(e * e + ai * ai)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #162 (line in Coconut source)


def _scaled_down(size: T.Any, x: T.Any, y: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #165 (line in Coconut source)
    return (x / size, y / size)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scaled_down)  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _log_real(x: T.Any) -> T.Any:  #168 (line in Coconut source)
    if x >= 0:  #169 (line in Coconut source)
        return _coconut_tail_call_of(log)(x)  #169 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(log(-x), V3(pi, 0, 0))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log_real)  #168 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _sqrt_real(x: T.Any) -> T.Any:  #172 (line in Coconut source)
    if x >= 0:  #173 (line in Coconut source)
        return _coconut_tail_call_of(sqrt)(x)  #173 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(0, V3(sqrt(-x), 0, 0))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sqrt_real)  #172 (line in Coconut source)


_first_axis: V3[T.Any] = V3(1.0, 0.0, 0.0)  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _by_complex(func: _coconut.typing.Callable[[complex], complex], q: Quaternion[T.Any], axis: V3[T.Any]) -> Quaternion[T.Any]:  #179 (line in Coconut source)
    """A function of complex numbers, whose imaginary part is along an axis if q doesn't have one."""  #180 (line in Coconut source)
    length = sqrt(quadrance(q.v))  #181 (line in Coconut source)
    z = func(complex(q.e, length))  #182 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(z.real, (q.v / length if length else axis) * z.imag)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_complex)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _cut(func: _coconut.typing.Callable[[complex], complex], q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #186 (line in Coconut source)
    return _coconut_tail_call_of(_by_complex)(func, q, normalize(u.v))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut)  #186 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def asinq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #190 (line in Coconut source)
    """
    asinq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    -- asin(q), where the imaginary part of the result is along that of u if
    --  q is a real number whose asin isn't
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.asin, q, u)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asinq)  #190 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def acosq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #199 (line in Coconut source)
    """
    acosq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.acos, q, u)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acosq)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def atanq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #206 (line in Coconut source)
    """
    atanq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.atan, q, u)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atanq)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def asinhq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #213 (line in Coconut source)
    """
    asinhq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.asinh, q, u)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asinhq)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def acoshq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #220 (line in Coconut source)
    """
    acoshq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.acosh, q, u)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acoshq)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def atanhq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #227 (line in Coconut source)
    """
    atanhq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.atanh, q, u)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atanhq)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def absi(q: Quaternion[T.Any]) -> T.Any:  #234 (line in Coconut source)
    """
    absi :: Floating a => Quaternion a -> a
    -- the length of the imaginary part
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(norm)(q.v)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absi)  #234 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def pow(q: Quaternion[T.Any], t: T.Any) -> Quaternion[T.Any]:  #242 (line in Coconut source)
    """
    pow :: RealFloat a => Quaternion a -> a -> Quaternion a
    -- a rotation done t times over, which doesn't need to be a whole number
    """  #246 (line in Coconut source)
    _coconut_where_turned_0: Quaternion[T.Any] = t * log(q)  #248 (line in Coconut source)


# Rotations:


    return _coconut_tail_call_of(exp)(_coconut_where_turned_0)  #247 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pow)  #242 (line in Coconut source)


def slerp(q: Quaternion[T.Any], p: Quaternion[T.Any], t: T.Any) -> Quaternion[T.Any]:  #254 (line in Coconut source)
    """
    slerp :: RealFloat a => Quaternion a -> Quaternion a -> a -> Quaternion a
    -- the rotation that's part of the way from q (for a t of 0) to p (for 1),
    --  at a constant speed and by the shortest way
    """  #259 (line in Coconut source)
    between = dot(q, p)  #260 (line in Coconut source)
    nearest = -p if between < 0 else p  #261 (line in Coconut source)
    if 1.0 - abs(between) < 1e-8:  #262 (line in Coconut source)
        return q  #263 (line in Coconut source)
    phi = acos(abs(between))  #264 (line in Coconut source)
    return (((_coconut_op_U2a_U5e)(sin((1 - t) * phi), q)) + ((_coconut_op_U2a_U5e)(sin(t * phi), nearest))) / sin(phi)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slerp)  #254 (line in Coconut source)


def rotate(q: Quaternion[T.Any], v: V3[T.Any]) -> V3[T.Any]:  #268 (line in Coconut source)
    """
    rotate :: (Conjugate a, RealFloat a) => Quaternion a -> V3 a -> V3 a
    -- v, turned by a quaternion of length 1
    """  #272 (line in Coconut source)
    return (q * Quaternion(0, v) * q.conjugate()).v  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #268 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def axisAngle(axis: V3[T.Any], theta: T.Any) -> Quaternion[T.Any]:  #276 (line in Coconut source)
    """
    axisAngle :: (Epsilon a, Floating a) => V3 a -> a -> Quaternion a
    -- a turn around an axis, anticlockwise when it points at you
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(cos(theta / 2), normalize(axis) * sin(theta / 2))  #281 (line in Coconut source)


# The parts, which complex numbers have the first two of:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisAngle)  #276 (line in Coconut source)


_e = lens(  #287 (line in Coconut source)
    lambda x: x.real if (isinstance)(x, complex) else x.e,  #288 (line in Coconut source)
    lambda x, e: complex(e, x.imag) if (isinstance)(x, complex) else Quaternion(e, x.v))  #289 (line in Coconut source)
_i = lens(  #291 (line in Coconut source)
    lambda x: x.imag if (isinstance)(x, complex) else x.v.x,  #292 (line in Coconut source)
    lambda x, i: complex(x.real, i) if (isinstance)(x, complex) else Quaternion(x.e, x.v._with_component("x", i)))  #293 (line in Coconut source)
_j = component("y")  #295 (line in Coconut source)
_k = component("z")  #296 (line in Coconut source)
_ijk = lens(((lambda _coconut_obj: _coconut_obj.v) if TYPE_CHECKING else _coconut.operator.attrgetter("v")), lambda q, v: Quaternion(q.e, v))  #297 (line in Coconut source)

ee: E = E(_e)  #299 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #299 (line in Coconut source)
ei: E = E(_i)  #300 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #300 (line in Coconut source)
ej: E = E(_j)  #301 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #301 (line in Coconut source)
ek: E = E(_k)  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)


__all__ = [  #305 (line in Coconut source)
    "_e",  #306 (line in Coconut source)
    "_i",  #307 (line in Coconut source)
    "_j",  #308 (line in Coconut source)
    "_k",  #309 (line in Coconut source)
    "_ijk",  #310 (line in Coconut source)
    "Quaternion",  #311 (line in Coconut source)
    "asinq",  #312 (line in Coconut source)
    "acosq",  #313 (line in Coconut source)
    "atanq",  #314 (line in Coconut source)
    "asinhq",  #315 (line in Coconut source)
    "acoshq",  #316 (line in Coconut source)
    "atanhq",  #317 (line in Coconut source)
    "absi",  #318 (line in Coconut source)
    "pow",  #319 (line in Coconut source)
    "slerp",  #320 (line in Coconut source)
    "rotate",  #321 (line in Coconut source)
    "axisAngle",  #322 (line in Coconut source)
    "ee",  #323 (line in Coconut source)
    "ei",  #324 (line in Coconut source)
    "ej",  #325 (line in Coconut source)
    "ek"]  #326 (line in Coconut source)
