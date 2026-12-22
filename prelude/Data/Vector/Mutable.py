#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb904b2d1

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../../prelude-source/Data/Vector/Mutable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Vector.Mutable (the vector package): mutable vectors in ST or IO.

An MVector is a Python list (or a slice of one: slice, take, and drop
share the storage, as in vector), and every operation on its elements is
an ST action (ST is IO here):

    import prelude.Data.Vector as V
    import prelude.Data.Vector.Mutable as MV

    def fill_squares(mv) = mapM_(i => MV.write(mv, i, i * i), range(MV.length(mv)))

    V.create(MV.new(4) `bind` (mv => fill_squares(mv) `seqM` pure(mv)))  # (0, 1, 4, 9)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import unIO  #18 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
class MVector(_coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data MVector s a  -- a view of length elements of a list, from offset
    """  #25 (line in Coconut source)

    def __init__(self, items: T.List[_coconut_typevar_A_0], offset: int=0, length: int=-1) -> None:  #27 (line in Coconut source)
        self._items = items  # NOQA (MVector is mutable by design)  #28 (line in Coconut source)
        self._offset = offset  # NOQA (MVector is mutable by design)  #29 (line in Coconut source)
        self._length = len(items) - offset if length < 0 else length  # NOQA (MVector is mutable by design)  #30 (line in Coconut source)


    def __repr__(self) -> str:  #32 (line in Coconut source)
        return "<MVector>"  #32 (line in Coconut source)


    def __len__(self) -> int:  #34 (line in Coconut source)
        return self._length  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #34 (line in Coconut source)

def _position(mv: MVector, i: int) -> int:  #37 (line in Coconut source)
    """The index into mv's list of its element i."""  #38 (line in Coconut source)
    if not 0 <= i < mv._length:  #39 (line in Coconut source)
        raise IndexError("index out of bounds {_coconut_format_0}".format(_coconut_format_0=((i, mv._length))))  #40 (line in Coconut source)
    return mv._offset + i  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #37 (line in Coconut source)


def _get(mv: MVector, i: int) -> T.Any:  #44 (line in Coconut source)
    return mv._items[_position(mv, i)]  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #44 (line in Coconut source)


def _put(mv: MVector, i: int, x: T.Any) -> None:  #47 (line in Coconut source)
    mv._items[_position(mv, i)] = x  # NOQA (MVector is mutable by design)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #47 (line in Coconut source)


def _elems(mv: MVector) -> T.List[T.Any]:  #51 (line in Coconut source)
    return mv._items[mv._offset:mv._offset + mv._length]  #51 (line in Coconut source)


# Construction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elems)  #51 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def new(n: int) -> IO[MVector[T.Any]]:  #57 (line in Coconut source)
    """
    new :: PrimMonad m => Int -> m (MVector (PrimState m) a)
    -- (its elements are None until written)
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector([None,] * n))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(new)  #57 (line in Coconut source)


unsafeNew = new  #65 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def replicate(n: int, x: _coconut_typevar_A_1) -> IO[MVector[_coconut_typevar_A_1]]:  #68 (line in Coconut source)
    """
    replicate :: PrimMonad m => Int -> a -> m (MVector (PrimState m) a)
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector([x,] * n))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #68 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #75 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def generate(n: int, func: _coconut.typing.Callable[[int], _coconut_typevar_A_2]) -> IO[MVector[_coconut_typevar_A_2]]:  #75 (line in Coconut source)
    """
    generate :: PrimMonad m => Int -> (Int -> a) -> m (MVector (PrimState m) a)
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector([func(i) for i in range(n)]))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #75 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def thaw(v: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> IO[MVector[_coconut_typevar_A_3]]:  #82 (line in Coconut source)
    """
    thaw :: PrimMonad m => Vector a -> m (MVector (PrimState m) a)
    -- a mutable copy of v
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector(list(v)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thaw)  #82 (line in Coconut source)


