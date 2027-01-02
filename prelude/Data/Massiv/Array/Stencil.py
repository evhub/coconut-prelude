#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x25172cd1

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/Massiv/Array/Stencil.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Array.Stencil: arrays where each element depends on those around one of another array.

    blur = avgStencil((3, 3))
    computeAs(P, mapStencil(Edge(), blur, image))

A stencil is a function that gets another one, which finds what's next to an element: for a
matrix, get((0, 1)) is the one to the right. It also has a size, and says where in it the element
itself is, so that only what's near the border has to be checked, where a Border says what there
is outside.

    life = makeStencil((3, 3), (1, 1), get => (...))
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

from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.classes import mempty  #17 (line in Coconut source)
from prelude.Data.Massiv.Core import Array  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import Border  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import borderIndex  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import DW  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import Edge  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import fromDims  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import indices  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import isSafeIndex  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import liftIndex  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import liftIndex2  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import liftSz2  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import oneSz  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import pulled  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import relabeled  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import SomeSize  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import Sz  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import toDims  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import toLinearIndex  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import toSz  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import zeroIndex  #18 (line in Coconut source)
from prelude.Data.Massiv.Core import zeroSz  #18 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_Stencil(_coconut.data_ops, _coconut.typing.Tuple['Sz', 'T.Any', '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], _coconut_typevar_E_0]], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #43 (line in Coconut source)
        __match_args__ = ('size', 'center', 'func')  #43 (line in Coconut source)
        def __new__(cls, size: 'Sz', center: 'T.Any', func: '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], _coconut_typevar_E_0]], _coconut_typevar_A_0]'):  #43 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def size(self) -> 'Sz':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def center(self) -> 'T.Any':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], _coconut_typevar_E_0]], _coconut_typevar_A_0]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_Stencil(_coconut.NamedTuple("Stencil", [("size", 'Sz'), ("center", 'T.Any'), ("func", '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], _coconut_typevar_E_0]], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class Stencil(_coconut_data_fields_Stencil[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #43 (line in Coconut source)
    """
    data Stencil ix e a
    -- also a Functor, and stencils can be added, multiplied, and so on
    """  #47 (line in Coconut source)

    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('size', 'center', 'func')  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        size: Sz  #43 (line in Coconut source)
        center: T.Any  #43 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], _coconut_typevar_E_0]], _coconut_typevar_A_0]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, center, func,) = _coconut.data_field_getters(3)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Stencil[_coconut_typevar_E_0, _coconut_typevar_B_0]:  #49 (line in Coconut source)
        return Stencil(self.size, self.center, lambda get: func(self.func(get)))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __contramap__(self, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_E_0]) -> Stencil[T.Any, _coconut_typevar_A_0]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(lmapStencil)(  #52 (line in Coconut source)
            func, self)  #53 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __dimap__(self, before: _coconut.typing.Callable[[T.Any], _coconut_typevar_E_0], after: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> Stencil[T.Any, T.Any]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(dimapStencil)(before, after, self)  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __ap__(self, other: Stencil[T.Any, T.Any]) -> Stencil[_coconut_typevar_E_0, T.Any]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(_both)(lambda f, x: T.cast(T.Any, f)(x), self, other)  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #62 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.add), self, other)  #62 (line in Coconut source)

    @_coconut_tco  #63 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #63 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)((_coconut_left_section(_coconut.operator.add, other)))  #63 (line in Coconut source)

    @_coconut_tco  #64 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #64 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut_minus), self, other)  #64 (line in Coconut source)

    @_coconut_tco  #65 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #65 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)((_coconut_left_section(_coconut_minus, other)))  #65 (line in Coconut source)

    @_coconut_tco  #66 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #66 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.mul), self, other)  #66 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)((_coconut_left_section(_coconut.operator.mul, other)))  #67 (line in Coconut source)

    @_coconut_tco  #68 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #68 (line in Coconut source)
        return _coconut_tail_call_of(_both)((_coconut.operator.truediv), self, other)  #68 (line in Coconut source)

    @_coconut_tco  #69 (line in Coconut source)
    def __neg__(self) -> T.Any:  #69 (line in Coconut source)
        return _coconut_tail_call_of(self.__fmap__)(lambda x: -T.cast(T.Any, x))  #69 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'center', 'func'))  #69 (line in Coconut source)

