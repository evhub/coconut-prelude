#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3569593b

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Linear/V.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear.V: vectors of any number of elements.

    V([1, 2, 3]) + V([10, 20, 30]) == V([11, 22, 33])

In Haskell, how many there are is part of the type. Here, it's checked when two
vectors are put together.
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.foldable import toList  #12 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #14 (line in Coconut source)
from prelude.Linear.Internal import Vector  #15 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #18 (line in Coconut source)
class V(Vector[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
    """
    newtype V n a = V {toVector :: Vector a}
    """  #21 (line in Coconut source)
    __slots__ = ("toVector",)  #22 (line in Coconut source)
    __match_args__ = ("toVector",)  #23 (line in Coconut source)

    def __init__(self, elements: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> None:  #25 (line in Coconut source)
        self.toVector: T.Tuple[_coconut_typevar_A_0, ...] = tuple(elements)  # NOQA (setting the fields of a new object)  #26 (line in Coconut source)


    def _elements(self) -> T.Tuple[_coconut_typevar_A_0, ...]:  #28 (line in Coconut source)
        return self.toVector  #28 (line in Coconut source)


    def _with(self, elements: _coconut.typing.Iterable[T.Any]) -> V[T.Any]:  #30 (line in Coconut source)
        return V(elements)  #30 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #32 (line in Coconut source)
    def __pure__(self, x: T.Any) -> V[T.Any]:  # type: ignore[override]  #32 (line in Coconut source)
        return _coconut_tail_call_of(self._coerce)(x)  #33 (line in Coconut source)


    def __indexRep__(self, position: T.Any) -> _coconut_typevar_A_0:  #35 (line in Coconut source)
        return self.toVector[position]  #35 (line in Coconut source)


    def __tabulate__(self, func: _coconut.typing.Callable[[int], T.Any]) -> V[T.Any]:  # type: ignore[override]  #37 (line in Coconut source)
        return V(map(func, range(len(self.toVector))))  #38 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #40 (line in Coconut source)
        return (isinstance)(other, V) and self.toVector == other.toVector  #40 (line in Coconut source)


    def __hash__(self) -> int:  #42 (line in Coconut source)
        return hash((V, self.toVector))  #42 (line in Coconut source)


    def __lt__(self, other: V[T.Any]) -> bool:  #44 (line in Coconut source)
        return self.toVector < other.toVector  #44 (line in Coconut source)


    def __le__(self, other: V[T.Any]) -> bool:  #46 (line in Coconut source)
        return self.toVector <= other.toVector  #46 (line in Coconut source)


    def __gt__(self, other: V[T.Any]) -> bool:  #48 (line in Coconut source)
        return self.toVector > other.toVector  #48 (line in Coconut source)


    def __ge__(self, other: V[T.Any]) -> bool:  #50 (line in Coconut source)
        return self.toVector >= other.toVector  #50 (line in Coconut source)


    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #52 (line in Coconut source)
        return iter(self.toVector)  #52 (line in Coconut source)


    def __len__(self) -> int:  #54 (line in Coconut source)
        return len(self.toVector)  #54 (line in Coconut source)


    def __repr__(self) -> str:  #56 (line in Coconut source)
        return f"V({list(self.toVector)!r})"  #56 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #56 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #56 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)

def toVector(v: V[_coconut_typevar_A_1]) -> T.Tuple[_coconut_typevar_A_1, ...]:  #59 (line in Coconut source)
    """
    toVector :: V n a -> Vector a
    """  #62 (line in Coconut source)
    return v.toVector  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toVector)  #59 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def fromVector(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> Maybe[V[_coconut_typevar_A_2]]:  #66 (line in Coconut source)
    """
    fromVector :: Dim n => Vector a -> Maybe (V n a)
    -- the vector of n elements, if that's how many there are
    """  #70 (line in Coconut source)
    _coconut_where_v_0 = V(xs)  #72 (line in Coconut source)


    if len(_coconut_where_v_0) == n:  #71 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_v_0)  #71 (line in Coconut source)
    return nothing  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromVector)  #66 (line in Coconut source)


def dim(v: T.Any) -> int:  #75 (line in Coconut source)
    """
    dim :: (Foldable t, Dim n) => V n a -> Int
    -- the number of elements
    """  #79 (line in Coconut source)
    return len(list(toList(v)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dim)  #75 (line in Coconut source)


def toV(v: T.Any) -> V[T.Any]:  #83 (line in Coconut source)
    """
    toV :: Finite v => v a -> V (Size v) a
    -- a vector of any type as a V: toV(V2(1, 2)) == V([1, 2])
    """  #87 (line in Coconut source)
    return V(toList(v))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toV)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def fromV(like: T.Any, v: V[T.Any]) -> T.Any:  #91 (line in Coconut source)
    """
    fromV :: Finite v => V (Size v) a -> v a
    -- toV's inverse, given a type of vector (or a vector) to make
    """  #95 (line in Coconut source)
    if (isinstance)(like, type):  #96 (line in Coconut source)
        return _coconut_tail_call_of(like._of)(v.toVector)  #96 (line in Coconut source)
    return _coconut_tail_call_of(like._with)(v.toVector)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromV)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _V(like: T.Any) -> T.Any:  #99 (line in Coconut source)
    """
    _V :: (Finite u, Finite v) => Iso (V (Size u) a) (V (Size v) b) (u a) (v b)
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(iso)(_coconut_partial(fromV, like), toV)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_V)  #99 (line in Coconut source)


__all__ = ["V", "toVector", "fromVector", "dim", "toV", "fromV", "_V"]  #106 (line in Coconut source)
