#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd003a57b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Linear/V3.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear.V3: vectors with three elements.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Linear.Internal import E  #7 (line in Coconut source)
from prelude.Linear.Internal import Vector  #7 (line in Coconut source)
from prelude.Linear.Internal import component  #7 (line in Coconut source)
from prelude.Linear.Internal import components  #7 (line in Coconut source)
from prelude.Linear.V2 import V2  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Linear.V2 import _x  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Linear.V2 import _xy  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Linear.V2 import _y  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Linear.V2 import _yx  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Linear.V2 import ex  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Linear.V2 import ey  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #18 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    class _coconut_data_fields_V3(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
        __match_args__ = ('x', 'y', 'z')  #13 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', y: '_coconut_typevar_A_0', z: '_coconut_typevar_A_0'):  #13 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def y(self) -> '_coconut_typevar_A_0':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def z(self) -> '_coconut_typevar_A_0':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    class _coconut_data_fields_V3(_coconut.NamedTuple("V3", [("x", '_coconut_typevar_A_0'), ("y", '_coconut_typevar_A_0'), ("z", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
        __slots__ = ()  #13 (line in Coconut source)
@deriving(Ord, Read)  #12 (line in Coconut source)
class V3(_coconut_data_fields_V3[_coconut_typevar_A_0], Vector[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
    """
    data V3 a = V3 !a !a !a
    """  #16 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('x', 'y', 'z')  #13 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #13 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #13 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        x: _coconut_typevar_A_0  #13 (line in Coconut source)
        y: _coconut_typevar_A_0  #13 (line in Coconut source)
        z: _coconut_typevar_A_0  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y, z,) = _coconut.data_field_getters(3)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)

    @_coconut_tco  #18 (line in Coconut source)
    def __fmap__(  #18 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> V3[_coconut_typevar_B_0]:  #19 (line in Coconut source)
        return _coconut_tail_call_of(V3)(  #18 (line in Coconut source)
            func(self.x), func(self.y), func(self.z))  #19 (line in Coconut source)


    @_coconut_tco  #22 (line in Coconut source)
    def __bind__(  #22 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0],  #23 (line in Coconut source)
        V3[_coconut_typevar_B_1]]) -> V3[_coconut_typevar_B_1]:  #22 (line in Coconut source)
        return _coconut_tail_call_of(V3)(  #22 (line in Coconut source)
            func(self.x).x, func(self.y).y, func(self.z).z)  #23 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y', 'z'))  #22 (line in Coconut source)

@_coconut_tco  #27 (line in Coconut source)
def cross(v: V3[T.Any], u: V3[T.Any]) -> V3[T.Any]:  #27 (line in Coconut source)
    """
    cross :: Num a => V3 a -> V3 a -> V3 a
    -- the vector at a right angle to both, as long as the area between them
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(V3)(v.y * u.z - v.z * u.y, v.z * u.x - v.x * u.z, v.x * u.y - v.y * u.x)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cross)  #27 (line in Coconut source)


def triple(a: V3[T.Any], b: V3[T.Any], c: V3[T.Any]) -> T.Any:  #35 (line in Coconut source)
    """
    triple :: Num a => V3 a -> V3 a -> V3 a -> a
    -- the volume of the box with those sides: a `dot` (b `cross` c)
    """  #39 (line in Coconut source)
    return sum(map((_coconut.operator.mul), a._elements(), cross(b, c)._elements()))  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(triple)  #35 (line in Coconut source)


_z = component("z")  #43 (line in Coconut source)
_xz = components(V2, "xz")  #44 (line in Coconut source)
_yz = components(V2, "yz")  #45 (line in Coconut source)
_zx = components(V2, "zx")  #46 (line in Coconut source)
_zy = components(V2, "zy")  #47 (line in Coconut source)
_xyz = components(V3, "xyz")  #48 (line in Coconut source)
_xzy = components(V3, "xzy")  #49 (line in Coconut source)
_yxz = components(V3, "yxz")  #50 (line in Coconut source)
_yzx = components(V3, "yzx")  #51 (line in Coconut source)
_zxy = components(V3, "zxy")  #52 (line in Coconut source)
_zyx = components(V3, "zyx")  #53 (line in Coconut source)

ez: E = E(_z)  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


__all__ = [  #58 (line in Coconut source)
    "V3",  #59 (line in Coconut source)
    "cross",  #60 (line in Coconut source)
    "triple",  #61 (line in Coconut source)
    "_x",  #62 (line in Coconut source)
    "_y",  #63 (line in Coconut source)
    "_xy",  #64 (line in Coconut source)
    "_yx",  #65 (line in Coconut source)
    "_z",  #66 (line in Coconut source)
    "_xz",  #67 (line in Coconut source)
    "_yz",  #68 (line in Coconut source)
    "_zx",  #69 (line in Coconut source)
    "_zy",  #70 (line in Coconut source)
    "_xyz",  #71 (line in Coconut source)
    "_xzy",  #72 (line in Coconut source)
    "_yxz",  #73 (line in Coconut source)
    "_yzx",  #74 (line in Coconut source)
    "_zxy",  #75 (line in Coconut source)
    "_zyx",  #76 (line in Coconut source)
    "ex",  #77 (line in Coconut source)
    "ey",  #78 (line in Coconut source)
    "ez"]  #79 (line in Coconut source)