@_coconut_tco  #72 (line in Coconut source)
def _both(  #72 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #73 (line in Coconut source)
    a: Stencil[T.Any, T.Any],  #74 (line in Coconut source)
    b: T.Any  #75 (line in Coconut source)
    ) -> Stencil[T.Any, T.Any]:  #76 (line in Coconut source)
    """Two stencils at once, which need room for both; or one and a constant."""  #77 (line in Coconut source)
    if not (_coconut.isinstance)(b, Stencil):  #78 (line in Coconut source)
        return _coconut_tail_call_of(a.__fmap__)(_coconut_complex_partial(func, {1: b}, 2, ()))  #79 (line in Coconut source)
    center = liftIndex2(max, a.center, b.center)  #80 (line in Coconut source)
    after = liftIndex2(  #81 (line in Coconut source)
        max,  #82 (line in Coconut source)
        liftIndex2((_coconut_minus), a.size.unSz, a.center),  #83 (line in Coconut source)
        liftIndex2((_coconut_minus), b.size.unSz, b.center))  #84 (line in Coconut source)
    return Stencil(  #86 (line in Coconut source)
        toSz(liftIndex2((_coconut.operator.add), center, after)),  #87 (line in Coconut source)
        center,  #88 (line in Coconut source)
        lambda get: func(a.func(get), b.func(get)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #72 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #93 (line in Coconut source)

def makeStencil(  #93 (line in Coconut source)
    sz: SomeSize,  #94 (line in Coconut source)
    center: T.Any,  #95 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut_typevar_A_1]  #96 (line in Coconut source)
    ) -> Stencil[T.Any, _coconut_typevar_A_1]:  #97 (line in Coconut source)
    """
    makeStencil :: Index ix => Sz ix -> ix -> ((ix -> e) -> a) -> Stencil ix e a
    """  #100 (line in Coconut source)
    return Stencil(toSz(sz), center, func)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeStencil)  #93 (line in Coconut source)


def getStencilSize(stencil: Stencil[T.Any, T.Any]) -> Sz:  #104 (line in Coconut source)
    return stencil.size  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStencilSize)  #104 (line in Coconut source)


def getStencilCenter(stencil: Stencil[T.Any, T.Any]) -> T.Any:  #105 (line in Coconut source)
    return stencil.center  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStencilCenter)  #105 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #108 (line in Coconut source)