unsafeThaw = thaw  #90 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def freeze(mv: MVector[_coconut_typevar_A_4]) -> IO[T.Tuple[_coconut_typevar_A_4, ...]]:  #93 (line in Coconut source)
    """
    freeze :: PrimMonad m => MVector (PrimState m) a -> m (Vector a)
    -- an immutable copy of mv
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: tuple(_elems(mv)))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeze)  #93 (line in Coconut source)


unsafeFreeze = freeze  #101 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def clone(mv: MVector[_coconut_typevar_A_5]) -> IO[MVector[_coconut_typevar_A_5]]:  #104 (line in Coconut source)
    """
    clone :: PrimMonad m => MVector (PrimState m) a -> m (MVector (PrimState m) a)
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector(_elems(mv)))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clone)  #104 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def grow(mv: MVector[_coconut_typevar_A_6], by: int) -> IO[MVector[_coconut_typevar_A_6]]:  #111 (line in Coconut source)
    """
    grow :: PrimMonad m => MVector (PrimState m) a -> Int -> m (MVector (PrimState m) a)
    -- a copy of mv with by more (unwritten) elements at the end
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector(_elems(mv) + [None,] * by))  #116 (line in Coconut source)


# Slices (sharing mv's storage):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grow)  #111 (line in Coconut source)


def length(mv: MVector) -> int:  #122 (line in Coconut source)
    return mv._length  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #122 (line in Coconut source)


def null(mv: MVector) -> bool:  #125 (line in Coconut source)
    return mv._length == 0  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def slice(i: int, n: int, mv: MVector) -> MVector:  #128 (line in Coconut source)
    """
    slice :: Int -> Int -> MVector s a -> MVector s a
    -- the n elements from index i, sharing mv's storage
    """  #132 (line in Coconut source)
    if i < 0 or n < 0 or i + n > mv._length:  #133 (line in Coconut source)
        raise IndexError("slice: invalid slice {_coconut_format_0}".format(_coconut_format_0=((i, n, mv._length))))  #134 (line in Coconut source)
    return _coconut_tail_call_of(MVector)(mv._items, mv._offset + i, n)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slice)  #128 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def take(n: int, mv: MVector) -> MVector:  #138 (line in Coconut source)
    return _coconut_tail_call_of(slice)(0, min(max(0, n), mv._length), mv)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #138 (line in Coconut source)


def drop(n: int, mv: MVector) -> MVector:  #141 (line in Coconut source)
    _coconut_where_k_0 = min(max(0, n), mv._length)  #142 (line in Coconut source)


    return slice(_coconut_where_k_0, mv._length - _coconut_where_k_0, mv)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #141 (line in Coconut source)


def splitAt(n: int, mv: MVector) -> (_coconut.typing.Tuple[MVector, MVector]):  #142 (line in Coconut source)
    return (take(n, mv), drop(n, mv))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def init(mv: MVector) -> MVector:  #148 (line in Coconut source)
    return _coconut_tail_call_of(slice)(0, mv._length - 1, mv)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #148 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def tail(mv: MVector) -> MVector:  #151 (line in Coconut source)
    return _coconut_tail_call_of(slice)(1, mv._length - 1, mv)  #151 (line in Coconut source)


# Elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #151 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def read(mv: MVector[_coconut_typevar_A_7], i: int) -> IO[_coconut_typevar_A_7]:  #157 (line in Coconut source)
    """
    read :: PrimMonad m => MVector (PrimState m) a -> Int -> m a
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get(mv, i))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #157 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def readMaybe(mv: MVector[_coconut_typevar_A_8], i: int) -> IO[Maybe[_coconut_typevar_A_8]]:  #164 (line in Coconut source)
    """
    readMaybe :: PrimMonad m => MVector (PrimState m) a -> Int -> m (Maybe a)
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Just(_get(mv, i)) if 0 <= i < mv._length else nothing)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readMaybe)  #164 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def write(mv: MVector[_coconut_typevar_A_9], i: int, x: _coconut_typevar_A_9) -> IO[Unit]:  #171 (line in Coconut source)
    """
    write :: PrimMonad m => MVector (PrimState m) a -> Int -> a -> m ()
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := _put(mv, i, x)) is None else __coconut_none_coalesce_0__))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #171 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def modify(mv: MVector[_coconut_typevar_A_10], func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_A_10], i: int) -> IO[Unit]:  #178 (line in Coconut source)
    """
    modify :: PrimMonad m => MVector (PrimState m) a -> (a -> a) -> Int -> m ()
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_1__ := _put(mv, i, func(_get(mv, i)))) is None else __coconut_none_coalesce_1__))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #178 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def exchange(mv: MVector[_coconut_typevar_A_11], i: int, x: _coconut_typevar_A_11) -> IO[_coconut_typevar_A_11]:  #185 (line in Coconut source)
    """
    exchange :: PrimMonad m => MVector (PrimState m) a -> Int -> a -> m a
    -- writes x and returns the old element
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident(_get(mv, i), side_effect=lambda _: _put(mv, i, x)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exchange)  #185 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def swap(mv: MVector[T.Any], i: int, j: int) -> IO[Unit]:  #193 (line in Coconut source)
    """
    swap :: PrimMonad m => MVector (PrimState m) a -> Int -> Int -> m ()
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _swap(mv, i, j))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap)  #193 (line in Coconut source)


def _swap(mv: MVector, i: int, j: int) -> T.Tuple[()]:  #200 (line in Coconut source)
    x, y = _get(mv, i), _get(mv, j)  #201 (line in Coconut source)
    _put(mv, i, y)  #202 (line in Coconut source)
    _put(mv, j, x)  #203 (line in Coconut source)
    return ()  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap)  #200 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def set(mv: MVector[_coconut_typevar_A_12], x: _coconut_typevar_A_12) -> IO[Unit]:  #207 (line in Coconut source)
    """
    set :: PrimMonad m => MVector (PrimState m) a -> a -> m ()
    -- every element set to x
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _fill(mv, (x,) * mv._length))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set)  #207 (line in Coconut source)


