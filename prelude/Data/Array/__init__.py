#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd18d3be

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../../prelude-source/Data/Array/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Array: immutable boxed arrays indexed by any Ix type (ints, chars,
tuples of them, ...).

Haskell's (!) is index and (//) is update (Python has no such operators).
An Array is a Functor, Foldable (over its elements), and Traversable.
Elements that array or listArray leave unset raise ErrorCall when read.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.foldable import traverse  #13 (line in Coconut source)
from prelude.base.show import showsPrec  #14 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.Data.Ix import range_  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Ix import inRange  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Ix import rangeSize  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Ix import index as ix_index  # NOQA (re-exported)  #16 (line in Coconut source)


E = T.TypeVar("E")  #24 (line in Coconut source)


class _Unset():  #27 (line in Coconut source)
    """The value of an array element that was never given one (Haskell's bottom)."""  #28 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)

    def __repr__(self) -> str:  #31 (line in Coconut source)
        return "<undefined array element>"  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #31 (line in Coconut source)

_unset: T.Any = _Unset()  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_Array(_coconut.typing.Tuple['(_coconut.typing.Tuple[T.Any, T.Any])', 'T.Tuple[_coconut_typevar_E_0, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0]):  #37 (line in Coconut source)
        __match_args__ = ('arrBounds', 'arrElems')  #37 (line in Coconut source)
        def __new__(cls, arrBounds: '(_coconut.typing.Tuple[T.Any, T.Any])', arrElems: 'T.Tuple[_coconut_typevar_E_0, ...]'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def arrBounds(self) -> '(_coconut.typing.Tuple[T.Any, T.Any])':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def arrElems(self) -> 'T.Tuple[_coconut_typevar_E_0, ...]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_Array(_coconut.typing.NamedTuple("Array", [("arrBounds", '(_coconut.typing.Tuple[T.Any, T.Any])'), ("arrElems", 'T.Tuple[_coconut_typevar_E_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_E_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class Array(_coconut_data_fields_Array[_coconut_typevar_E_0], _coconut.typing.Generic[_coconut_typevar_E_0]):  #37 (line in Coconut source)
    """
    data Array i e
    -- Array(bounds, elems) holds the elements in range_(bounds) order;
    --  build arrays with array, listArray, or accumArray
    """  #42 (line in Coconut source)

    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('arrBounds', 'arrElems')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        arrBounds: (_coconut.typing.Tuple[T.Any, T.Any])  #37 (line in Coconut source)
        arrElems: T.Tuple[_coconut_typevar_E_0, ...]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arrBounds, arrElems,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    @_coconut_tco  #44 (line in Coconut source)
    def __toList__(self) -> T.List[_coconut_typevar_E_0]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(elems)(self)  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_B_0]) -> Array[_coconut_typevar_B_0]:  #46 (line in Coconut source)
        return _coconut_tail_call_of(Array)(self.arrBounds, (tuple)((map)(lambda x: _unset if x is _unset else func(x), self.arrElems)))  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #49 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(lambda xs: Array(self.arrBounds, tuple(xs)), traverse(func, elems(self)))  #50 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #52 (line in Coconut source)
        _coconut_where_inner_0 = "array " + showsPrec(11, self.arrBounds)("") + " " + showsPrec(11, assocs(self))("")  #54 (line in Coconut source)

# Haskell orders arrays by their assocs
        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 10 else _coconut_where_inner_0) + s  #53 (line in Coconut source)


    def __lt__(self, other: Array[_coconut_typevar_E_0]) -> bool:  # type: ignore  #57 (line in Coconut source)
        return assocs(self) < assocs(other)  # type: ignore  #57 (line in Coconut source)

    def __le__(self, other: Array[_coconut_typevar_E_0]) -> bool:  # type: ignore  #58 (line in Coconut source)
        return assocs(self) <= assocs(other)  # type: ignore  #58 (line in Coconut source)

    def __gt__(self, other: Array[_coconut_typevar_E_0]) -> bool:  # type: ignore  #59 (line in Coconut source)
        return assocs(self) > assocs(other)  # type: ignore  #59 (line in Coconut source)

    def __ge__(self, other: Array[_coconut_typevar_E_0]) -> bool:  # type: ignore  #60 (line in Coconut source)
        return assocs(self) >= assocs(other)  # type: ignore  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arrBounds', 'arrElems'))  # type: ignore  #60 (line in Coconut source)

@_coconut_tco  #63 (line in Coconut source)
def _defined(x: T.Any) -> T.Any:  #63 (line in Coconut source)
    if x is _unset:  #64 (line in Coconut source)
        return _coconut_tail_call_of(error)("(Array.!): undefined array element")  #64 (line in Coconut source)
    return x  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defined)  #63 (line in Coconut source)


def _positions(bnds: (_coconut.typing.Tuple[T.Any, T.Any]), assocs_: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, T.Any])]:  #67 (line in Coconut source)
    return ((ix_index(bnds, i), v) for i, v in assocs_)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_positions)  #67 (line in Coconut source)


def array(bnds: (_coconut.typing.Tuple[T.Any, T.Any]), assocs_: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, E])]) -> Array[E]:  #71 (line in Coconut source)
    """
    array :: Ix i => (i, i) -> [(i, e)] -> Array i e
    -- indices missing from the list are undefined (reading one is an
    --  error); for a repeated index the last value wins
    """  #76 (line in Coconut source)
    _coconut_where_given_0 = dict(_positions(bnds, assocs_))  #78 (line in Coconut source)


    return Array(bnds, tuple((_coconut_where_given_0.get(n, _unset) for n in range(rangeSize(bnds)))))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array)  #71 (line in Coconut source)


