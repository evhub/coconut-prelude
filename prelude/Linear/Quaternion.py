#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbb33ae74

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import builtins as _builtins  #12 (line in Coconut source)
import cmath as _cmath  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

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
from prelude.Control.Lens.Lens import lens  #31 (line in Coconut source)
from prelude.Linear.Internal import E  #32 (line in Coconut source)
from prelude.Linear.Internal import Vector  #32 (line in Coconut source)
from prelude.Linear.Internal import component  #32 (line in Coconut source)
from prelude.Linear.Metric import dot  #33 (line in Coconut source)
from prelude.Linear.Metric import norm  #33 (line in Coconut source)
from prelude.Linear.Metric import normalize  #33 (line in Coconut source)
from prelude.Linear.Metric import quadrance  #33 (line in Coconut source)
from prelude.Linear.V3 import V3  #34 (line in Coconut source)
from prelude.Linear.V3 import cross  #34 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U2a_U5e  #35 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #70 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_Quaternion(_coconut.data_ops, _coconut.typing.Tuple['_coconut_typevar_A_0', 'V3[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('e', 'v')  #39 (line in Coconut source)
        def __new__(cls, e: '_coconut_typevar_A_0', v: 'V3[_coconut_typevar_A_0]'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def e(self) -> '_coconut_typevar_A_0':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def v(self) -> 'V3[_coconut_typevar_A_0]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Quaternion(_coconut.NamedTuple("Quaternion", [("e", '_coconut_typevar_A_0'), ("v", 'V3[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
@deriving(Ord, Read)  #38 (line in Coconut source)
class Quaternion(_coconut_data_fields_Quaternion[_coconut_typevar_A_0], Vector[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
    """
    data Quaternion a = Quaternion !a !(V3 a)
    -- the real part, and the imaginary ones. Unlike other vectors, quaternions
    --  have a product of their own, and a number by itself is only the real part.
    """  #44 (line in Coconut source)

    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('e', 'v')  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        e: _coconut_typevar_A_0  #39 (line in Coconut source)
        v: V3[_coconut_typevar_A_0]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (e, v,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #39 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #39 (line in Coconut source)
        __iter_getitem__ = None  #39 (line in Coconut source)

    @classmethod  #46 (line in Coconut source)
    def _positions(cls) -> T.Tuple[str, ...]:  #47 (line in Coconut source)
        return ("e", "i", "j", "k")  #47 (line in Coconut source)


    def _elements(self) -> T.Tuple[T.Any, ...]:  #49 (line in Coconut source)
        return (self.e, *self.v._elements())  #49 (line in Coconut source)


    @classmethod  #51 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def _of(cls, elements: _coconut.typing.Iterable[T.Any]) -> Quaternion[T.Any]:  #52 (line in Coconut source)
        _coconut_where_e_0, *_coconut_where_v_0 = elements  #54 (line in Coconut source)

        return _coconut_tail_call_of(Quaternion)(_coconut_where_e_0, V3(*_coconut_where_v_0))  #53 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def _with(self, elements: _coconut.typing.Iterable[T.Any]) -> Quaternion[T.Any]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(self._of)(elements)  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def _coerce(self, x: T.Any) -> Quaternion[T.Any]:  #58 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(x, V3(0, 0, 0))  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def _component(self, name: str) -> T.Any:  #60 (line in Coconut source)
        if name == "w":  #61 (line in Coconut source)
            return self.e  #61 (line in Coconut source)
        return _coconut_tail_call_of(self.v._component)(name)  #61 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def _with_component(self, name: str, x: T.Any) -> Quaternion[T.Any]:  #64 (line in Coconut source)
        if name == "w":  #66 (line in Coconut source)
            return _coconut_tail_call_of(Quaternion)(x, self.v)  #65 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(self.e, self.v._with_component(name, x))  #67 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Quaternion[_coconut_typevar_B_0]:  #70 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(  #70 (line in Coconut source)
            func(self.e), self.v.__fmap__(func))  #71 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #74 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  # type: ignore[override]  #74 (line in Coconut source)
        return _coconut_tail_call_of(self._times)(other, self, other)  # type: ignore[override]  #74 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #76 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  # type: ignore[override]  #76 (line in Coconut source)
        return _coconut_tail_call_of(self._times)(other, other, self)  # type: ignore[override]  #76 (line in Coconut source)


    @_coconut_tco  #78 (line in Coconut source)
    def _times(self, other: T.Any, x: T.Any, y: T.Any) -> T.Any:  #78 (line in Coconut source)
        if (isinstance)(other, Quaternion):  #79 (line in Coconut source)
            return _coconut_tail_call_of(_product)(x, y)  #79 (line in Coconut source)
        if (hasattr)(other, "__iter__"):  #80 (line in Coconut source)
            return NotImplemented  #80 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(_coconut_partial((_coconut.operator.mul), other))  #81 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #84 (line in Coconut source)
        if (isinstance)(other, Quaternion):  #85 (line in Coconut source)
            return _coconut_tail_call_of(_product)(self, other._reciprocal())  #85 (line in Coconut source)
        if (hasattr)(other, "__iter__"):  #86 (line in Coconut source)
            return NotImplemented  #86 (line in Coconut source)
        return _coconut_tail_call_of(self._over)(lambda x: x / other)  #87 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> T.Any:  #90 (line in Coconut source)
        return _coconut_tail_call_of(self._reciprocal().__mul__)(other)  #90 (line in Coconut source)


    def _reciprocal(self) -> T.Any:  #92 (line in Coconut source)
        return self.conjugate() / quadrance(self)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __pow__(self, other: T.Any) -> T.Any:  #94 (line in Coconut source)
        return _coconut_tail_call_of(_power)(self, other)  #94 (line in Coconut source)


    @_coconut_tco  #96 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> T.Any:  #96 (line in Coconut source)
        return _coconut_tail_call_of(exp)(self * log(other))  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def conjugate(self) -> Quaternion[T.Any]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(self.e, -self.v)  #98 (line in Coconut source)


    @_coconut_tco  #100 (line in Coconut source)
    def __abs__(self) -> T.Any:  #100 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(sqrt(quadrance(self)), V3(0, 0, 0))  #100 (line in Coconut source)


    def __signum__(self) -> T.Any:  #102 (line in Coconut source)
        _coconut_where_m_0 = quadrance(self)  #103 (line in Coconut source)

        return (self if _coconut_where_m_0 == 0 else self / sqrt(_coconut_where_m_0))  #102 (line in Coconut source)


    @_coconut_tco  #105 (line in Coconut source)
    def __exp__(self) -> T.Any:  #105 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(  #105 (line in Coconut source)
            self, exp, lambda e, ai: (exp(e) * cos(ai), exp(e) * sin(ai)))  #106 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def __log__(self) -> T.Any:  #109 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(self, _log_real, lambda e, ai: (log(_size(e, ai)), atan2(ai, e)))  #110 (line in Coconut source)


    @_coconut_tco  #112 (line in Coconut source)
    def __sqrt__(self) -> T.Any:  #112 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(  #113 (line in Coconut source)
            self,  #114 (line in Coconut source)
            _sqrt_real,  #115 (line in Coconut source)
            lambda e, ai: (sqrt((_size(e, ai) + e) / 2), sqrt((_size(e, ai) - e) / 2)))  #116 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __sin__(self) -> T.Any:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(  #119 (line in Coconut source)
            self, sin, lambda e, ai: (sin(e) * cosh(ai), cos(e) * sinh(ai)))  #120 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __cos__(self) -> T.Any:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(  #123 (line in Coconut source)
            self, cos, lambda e, ai: (cos(e) * cosh(ai), -sin(e) * sinh(ai)))  #124 (line in Coconut source)


    @_coconut_tco  #127 (line in Coconut source)
    def __tan__(self) -> T.Any:  #127 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(  #128 (line in Coconut source)
            self,  #129 (line in Coconut source)
            tan,  #130 (line in Coconut source)
            lambda e, ai: _scaled_down(  #131 (line in Coconut source)
                cos(e)**2 + sinh(ai)**2, sin(e) * cos(e), sinh(ai) * cosh(ai)))  #132 (line in Coconut source)


    @_coconut_tco  #136 (line in Coconut source)
    def __sinh__(self) -> T.Any:  #136 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(  #136 (line in Coconut source)
            self, sinh, lambda e, ai: (sinh(e) * cos(ai), cosh(e) * sin(ai)))  #137 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def __cosh__(self) -> T.Any:  #140 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(  #140 (line in Coconut source)
            self, cosh, lambda e, ai: (cosh(e) * cos(ai), sinh(e) * sin(ai)))  #141 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def __tanh__(self) -> T.Any:  #144 (line in Coconut source)
        return _coconut_tail_call_of(_parts)(  #145 (line in Coconut source)
            self,  #146 (line in Coconut source)
            tanh,  #147 (line in Coconut source)
            lambda e, ai: _scaled_down(  #148 (line in Coconut source)
                sinh(e)**2 + cos(ai)**2, sinh(e) * cosh(e), sin(ai) * cos(ai)))  #149 (line in Coconut source)


    @_coconut_tco  #153 (line in Coconut source)
    def __asin__(self) -> T.Any:  #153 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.asin, self, _first_axis)  #153 (line in Coconut source)


    @_coconut_tco  #155 (line in Coconut source)
    def __acos__(self) -> T.Any:  #155 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.acos, self, _first_axis)  #155 (line in Coconut source)


    @_coconut_tco  #157 (line in Coconut source)
    def __atan__(self) -> T.Any:  #157 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.atan, self, _first_axis)  #157 (line in Coconut source)


    @_coconut_tco  #159 (line in Coconut source)
    def __asinh__(self) -> T.Any:  #159 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.asinh, self, _first_axis)  #159 (line in Coconut source)


    @_coconut_tco  #161 (line in Coconut source)
    def __acosh__(self) -> T.Any:  #161 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.acosh, self, _first_axis)  #161 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __atanh__(self) -> T.Any:  #163 (line in Coconut source)
        return _coconut_tail_call_of(_by_complex)(_cmath.atanh, self, _first_axis)  #163 (line in Coconut source)


    @_coconut_tco  #165 (line in Coconut source)
    def __log1p__(self) -> T.Any:  #165 (line in Coconut source)
        return _coconut_tail_call_of(log)(1 + self)  #165 (line in Coconut source)


    def __expm1__(self) -> T.Any:  #167 (line in Coconut source)
        return exp(self) - 1  #167 (line in Coconut source)


    # Arithmetic:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('e', 'v'))  #167 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def _product(q: Quaternion[T.Any], r: Quaternion[T.Any]) -> Quaternion[T.Any]:  #173 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(q.e * r.e - dot(q.v, r.v), cross(q.v, r.v) + r.v * q.e + q.v * r.e)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product)  #173 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _power(q: T.Any, n: T.Any) -> T.Any:  #177 (line in Coconut source)
    """q ** n, which for an int is a product, and so is exact."""  #178 (line in Coconut source)
    if (_coconut.isinstance)(n, int):  #179 (line in Coconut source)
        return _coconut_tail_call_of(_repeated)(q if n >= 0 else 1 / q, _builtins.abs(n))  #180 (line in Coconut source)
    return _coconut_tail_call_of(exp)(n * log(q))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_power)  #177 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def _repeated(q: T.Any, n: int) -> T.Any:  #184 (line in Coconut source)

        if n == 0:  #186 (line in Coconut source)
            return q._coerce(1)  #186 (line in Coconut source)
        _coconut_case_q_0 = q  #187 (line in Coconut source)
        if n % 2 == 0:  #187 (line in Coconut source)
            return _repeated(_coconut_case_q_0 * _coconut_case_q_0, n // 2)  #187 (line in Coconut source)
        return q * _repeated(q * q, n // 2)  #188 (line in Coconut source)


# Functions of a quaternion are those of the complex number that has the length of
#  its imaginary part as an imaginary part, which stays in the same direction:


else:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    @_coconut_match_params('0 q, n', {"q": 'T.Any', "n": 'int', "return": 'T.Any'})  #184 (line in Coconut source)
    def _repeated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #184 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #184 (line in Coconut source)
        while True:  #184 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #184 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #184 (line in Coconut source)
            if not _coconut_match_check_0:  #186 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("q" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                    if _coconut_match_args[1] == 0:  #186 (line in Coconut source)
                        _coconut_match_set_name_q = _coconut_match_args[0]  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_0 = True  #186 (line in Coconut source)
                if _coconut_match_check_0:  #186 (line in Coconut source)
                    q = _coconut_match_set_name_q  #186 (line in Coconut source)

                    return _coconut_tail_call_of(q._coerce)(1)  #186 (line in Coconut source)

            if not _coconut_match_check_0:  #187 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("q" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("q")  #187 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #187 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_0  #187 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_1  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_0 = True  #187 (line in Coconut source)
                if _coconut_match_check_0:  #187 (line in Coconut source)
                    q = _coconut_match_set_name_q  #187 (line in Coconut source)
                    n = _coconut_match_set_name_n  #187 (line in Coconut source)
                    if n % 2 == 0:  #187 (line in Coconut source)

                        try:  #187 (line in Coconut source)
                            _coconut_tre_check_0 = _repeated is _coconut_recursive_func_0  #187 (line in Coconut source)
                        except _coconut.NameError:  #187 (line in Coconut source)
                            _coconut_tre_check_0 = False  #187 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #187 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(q * q, n // 2)  #187 (line in Coconut source)
                            continue  #187 (line in Coconut source)
                        else:  #187 (line in Coconut source)
                            return _coconut_tail_call_of(_repeated)(q * q, n // 2)  #187 (line in Coconut source)

                    else:  #187 (line in Coconut source)
                        _coconut_match_check_0 = False  #187 (line in Coconut source)

            if not _coconut_match_check_0:  #188 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #188 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("q" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("q")  #188 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #188 (line in Coconut source)
                    _coconut_match_set_name_q = _coconut_match_temp_2  #188 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_3  #188 (line in Coconut source)
                    if not _coconut_match_kwargs:  #188 (line in Coconut source)
                        _coconut_match_check_0 = True  #188 (line in Coconut source)
                if _coconut_match_check_0:  #188 (line in Coconut source)
                    q = _coconut_match_set_name_q  #188 (line in Coconut source)
                    n = _coconut_match_set_name_n  #188 (line in Coconut source)

                    return q * _repeated(q * q, n // 2)  #188 (line in Coconut source)







            if _coconut_match_check_0 is False:  #184 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _repeated', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)
            return None  #184 (line in Coconut source)

    _coconut_recursive_func_0 = _repeated  #184 (line in Coconut source)



@_coconut_tco  #195 (line in Coconut source)
def _parts(  #195 (line in Coconut source)
    q: Quaternion[T.Any],  #196 (line in Coconut source)
    real: _coconut.typing.Callable[[T.Any], T.Any],  #197 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]  #198 (line in Coconut source)
    ) -> T.Any:  #199 (line in Coconut source)
    """func of the real part and the length of the imaginary one, or real of a number with no imaginary part."""  #200 (line in Coconut source)
    size = quadrance(q.v)  #201 (line in Coconut source)
    if size == 0:  #202 (line in Coconut source)
        x = real(q.e)  #203 (line in Coconut source)
        if (isinstance)(x, Quaternion):  #204 (line in Coconut source)
            return x  #204 (line in Coconut source)
        return _coconut_tail_call_of(Quaternion)(x, q.v)  #204 (line in Coconut source)
    length = sqrt(size)  #205 (line in Coconut source)
    e, along = func(q.e, length)  #206 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(e, q.v * (along / length))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #195 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def _size(e: T.Any, ai: T.Any) -> T.Any:  #210 (line in Coconut source)
    return _coconut_tail_call_of(sqrt)(e * e + ai * ai)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #210 (line in Coconut source)


def _scaled_down(  #213 (line in Coconut source)
    size: T.Any,  #214 (line in Coconut source)
    x: T.Any,  #215 (line in Coconut source)
    y: T.Any) -> (  #216 (line in Coconut source)
    _coconut.typing.Tuple[T.Any, T.Any]):  #217 (line in Coconut source)
    return (x / size, y / size)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scaled_down)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _log_real(x: T.Any) -> T.Any:  #220 (line in Coconut source)
    if x >= 0:  #221 (line in Coconut source)
        return _coconut_tail_call_of(log)(x)  #221 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(log(-x), V3(pi, 0, 0))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_log_real)  #220 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _sqrt_real(x: T.Any) -> T.Any:  #224 (line in Coconut source)
    if x >= 0:  #225 (line in Coconut source)
        return _coconut_tail_call_of(sqrt)(x)  #225 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(0, V3(sqrt(-x), 0, 0))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sqrt_real)  #224 (line in Coconut source)


_first_axis: V3[T.Any] = V3(1.0, 0.0, 0.0)  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def _by_complex(  #231 (line in Coconut source)
    func: _coconut.typing.Callable[[complex], complex],  #232 (line in Coconut source)
    q: Quaternion[T.Any],  #233 (line in Coconut source)
    axis: V3[T.Any]  #234 (line in Coconut source)
    ) -> Quaternion[T.Any]:  #235 (line in Coconut source)
    """A function of complex numbers, whose imaginary part is along an axis if q doesn't have one."""  #236 (line in Coconut source)
    length = sqrt(quadrance(q.v))  #237 (line in Coconut source)
    z = func(complex(q.e, length))  #238 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(z.real, (q.v / length if length else axis) * z.imag)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_complex)  #231 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _cut(  #242 (line in Coconut source)
    func: _coconut.typing.Callable[[complex], complex],  #243 (line in Coconut source)
    q: Quaternion[T.Any],  #244 (line in Coconut source)
    u: Quaternion[T.Any]  #245 (line in Coconut source)
    ) -> Quaternion[T.Any]:  #246 (line in Coconut source)
    return _coconut_tail_call_of(_by_complex)(func, q, normalize(u.v))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cut)  #242 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def asinq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #250 (line in Coconut source)
    """
    asinq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    -- asin(q), where the imaginary part of the result is along that of u if
    --  q is a real number whose asin isn't
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.asin, q, u)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asinq)  #250 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def acosq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #259 (line in Coconut source)
    """
    acosq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.acos, q, u)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acosq)  #259 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def atanq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #266 (line in Coconut source)
    """
    atanq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.atan, q, u)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atanq)  #266 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def asinhq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #273 (line in Coconut source)
    """
    asinhq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.asinh, q, u)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asinhq)  #273 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def acoshq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #280 (line in Coconut source)
    """
    acoshq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    """  #283 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.acosh, q, u)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acoshq)  #280 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def atanhq(q: Quaternion[T.Any], u: Quaternion[T.Any]) -> Quaternion[T.Any]:  #287 (line in Coconut source)
    """
    atanhq :: RealFloat a => Quaternion a -> Quaternion a -> Quaternion a
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(_cut)(_cmath.atanh, q, u)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atanhq)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def absi(q: Quaternion[T.Any]) -> T.Any:  #294 (line in Coconut source)
    """
    absi :: Floating a => Quaternion a -> a
    -- the length of the imaginary part
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(norm)(q.v)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(absi)  #294 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def pow(q: Quaternion[T.Any], t: T.Any) -> Quaternion[T.Any]:  #302 (line in Coconut source)
    """
    pow :: RealFloat a => Quaternion a -> a -> Quaternion a
    -- a rotation done t times over, which doesn't need to be a whole number
    """  #306 (line in Coconut source)
    _coconut_where_turned_0: Quaternion[T.Any] = t * log(q)  #308 (line in Coconut source)


    # Rotations:


    return _coconut_tail_call_of(exp)(_coconut_where_turned_0)  #307 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pow)  #302 (line in Coconut source)