def _fill(mv: MVector, xs: _coconut.typing.Sequence[T.Any]) -> T.Tuple[()]:  #215 (line in Coconut source)
    mv._items[mv._offset:mv._offset + mv._length] = xs  # NOQA (MVector is mutable by design)  #216 (line in Coconut source)
    return ()  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #215 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #220 (line in Coconut source)
def copy(target: MVector[_coconut_typevar_A_13], source: MVector[_coconut_typevar_A_13]) -> IO[Unit]:  #220 (line in Coconut source)
    """
    copy :: PrimMonad m => MVector (PrimState m) a -> MVector (PrimState m) a -> m ()
    -- source's elements written into target (of the same length)
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _copy(target, source))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #220 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def _copy(target: MVector, source: MVector) -> T.Tuple[()]:  #228 (line in Coconut source)
    if target._length != source._length:  #229 (line in Coconut source)
        raise ValueError("copy: length mismatch {_coconut_format_0}".format(_coconut_format_0=((target._length, source._length))))  #230 (line in Coconut source)
    return _coconut_tail_call_of(_fill)(target, _elems(source))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy)  #228 (line in Coconut source)


move = copy  #234 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def nextPermutation(mv: MVector[T.Any]) -> IO[bool]:  #237 (line in Coconut source)
    """
    nextPermutation :: (PrimMonad m, Ord e) => MVector (PrimState m) e -> m Bool
    -- rearranges mv into the next permutation in lexicographic order, or
    --  returns False if it is the last one
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _next_permutation(mv))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextPermutation)  #237 (line in Coconut source)


def _next_permutation(mv: MVector) -> bool:  #246 (line in Coconut source)
    xs = _elems(mv)  #247 (line in Coconut source)
    pivots = [i for i in range(len(xs) - 1) if xs[i] < xs[i + 1]]  #248 (line in Coconut source)
    if not pivots:  #249 (line in Coconut source)
        return False  #250 (line in Coconut source)
    k = pivots[-1]  #251 (line in Coconut source)
    swap_with = max((j for j in range(k + 1, len(xs)) if xs[k] < xs[j]))  #252 (line in Coconut source)
    swapped = xs[:k] + [xs[swap_with],] + (xs[k + 1:swap_with] + [xs[k],] + xs[swap_with + 1:])[::-1]  #253 (line in Coconut source)
    _fill(mv, swapped)  #254 (line in Coconut source)
    return True  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_permutation)  #246 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[_coconut_typevar_A_14], IO[T.Any]], mv: MVector[_coconut_typevar_A_14]) -> IO[Unit]:  #258 (line in Coconut source)
    """
    mapM_ :: PrimMonad m => (a -> m b) -> MVector (PrimState m) a -> m ()
    -- (func's results are IO actions, run in order)
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: (consume)((map)(_coconut_base_compose(func, (unIO, 0, False)), _elems(mv)))))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #258 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def imapM_(func: _coconut.typing.Callable[[int, _coconut_typevar_A_15], IO[T.Any]], mv: MVector[_coconut_typevar_A_15]) -> IO[Unit]:  #266 (line in Coconut source)
    """
    imapM_ :: PrimMonad m => (Int -> a -> m b) -> MVector (PrimState m) a -> m ()
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: (consume)((starmap)(_coconut_base_compose(func, (unIO, 0, False)), (enumerate)(_elems(mv))))))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapM_)  #266 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #273 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def foldl(func: _coconut.typing.Callable[[_coconut_typevar_B_0, _coconut_typevar_A_16], _coconut_typevar_B_0], init: _coconut_typevar_B_0, mv: MVector[_coconut_typevar_A_16]) -> IO[_coconut_typevar_B_0]:  #273 (line in Coconut source)
    """
    foldl :: PrimMonad m => (b -> a -> b) -> b -> MVector (PrimState m) a -> m b
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: reduce(func, _elems(mv), init))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #273 (line in Coconut source)


foldl_ = foldl  #280 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #283 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #283 (line in Coconut source)
def ifoldl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, int, _coconut_typevar_A_17], _coconut_typevar_B_1], init: _coconut_typevar_B_1, mv: MVector[_coconut_typevar_A_17]) -> IO[_coconut_typevar_B_1]:  #283 (line in Coconut source)
    """
    ifoldl :: PrimMonad m => (b -> Int -> a -> b) -> b -> MVector (PrimState m) a -> m b
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: reduce(lambda acc, ix: func(acc, ix[0], ix[1]), enumerate(_elems(mv)), init))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldl)  #283 (line in Coconut source)


ifoldl_ = ifoldl  #290 (line in Coconut source)


__all__ = ["MVector", "new", "unsafeNew", "replicate", "generate", "thaw", "unsafeThaw", "freeze", "unsafeFreeze", "clone", "grow", "length", "null", "slice", "take", "drop", "splitAt", "init", "tail", "read", "readMaybe", "write", "modify", "exchange", "swap", "set", "copy", "move", "nextPermutation", "mapM_", "imapM_", "foldl", "foldl_", "ifoldl", "ifoldl_"]  #293 (line in Coconut source)