def listArray(bnds: (_coconut.typing.Tuple[T.Any, T.Any]), xs: _coconut.typing.Iterable[E]) -> Array[E]:  #81 (line in Coconut source)
    """
    listArray :: Ix i => (i, i) -> [e] -> Array i e
    -- fills the array in index order; a short list leaves the rest undefined
    """  #85 (line in Coconut source)
    _coconut_where_size_0 = rangeSize(bnds)  #87 (line in Coconut source)
    _coconut_where_items_0 = (tuple)(_coconut_iter_getitem(xs, _coconut.slice(None, _coconut_where_size_0)))  #88 (line in Coconut source)


    return Array(bnds, _coconut_where_items_0 + (_unset,) * (_coconut_where_size_0 - len(_coconut_where_items_0)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listArray)  #81 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def accumArray(func: _coconut.typing.Callable[[E, _coconut_typevar_A_0], E], init: E, bnds: (_coconut.typing.Tuple[T.Any, T.Any]), assocs_: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_0])]) -> Array[E]:  #91 (line in Coconut source)
    """
    accumArray :: Ix i => (e -> a -> e) -> e -> (i, i) -> [(i, a)] -> Array i e
    -- each element is init combined, from the left, with the values given
    --  for its index (e.g. a histogram is accumArray((+), 0, bnds, ...))
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(accum, {0: func, 2: assocs_}, 3, ())))(Array(bnds, (init,) * rangeSize(bnds)))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumArray)  #91 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def index(arr: Array[E], i: T.Any) -> E:  #100 (line in Coconut source)
    """
    (!) :: Ix i => Array i e -> i -> e
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(_defined)(arr.arrElems[ix_index(arr.arrBounds, i)])  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #100 (line in Coconut source)


def bounds(arr: Array[T.Any]) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #107 (line in Coconut source)
    """
    bounds :: Array i e -> (i, i)
    """  #110 (line in Coconut source)
    return arr.arrBounds  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounds)  #107 (line in Coconut source)


def numElements(arr: Array[T.Any]) -> int:  #114 (line in Coconut source)
    """
    numElements :: Array i e -> Int
    """  #117 (line in Coconut source)
    return len(arr.arrElems)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numElements)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def indices(arr: Array[T.Any]) -> T.List[T.Any]:  #121 (line in Coconut source)
    """
    indices :: Ix i => Array i e -> [i]
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(range_)(arr.arrBounds)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indices)  #121 (line in Coconut source)


def elems(arr: Array[E]) -> T.List[E]:  #128 (line in Coconut source)
    """
    elems :: Array i e -> [e]
    """  #131 (line in Coconut source)
    return ((list)((map)(_defined, arr.arrElems)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #128 (line in Coconut source)


def assocs(arr: Array[E]) -> T.List[(_coconut.typing.Tuple[T.Any, E])]:  #139 (line in Coconut source)
    """
    assocs :: Ix i => Array i e -> [(i, e)]
    """  #142 (line in Coconut source)
    return (list)(zip(indices(arr), elems(arr)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assocs)  #139 (line in Coconut source)


def update(arr: Array[E], assocs_: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, E])]) -> Array[E]:  #146 (line in Coconut source)
    """
    (//) :: Ix i => Array i e -> [(i, e)] -> Array i e
    -- a copy of arr with the given elements replaced
    """  #150 (line in Coconut source)
    _coconut_where_new_0 = dict(_positions(arr.arrBounds, assocs_))  #152 (line in Coconut source)


    return Array(arr.arrBounds, tuple((_coconut_where_new_0.get(n, x) for n, x in enumerate(arr.arrElems))))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #146 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #151 (line in Coconut source)

def accum(func: _coconut.typing.Callable[[E, _coconut_typevar_A_1], E], arr: Array[E], assocs_: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_1])]) -> Array[E]:  #155 (line in Coconut source)
    """
    accum :: Ix i => (e -> a -> e) -> Array i e -> [(i, a)] -> Array i e
    -- combines each element with the values given for its index
    """  #159 (line in Coconut source)
    _coconut_where_groups_0 = collectby(_coconut.operator.itemgetter((0)), _positions(arr.arrBounds, assocs_), value_func=_coconut.operator.itemgetter((1)))  #161 (line in Coconut source)


    return Array(arr.arrBounds, tuple((reduce(func, _coconut_where_groups_0.get(n, ()), x) for n, x in enumerate(arr.arrElems))))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #155 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def ixmap(bnds: (_coconut.typing.Tuple[T.Any, T.Any]), func: _coconut.typing.Callable[[T.Any], T.Any], arr: Array[E]) -> Array[E]:  #164 (line in Coconut source)
    """
    ixmap :: (Ix i, Ix j) => (i, i) -> (i -> j) -> Array j e -> Array i e
    -- the array whose element at i is arr's element at func(i)
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(Array)(bnds, tuple((arr.arrElems[ix_index(arr.arrBounds, func(i))] for i in range_(bnds))))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ixmap)  #164 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def amap(func: _coconut.typing.Callable[[E], _coconut_typevar_B_1], arr: Array[E]) -> Array[_coconut_typevar_B_1]:  #172 (line in Coconut source)
    """
    amap :: (a -> b) -> Array i a -> Array i b
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(arr.__fmap__)(func)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(amap)  #172 (line in Coconut source)


__all__ = ["Array", "array", "listArray", "accumArray", "index", "bounds", "numElements", "indices", "elems", "assocs", "update", "accum", "ixmap", "amap", "range_", "inRange", "rangeSize"]  #179 (line in Coconut source)