def slerp(q: Quaternion[T.Any], p: Quaternion[T.Any], t: T.Any) -> Quaternion[T.Any]:  #314 (line in Coconut source)
    """
    slerp :: RealFloat a => Quaternion a -> Quaternion a -> a -> Quaternion a
    -- the rotation that's part of the way from q (for a t of 0) to p (for 1),
    --  at a constant speed and by the shortest way
    """  #319 (line in Coconut source)
    between = dot(q, p)  #320 (line in Coconut source)
    nearest = -p if between < 0 else p  #321 (line in Coconut source)
    if 1.0 - abs(between) < 1e-8:  #322 (line in Coconut source)
        return q  #323 (line in Coconut source)
    phi = acos(abs(between))  #324 (line in Coconut source)
    return (((_coconut_op_U2a_U5e)(sin((1 - t) * phi), q)) + ((_coconut_op_U2a_U5e)(sin(t * phi), nearest))) / sin(phi)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slerp)  #314 (line in Coconut source)


def rotate(q: Quaternion[T.Any], v: V3[T.Any]) -> V3[T.Any]:  #328 (line in Coconut source)
    """
    rotate :: (Conjugate a, RealFloat a) => Quaternion a -> V3 a -> V3 a
    -- v, turned by a quaternion of length 1
    """  #332 (line in Coconut source)
    return (q * Quaternion(0, v) * q.conjugate()).v  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotate)  #328 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def axisAngle(axis: V3[T.Any], theta: T.Any) -> Quaternion[T.Any]:  #336 (line in Coconut source)
    """
    axisAngle :: (Epsilon a, Floating a) => V3 a -> a -> Quaternion a
    -- a turn around an axis, anticlockwise when it points at you
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(Quaternion)(cos(theta / 2), normalize(axis) * sin(theta / 2))  #341 (line in Coconut source)


# The parts, which complex numbers have the first two of:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(axisAngle)  #336 (line in Coconut source)


_e = lens(  #347 (line in Coconut source)
    lambda x: x.real if (_coconut.isinstance)(x, complex) else x.e,  #348 (line in Coconut source)
    lambda x, e: complex(e, x.imag) if (_coconut.isinstance)(x, complex) else Quaternion(e, x.v))  #349 (line in Coconut source)
_i = lens(  #351 (line in Coconut source)
    lambda x: x.imag if (_coconut.isinstance)(x, complex) else x.v.x,  #352 (line in Coconut source)
    lambda x, i: complex(x.real, i) if (_coconut.isinstance)(x, complex) else Quaternion(  #353 (line in Coconut source)
        x.e, x.v._with_component("x", i)))  #354 (line in Coconut source)
_j = component("y")  #357 (line in Coconut source)
_k = component("z")  #358 (line in Coconut source)
_ijk = lens(((lambda _coconut_obj: _coconut_obj.v) if TYPE_CHECKING else _coconut.operator.attrgetter("v")), lambda q, v: Quaternion(q.e, v))  #359 (line in Coconut source)

ee: E = E(_e)  #361 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #361 (line in Coconut source)
ei: E = E(_i)  #362 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #362 (line in Coconut source)
ej: E = E(_j)  #363 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #363 (line in Coconut source)
ek: E = E(_k)  #364 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #364 (line in Coconut source)


__all__ = [  #367 (line in Coconut source)
    "_e",  #368 (line in Coconut source)
    "_i",  #369 (line in Coconut source)
    "_j",  #370 (line in Coconut source)
    "_k",  #371 (line in Coconut source)
    "_ijk",  #372 (line in Coconut source)
    "Quaternion",  #373 (line in Coconut source)
    "asinq",  #374 (line in Coconut source)
    "acosq",  #375 (line in Coconut source)
    "atanq",  #376 (line in Coconut source)
    "asinhq",  #377 (line in Coconut source)
    "acoshq",  #378 (line in Coconut source)
    "atanhq",  #379 (line in Coconut source)
    "absi",  #380 (line in Coconut source)
    "pow",  #381 (line in Coconut source)
    "slerp",  #382 (line in Coconut source)
    "rotate",  #383 (line in Coconut source)
    "axisAngle",  #384 (line in Coconut source)
    "ee",  #385 (line in Coconut source)
    "ei",  #386 (line in Coconut source)
    "ej",  #387 (line in Coconut source)
    "ek"]  #388 (line in Coconut source)