if TYPE_CHECKING:  #108 (line in Coconut source)
    class _coconut_data_fields_Padding(_coconut.typing.Tuple['SomeSize', 'SomeSize', 'Border[_coconut_typevar_E_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_1]):  #108 (line in Coconut source)
        __match_args__ = ('paddingFromOrigin', 'paddingFromBottom', 'paddingWithElement')  #108 (line in Coconut source)
        def __new__(cls,  #108 (line in Coconut source)
            paddingFromOrigin: 'SomeSize',  #109 (line in Coconut source)
            paddingFromBottom: 'SomeSize',  #110 (line in Coconut source)
            paddingWithElement: 'Border[_coconut_typevar_E_1]'):  #111 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #108 (line in Coconut source)
        @_coconut.property  #108 (line in Coconut source)
        def paddingFromOrigin(self) -> 'SomeSize':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
        @_coconut.property  #108 (line in Coconut source)
        def paddingFromBottom(self) -> 'SomeSize':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
        @_coconut.property  #108 (line in Coconut source)
        def paddingWithElement(self) -> 'Border[_coconut_typevar_E_1]':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    class _coconut_data_fields_Padding(_coconut.NamedTuple("Padding", [("paddingFromOrigin", 'SomeSize'), ("paddingFromBottom", 'SomeSize'), ("paddingWithElement", 'Border[_coconut_typevar_E_1]')]), _coconut.typing.Generic[_coconut_typevar_E_1]):  #108 (line in Coconut source)
        __slots__ = ()  #108 (line in Coconut source)
class Padding(_coconut_data_fields_Padding[_coconut_typevar_E_1], _coconut.typing.Generic[_coconut_typevar_E_1]):  #108 (line in Coconut source)
    """
    data Padding ix e = Padding
      { paddingFromOrigin :: Sz ix, paddingFromBottom :: Sz ix, paddingWithElement :: Border e }
    -- how much to add before and after an array, where 0 is none along any dimension
    """  #117 (line in Coconut source)


    #: noPadding :: Index ix => Padding ix e
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('paddingFromOrigin', 'paddingFromBottom', 'paddingWithElement')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        paddingFromOrigin: SomeSize  #108 (line in Coconut source)
        paddingFromBottom: SomeSize  #108 (line in Coconut source)
        paddingWithElement: Border[_coconut_typevar_E_1]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (paddingFromOrigin, paddingFromBottom, paddingWithElement,) = _coconut.data_field_getters(3)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('paddingFromOrigin', 'paddingFromBottom', 'paddingWithElement'))  #108 (line in Coconut source)

noPadding: Padding[T.Any] = Padding(0, 0, Edge())  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #124 (line in Coconut source)

def samePadding(stencil: Stencil[_coconut_typevar_E_2, T.Any], border: Border[_coconut_typevar_E_2]) -> Padding[_coconut_typevar_E_2]:  #124 (line in Coconut source)
    """
    samePadding :: Index ix => Stencil ix e a -> Border e -> Padding ix e
    -- as much as it takes for the result to be as large as the array
    """  #128 (line in Coconut source)
    return Padding(  #129 (line in Coconut source)
        toSz(stencil.center),  #130 (line in Coconut source)
        toSz(liftIndex2(lambda size, i: size - i - 1, stencil.size.unSz, stencil.center)),  #131 (line in Coconut source)
        border)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(samePadding)  #124 (line in Coconut source)


_coconut_typevar_Ix_0 = _coconut.typing.TypeVar("_coconut_typevar_Ix_0", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def mapStencil(  #136 (line in Coconut source)
    border: Border[_coconut_typevar_E_3],  #137 (line in Coconut source)
    stencil: Stencil[_coconut_typevar_E_3, _coconut_typevar_A_2],  #138 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_0, _coconut_typevar_E_3]  #139 (line in Coconut source)
    ) -> Array[_coconut_typevar_Ix_0, _coconut_typevar_A_2]:  #140 (line in Coconut source)
    """
    mapStencil :: (Index ix, Manifest r e) => Border e -> Stencil ix e a -> Array r ix e -> Array DW ix a
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(applyStencil)(samePadding(stencil, border), stencil, arr)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapStencil)  #136 (line in Coconut source)


_coconut_typevar_Ix_1 = _coconut.typing.TypeVar("_coconut_typevar_Ix_1", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #147 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #147 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def applyStencil(  #147 (line in Coconut source)
    padding: Padding[_coconut_typevar_E_4],  #148 (line in Coconut source)
    stencil: Stencil[_coconut_typevar_E_4, _coconut_typevar_A_3],  #149 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_1, _coconut_typevar_E_4]  #150 (line in Coconut source)
    ) -> Array[_coconut_typevar_Ix_1, _coconut_typevar_A_3]:  #151 (line in Coconut source)
    """
    applyStencil :: (Index ix, Manifest r e) => Padding ix e -> Stencil ix e a -> Array r ix e -> Array DW ix a
    """  #154 (line in Coconut source)
    dimensions = arr.size.dimensions  #155 (line in Coconut source)
    before, after = [  #156 (line in Coconut source)
        zeroSz(dimensions) if sz == 0 else toSz(sz)  #157 (line in Coconut source)
        for sz in (padding.paddingFromOrigin, padding.paddingFromBottom)]  #158 (line in Coconut source)
    inside = liftSz2(lambda size, step: size - step + 1, arr.size, stencil.size)  #160 (line in Coconut source)
    sz = Sz(*(  #161 (line in Coconut source)
        a + n + b - k + 1  #162 (line in Coconut source)
        for a, n, b, k in zip(  #163 (line in Coconut source)
            tuple(before), tuple(arr.size), tuple(after), tuple(stencil.size))))  #164 (line in Coconut source)
    # Where in the array the element for an index is:
    offset = liftIndex2((_coconut_minus), stencil.center, before.unSz)  #168 (line in Coconut source)
    values, func = arr.values, stencil.func  #169 (line in Coconut source)

    # How far apart two elements are if all of both's surroundings are inside:
    distance = memoize(None)(_coconut_partial(toLinearIndex, arr.size))  #172 (line in Coconut source)

    @_coconut_tco  #174 (line in Coconut source)
    def near(ix: T.Any) -> _coconut_typevar_A_3:  #174 (line in Coconut source)
        """An element near the border."""  #175 (line in Coconut source)
        _coconut_where_at_0 = liftIndex2((_coconut.operator.add), ix, offset)  #181 (line in Coconut source)

        return _coconut_tail_call_of(func)(  #176 (line in Coconut source)
            lambda step: borderIndex(  #177 (line in Coconut source)
                padding.paddingWithElement, arr, liftIndex2((_coconut.operator.add), _coconut_where_at_0, step)))  #178 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(near, None, lambda: {"T": lambda: T, "_coconut_typevar_A_3": lambda: _coconut_typevar_A_3})  #174 (line in Coconut source)


    @_coconut_tco  #183 (line in Coconut source)
    def within(place: int) -> _coconut_typevar_A_3:  #183 (line in Coconut source)
        return _coconut_tail_call_of(func)(lambda step: values[place + distance(step)])  #183 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(within, None, lambda: {"int": lambda: int, "_coconut_typevar_A_3": lambda: _coconut_typevar_A_3})  #183 (line in Coconut source)


    @_coconut_tco  #185 (line in Coconut source)
    def at(ix: T.Any) -> _coconut_typevar_A_3:  #185 (line in Coconut source)
        if isSafeIndex(inside, liftIndex2((_coconut_minus), ix, before.unSz)):  #187 (line in Coconut source)
            return _coconut_tail_call_of(within)(toLinearIndex(arr.size, liftIndex2((_coconut.operator.add), ix, offset)))  #186 (line in Coconut source)
        return _coconut_tail_call_of(near)(ix)  #188 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(at, None, lambda: {"T": lambda: T, "_coconut_typevar_A_3": lambda: _coconut_typevar_A_3})  #185 (line in Coconut source)


    *outer, width = tuple(sz)  #191 (line in Coconut source)
    start = tuple(before)[-1]  #192 (line in Coconut source)
    stop = start + tuple(inside)[-1]  #193 (line in Coconut source)

    def row(ix: T.Any) -> _coconut.typing.Iterable[_coconut_typevar_A_3]:  #195 (line in Coconut source)
        """A row of elements, in the middle of which only the place changes."""  #196 (line in Coconut source)
        _coconut_where_whole_0 = [fromDims((*ix, i)) for i in range(width)]  #207 (line in Coconut source)
        _coconut_where_first_0 = toLinearIndex(  #208 (line in Coconut source)
            arr.size, liftIndex2((_coconut.operator.add), fromDims((*ix, start)), offset))  #209 (line in Coconut source)

        return (  #197 (line in Coconut source)
            map(near, _coconut_where_whole_0) if stop == start or not all(  #198 (line in Coconut source)
                (0 <= i - a < n for i, a, n in zip(ix, tuple(before), tuple(inside))))  #199 (line in Coconut source)
            else flatten([  #201 (line in Coconut source)
                map(near, _coconut_where_whole_0[:start]),  #202 (line in Coconut source)
                map(within, range(_coconut_where_first_0, _coconut_where_first_0 + stop - start)),  #203 (line in Coconut source)
                map(near, _coconut_where_whole_0[stop:])]))  #204 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(row, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "_coconut_typevar_A_3": lambda: _coconut_typevar_A_3})  #195 (line in Coconut source)


    return _coconut_tail_call_of(relabeled)(DW, pulled(  #212 (line in Coconut source)
        arr.comp,  #213 (line in Coconut source)
        sz,  #214 (line in Coconut source)
        at,  #215 (line in Coconut source)
        lambda: flatten(  #216 (line in Coconut source)
            map(row, [toDims(ix) for ix in indices(Sz(*outer))] if outer else [(),]))))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyStencil)  #147 (line in Coconut source)


_coconut_typevar_Ix_2 = _coconut.typing.TypeVar("_coconut_typevar_Ix_2", infer_variance=True)  #222 (line in Coconut source)
_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #222 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def makeWindowedArray(  #222 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_2, _coconut_typevar_E_5],  #223 (line in Coconut source)
    start: _coconut_typevar_Ix_2,  #224 (line in Coconut source)
    sz: SomeSize,  #225 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_Ix_2], _coconut_typevar_E_5]  #226 (line in Coconut source)
    ) -> Array[_coconut_typevar_Ix_2, _coconut_typevar_E_5]:  #227 (line in Coconut source)
    """
    makeWindowedArray :: (Index ix, Source r e) => Array r ix e -> ix -> Sz ix -> (ix -> e) -> Array DW ix e
    -- an array with other elements inside of a window
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(relabeled)(DW, pulled(arr.comp, arr.size, lambda ix: (  #232 (line in Coconut source)
        func(ix) if isSafeIndex(sz, liftIndex2((_coconut_minus), ix, start)) else arr.at(ix))))  #233 (line in Coconut source)


# Stencils for folding, whose first element is the one that they're for:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeWindowedArray)  #222 (line in Coconut source)


def idStencil(dimensions: int=2) -> Stencil[T.Any, T.Any]:  #240 (line in Coconut source)
    """
    idStencil :: Index ix => Stencil ix e e
    """  #243 (line in Coconut source)
    return Stencil(oneSz(dimensions), zeroIndex(dimensions), lambda get: get(zeroIndex(dimensions)))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(idStencil)  #240 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #247 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #247 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def foldlStencil(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_E_6], _coconut_typevar_A_4], acc: _coconut_typevar_A_4, sz: SomeSize) -> Stencil[_coconut_typevar_E_6, _coconut_typevar_A_4]:  #247 (line in Coconut source)
    """
    foldlStencil :: Index ix => (a -> e -> a) -> a -> Sz ix -> Stencil ix e a
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(sz, lambda xs: reduce(func, xs, acc))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlStencil)  #247 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #254 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def foldrStencil(func: _coconut.typing.Callable[[_coconut_typevar_E_7, _coconut_typevar_A_5], _coconut_typevar_A_5], acc: _coconut_typevar_A_5, sz: SomeSize) -> Stencil[_coconut_typevar_E_7, _coconut_typevar_A_5]:  #254 (line in Coconut source)
    """
    foldrStencil :: Index ix => (e -> a -> a) -> a -> Sz ix -> Stencil ix e a
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(sz, lambda xs: reduce(lambda x, y: func(y, x), reversed(tuple(xs)), acc))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrStencil)  #254 (line in Coconut source)


def _folding(sz: SomeSize, func: _coconut.typing.Callable[[_coconut.typing.Iterable[T.Any]], T.Any]) -> Stencil[T.Any, T.Any]:  #261 (line in Coconut source)
    _coconut_where_places_0 = list(indices(sz))  #265 (line in Coconut source)


    return Stencil(  #262 (line in Coconut source)
        toSz(sz), zeroIndex(toSz(sz).dimensions), lambda get: func(map(get, _coconut_where_places_0)))  #263 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folding)  #261 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def foldStencil(sz: SomeSize) -> Stencil[T.Any, T.Any]:  #268 (line in Coconut source)
    """
    foldStencil :: (Monoid e, Index ix) => Sz ix -> Stencil ix e e
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(foldlStencil)(mappend, mempty, sz)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldStencil)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def maxStencil(sz: SomeSize) -> Stencil[T.Any, T.Any]:  #275 (line in Coconut source)
    """
    maxStencil :: (Bounded e, Ord e, Index ix) => Sz ix -> Stencil ix e e
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(sz, max)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxStencil)  #275 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def minStencil(sz: SomeSize) -> Stencil[T.Any, T.Any]:  #282 (line in Coconut source)
    """
    minStencil :: (Bounded e, Ord e, Index ix) => Sz ix -> Stencil ix e e
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(sz, min)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minStencil)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def sumStencil(sz: SomeSize) -> Stencil[T.Any, T.Any]:  #289 (line in Coconut source)
    """
    sumStencil :: (Num e, Index ix) => Sz ix -> Stencil ix e e
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(sz, lambda xs: reduce((_coconut.operator.add), xs))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sumStencil)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def productStencil(sz: SomeSize) -> Stencil[T.Any, T.Any]:  #296 (line in Coconut source)
    """
    productStencil :: (Num e, Index ix) => Sz ix -> Stencil ix e e
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(_folding)(sz, lambda xs: reduce((_coconut.operator.mul), xs))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(productStencil)  #296 (line in Coconut source)


def avgStencil(sz: SomeSize) -> Stencil[T.Any, T.Any]:  #303 (line in Coconut source)
    """
    avgStencil :: (Fractional e, Index ix) => Sz ix -> Stencil ix e e
    """  #306 (line in Coconut source)
    return sumStencil(sz) / toSz(sz).totalElem  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(avgStencil)  #303 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #310 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #310 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #310 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #310 (line in Coconut source)

def dimapStencil(  #310 (line in Coconut source)
    before: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_1],  #311 (line in Coconut source)
    after: _coconut.typing.Callable[[_coconut_typevar_C_0], _coconut_typevar_D_0],  #312 (line in Coconut source)
    stencil: Stencil[_coconut_typevar_B_1, _coconut_typevar_C_0]  #313 (line in Coconut source)
    ) -> Stencil[_coconut_typevar_A_6, _coconut_typevar_D_0]:  #314 (line in Coconut source)
    """
    dimapStencil :: (c -> d) -> (a -> b) -> Stencil ix d a -> Stencil ix c b
    """  #317 (line in Coconut source)
    return Stencil(  #318 (line in Coconut source)
        stencil.size,  #319 (line in Coconut source)
        stencil.center,  #320 (line in Coconut source)
        lambda get: after(stencil.func(lambda step: before(get(step)))))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimapStencil)  #310 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #325 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #325 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #328 (line in Coconut source)
def lmapStencil(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_2], stencil: Stencil[_coconut_typevar_B_2, _coconut_typevar_C_1]) -> Stencil[_coconut_typevar_A_7, _coconut_typevar_C_1]:  #325 (line in Coconut source)
    """
    lmapStencil :: (c -> d) -> Stencil ix d a -> Stencil ix c a
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(dimapStencil)(func, ident, stencil)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmapStencil)  #325 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #332 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #332 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def rmapStencil(func: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_C_2], stencil: Stencil[_coconut_typevar_A_8, _coconut_typevar_B_3]) -> Stencil[_coconut_typevar_A_8, _coconut_typevar_C_2]:  #332 (line in Coconut source)
    """
    rmapStencil :: (a -> b) -> Stencil ix e a -> Stencil ix e b
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(stencil.__fmap__)(func)  #336 (line in Coconut source)


# Convolution, whose kernels are turned around, and correlation, which goes as they are:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmapStencil)  #332 (line in Coconut source)


def makeConvolutionStencil(  #342 (line in Coconut source)
    sz: SomeSize,  #343 (line in Coconut source)
    center: T.Any,  #344 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], T.Any], T.Any]  #345 (line in Coconut source)
    ) -> Stencil[T.Any, T.Any]:  #346 (line in Coconut source)
    """
    makeConvolutionStencil :: (Index ix, Num e) => Sz ix -> ix -> ((ix -> e -> e -> e) -> e -> e) -> Stencil ix e e
    -- the function gets another one, which adds an element times a number to what there is already:
    --  makeConvolutionStencil((3, 3), (1, 1), (f, acc) => f((1, 0), 4, f((0, 1), 2, acc)))
    """  #351 (line in Coconut source)
    return Stencil(toSz(sz), liftIndex2(lambda n, i: n - 1 - i, toSz(sz).unSz, center), lambda get: (  #352 (line in Coconut source)
        func(lambda step, k, acc: get(liftIndex(lambda i: -i, step)) * k + acc, 0)))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeConvolutionStencil)  #342 (line in Coconut source)


def makeCorrelationStencil(  #357 (line in Coconut source)
    sz: SomeSize,  #358 (line in Coconut source)
    center: T.Any,  #359 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], T.Any], T.Any]  #360 (line in Coconut source)
    ) -> Stencil[T.Any, T.Any]:  #361 (line in Coconut source)
    """
    makeCorrelationStencil :: (Index ix, Num e) => Sz ix -> ix -> ((ix -> e -> e -> e) -> e -> e) -> Stencil ix e e
    """  #364 (line in Coconut source)
    return Stencil(toSz(sz), center, lambda get: func(lambda step, k, acc: get(step) * k + acc, 0))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeCorrelationStencil)  #357 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def makeConvolutionStencilFromKernel(  #368 (line in Coconut source)
    kernel: Array[T.Any, T.Any]  #369 (line in Coconut source)
    ) -> Stencil[T.Any, T.Any]:  #370 (line in Coconut source)
    """
    makeConvolutionStencilFromKernel :: (Manifest r e, Index ix, Num e) => Array r ix e -> Stencil ix e e
    -- its center is the kernel's, or the element after that if a size is even
    """  #374 (line in Coconut source)
    _coconut_where_middle_0 = liftIndex((_coconut_complex_partial(_coconut.operator.floordiv, {1: 2}, 2, ())), kernel.size.unSz)  #378 (line in Coconut source)


    return _coconut_tail_call_of(_from_kernel)(kernel, liftIndex2(lambda n, i: n - 1 - i, kernel.size.unSz, _coconut_where_middle_0),  #375 (line in Coconut source)
        (lambda ix: liftIndex2((_coconut_minus), _coconut_where_middle_0, ix)))  #376 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeConvolutionStencilFromKernel)  #368 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def makeCorrelationStencilFromKernel(  #381 (line in Coconut source)
    kernel: Array[T.Any, T.Any]  #382 (line in Coconut source)
    ) -> Stencil[T.Any, T.Any]:  #383 (line in Coconut source)
    """
    makeCorrelationStencilFromKernel :: (Manifest r e, Index ix, Num e) => Array r ix e -> Stencil ix e e
    """  #386 (line in Coconut source)
    _coconut_where_middle_1 = liftIndex((_coconut_complex_partial(_coconut.operator.floordiv, {1: 2}, 2, ())), kernel.size.unSz)  #388 (line in Coconut source)


    return _coconut_tail_call_of(_from_kernel)(kernel, _coconut_where_middle_1, lambda ix: liftIndex2((_coconut_minus), ix, _coconut_where_middle_1))  #387 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeCorrelationStencilFromKernel)  #381 (line in Coconut source)


def _from_kernel(  #391 (line in Coconut source)
    kernel: Array[T.Any, T.Any],  #392 (line in Coconut source)
    center: T.Any,  #393 (line in Coconut source)
    place: _coconut.typing.Callable[[T.Any], T.Any]  #394 (line in Coconut source)
    ) -> Stencil[T.Any, T.Any]:  #395 (line in Coconut source)
    _coconut_where_found_0 = [  #399 (line in Coconut source)
        (place(ix), k) for ix, k in zip(indices(kernel.size), kernel.elements())]  #400 (line in Coconut source)


    return Stencil(  #396 (line in Coconut source)
        kernel.size, center, lambda get: reduce((_coconut.operator.add), (get(step) * k for step, k in _coconut_where_found_0)))  #397 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_kernel)  #391 (line in Coconut source)


__all__ = [  #404 (line in Coconut source)
    "applyStencil",  #405 (line in Coconut source)
    "avgStencil",  #406 (line in Coconut source)
    "dimapStencil",  #407 (line in Coconut source)
    "foldlStencil",  #408 (line in Coconut source)
    "foldrStencil",  #409 (line in Coconut source)
    "foldStencil",  #410 (line in Coconut source)
    "getStencilCenter",  #411 (line in Coconut source)
    "getStencilSize",  #412 (line in Coconut source)
    "idStencil",  #413 (line in Coconut source)
    "lmapStencil",  #414 (line in Coconut source)
    "makeConvolutionStencil",  #415 (line in Coconut source)
    "makeConvolutionStencilFromKernel",  #416 (line in Coconut source)
    "makeCorrelationStencil",  #417 (line in Coconut source)
    "makeCorrelationStencilFromKernel",  #418 (line in Coconut source)
    "makeStencil",  #419 (line in Coconut source)
    "makeWindowedArray",  #420 (line in Coconut source)
    "mapStencil",  #421 (line in Coconut source)
    "maxStencil",  #422 (line in Coconut source)
    "minStencil",  #423 (line in Coconut source)
    "noPadding",  #424 (line in Coconut source)
    "Padding",  #425 (line in Coconut source)
    "productStencil",  #426 (line in Coconut source)
    "rmapStencil",  #427 (line in Coconut source)
    "samePadding",  #428 (line in Coconut source)
    "Stencil",  #429 (line in Coconut source)
    "sumStencil"]  #430 (line in Coconut source)
