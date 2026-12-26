#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7a7bdf81

# Compiled with Coconut version 3.4.0-post_dev75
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #16 (line in Coconut source)

from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import unIO  #18 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.base.types import Ordering  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.types import lt  #19 (line in Coconut source)
from prelude.base.types import gt  #19 (line in Coconut source)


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
        raise IndexError(f"index out of bounds {(i, mv._length)}")  #40 (line in Coconut source)
    return mv._offset + i  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_position)  #37 (line in Coconut source)


def _get(mv: MVector, i: int) -> T.Any:  #44 (line in Coconut source)
    return mv._items[_position(mv, i)]  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #44 (line in Coconut source)


def _put(mv: MVector, i: int, x: T.Any) -> None:  #47 (line in Coconut source)
    mv._items[_position(mv, i)] = x  # NOQA (MVector is mutable by design)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #47 (line in Coconut source)


def _elems(mv: MVector) -> T.List[T.Any]:  #51 (line in Coconut source)
    return mv._items[  #51 (line in Coconut source)
        mv._offset:mv._offset + mv._length]  #52 (line in Coconut source)


# Construction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elems)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def new(n: int) -> IO[MVector[T.Any]]:  #59 (line in Coconut source)
    """
    new :: PrimMonad m => Int -> m (MVector (PrimState m) a)
    -- (its elements are None until written)
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector([None,] * n))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(new)  #59 (line in Coconut source)


unsafeNew = new  #67 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def replicate(n: int, x: _coconut_typevar_A_1) -> IO[MVector[_coconut_typevar_A_1]]:  #70 (line in Coconut source)
    """
    replicate :: PrimMonad m => Int -> a -> m (MVector (PrimState m) a)
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector([x,] * n))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #70 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def generate(n: int, func: _coconut.typing.Callable[[int], _coconut_typevar_A_2]) -> IO[MVector[_coconut_typevar_A_2]]:  #77 (line in Coconut source)
    """
    generate :: PrimMonad m => Int -> (Int -> a) -> m (MVector (PrimState m) a)
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector([func(i) for i in range(n)]))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #77 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def thaw(v: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> IO[MVector[_coconut_typevar_A_3]]:  #84 (line in Coconut source)
    """
    thaw :: PrimMonad m => Vector a -> m (MVector (PrimState m) a)
    -- a mutable copy of v
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector(list(v)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thaw)  #84 (line in Coconut source)


unsafeThaw = thaw  #92 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def freeze(mv: MVector[_coconut_typevar_A_4]) -> IO[T.Tuple[_coconut_typevar_A_4, ...]]:  #95 (line in Coconut source)
    """
    freeze :: PrimMonad m => MVector (PrimState m) a -> m (Vector a)
    -- an immutable copy of mv
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: tuple(_elems(mv)))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeze)  #95 (line in Coconut source)


unsafeFreeze = freeze  #103 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def clone(mv: MVector[_coconut_typevar_A_5]) -> IO[MVector[_coconut_typevar_A_5]]:  #106 (line in Coconut source)
    """
    clone :: PrimMonad m => MVector (PrimState m) a -> m (MVector (PrimState m) a)
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector(_elems(mv)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clone)  #106 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def grow(mv: MVector[_coconut_typevar_A_6], by: int) -> IO[MVector[_coconut_typevar_A_6]]:  #113 (line in Coconut source)
    """
    grow :: PrimMonad m => MVector (PrimState m) a -> Int -> m (MVector (PrimState m) a)
    -- a copy of mv with by more (unwritten) elements at the end
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector(_elems(mv) + [None,] * by))  #118 (line in Coconut source)


# Slices (sharing mv's storage):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grow)  #113 (line in Coconut source)


def length(mv: MVector) -> int:  #124 (line in Coconut source)
    return mv._length  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #124 (line in Coconut source)


def null(mv: MVector) -> bool:  #127 (line in Coconut source)
    return mv._length == 0  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #127 (line in Coconut source)


def slice(i: int, n: int, mv: MVector) -> MVector:  #130 (line in Coconut source)
    """
    slice :: Int -> Int -> MVector s a -> MVector s a
    -- the n elements from index i, sharing mv's storage
    """  #134 (line in Coconut source)
    if i < 0 or n < 0 or i + n > mv._length:  #135 (line in Coconut source)
        raise IndexError(f"slice: invalid slice {(i, n, mv._length)}")  #136 (line in Coconut source)
    return MVector(mv._items, mv._offset + i, n)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slice)  #130 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def take(n: int, mv: MVector) -> MVector:  #140 (line in Coconut source)
    return _coconut_tail_call_of(slice)(0, min(max(0, n), mv._length), mv)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def drop(n: int, mv: MVector) -> MVector:  #143 (line in Coconut source)
    _coconut_where_k_0 = min(max(0, n), mv._length)  #144 (line in Coconut source)


    return _coconut_tail_call_of(slice)(_coconut_where_k_0, mv._length - _coconut_where_k_0, mv)  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #143 (line in Coconut source)


def splitAt(n: int, mv: MVector) -> (_coconut.typing.Tuple[MVector, MVector]):  #147 (line in Coconut source)
    return (take(n, mv), drop(n, mv))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #147 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def init(mv: MVector) -> MVector:  #150 (line in Coconut source)
    return _coconut_tail_call_of(slice)(0, mv._length - 1, mv)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #150 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def tail(mv: MVector) -> MVector:  #153 (line in Coconut source)
    return _coconut_tail_call_of(slice)(1, mv._length - 1, mv)  #153 (line in Coconut source)


# Elements:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #153 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def read(mv: MVector[_coconut_typevar_A_7], i: int) -> IO[_coconut_typevar_A_7]:  #159 (line in Coconut source)
    """
    read :: PrimMonad m => MVector (PrimState m) a -> Int -> m a
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _get(mv, i))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(read)  #159 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def readMaybe(mv: MVector[_coconut_typevar_A_8], i: int) -> IO[Maybe[_coconut_typevar_A_8]]:  #166 (line in Coconut source)
    """
    readMaybe :: PrimMonad m => MVector (PrimState m) a -> Int -> m (Maybe a)
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Just(_get(mv, i)) if 0 <= i < mv._length else nothing)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readMaybe)  #166 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def write(mv: MVector[_coconut_typevar_A_9], i: int, x: _coconut_typevar_A_9) -> IO[Unit]:  #173 (line in Coconut source)
    """
    write :: PrimMonad m => MVector (PrimState m) a -> Int -> a -> m ()
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_0__ := _put(mv, i, x)) is None else __coconut_none_coalesce_0__))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #173 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #180 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def modify(mv: MVector[_coconut_typevar_A_10], func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_A_10], i: int) -> IO[Unit]:  #180 (line in Coconut source)
    """
    modify :: PrimMonad m => MVector (PrimState m) a -> (a -> a) -> Int -> m ()
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_1__ := _put(mv, i, func(_get(mv, i)))) is None else __coconut_none_coalesce_1__))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #180 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def exchange(mv: MVector[_coconut_typevar_A_11], i: int, x: _coconut_typevar_A_11) -> IO[_coconut_typevar_A_11]:  #187 (line in Coconut source)
    """
    exchange :: PrimMonad m => MVector (PrimState m) a -> Int -> a -> m a
    -- writes x and returns the old element
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident(_get(mv, i), side_effect=lambda _: _put(mv, i, x)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exchange)  #187 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def swap(mv: MVector[T.Any], i: int, j: int) -> IO[Unit]:  #195 (line in Coconut source)
    """
    swap :: PrimMonad m => MVector (PrimState m) a -> Int -> Int -> m ()
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _swap(mv, i, j))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swap)  #195 (line in Coconut source)


def _swap(mv: MVector, i: int, j: int) -> (_coconut.typing.Tuple[()]):  #202 (line in Coconut source)
    x, y = _get(mv, i), _get(mv, j)  #203 (line in Coconut source)
    _put(mv, i, y)  #204 (line in Coconut source)
    _put(mv, j, x)  #205 (line in Coconut source)
    return ()  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swap)  #202 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def set(mv: MVector[_coconut_typevar_A_12], x: _coconut_typevar_A_12) -> IO[Unit]:  #209 (line in Coconut source)
    """
    set :: PrimMonad m => MVector (PrimState m) a -> a -> m ()
    -- every element set to x
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _fill(mv, (x,) * mv._length))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set)  #209 (line in Coconut source)


def _fill(mv: MVector, xs: _coconut.typing.Sequence[T.Any]) -> (_coconut.typing.Tuple[()]):  #217 (line in Coconut source)
    mv._items[mv._offset:mv._offset + mv._length] = xs  # NOQA (MVector is mutable by design)  #218 (line in Coconut source)
    return ()  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill)  #217 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #222 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def copy(target: MVector[_coconut_typevar_A_13], source: MVector[_coconut_typevar_A_13]) -> IO[Unit]:  #222 (line in Coconut source)
    """
    copy :: PrimMonad m => MVector (PrimState m) a -> MVector (PrimState m) a -> m ()
    -- source's elements written into target (of the same length)
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _copy(target, source))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copy)  #222 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _copy(target: MVector, source: MVector) -> (_coconut.typing.Tuple[()]):  #230 (line in Coconut source)
    if target._length != source._length:  #231 (line in Coconut source)
        raise ValueError(f"copy: length mismatch {(target._length, source._length)}")  #232 (line in Coconut source)
    return _coconut_tail_call_of(_fill)(target, _elems(source))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy)  #230 (line in Coconut source)


move = copy  #236 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def nextPermutation(mv: MVector[T.Any]) -> IO[bool]:  #239 (line in Coconut source)
    """
    nextPermutation :: (PrimMonad m, Ord e) => MVector (PrimState m) e -> m Bool
    -- rearranges mv into the next permutation in lexicographic order, or
    --  returns False if it is the last one
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _next_permutation((_coconut.operator.lt), mv))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextPermutation)  #239 (line in Coconut source)


def _next_permutation(before: _coconut.typing.Callable[[T.Any, T.Any], bool], mv: MVector) -> bool:  #248 (line in Coconut source)
    xs = _elems(mv)  #249 (line in Coconut source)
    pivots = [i for i in range(len(xs) - 1) if before(xs[i], xs[i + 1])]  #250 (line in Coconut source)
    if not pivots:  #251 (line in Coconut source)
        return False  #252 (line in Coconut source)
    k = pivots[-1]  #253 (line in Coconut source)
    swap_with = max((j for j in range(k + 1, len(xs)) if before(xs[k], xs[j])))  #254 (line in Coconut source)
    swapped = (  #255 (line in Coconut source)
        xs[:k]  #256 (line in Coconut source)
        + [xs[swap_with],]  #257 (line in Coconut source)
        + (xs[k + 1:swap_with] + [xs[k],] + xs[swap_with + 1:])[::-1])  #258 (line in Coconut source)
    _fill(mv, swapped)  #260 (line in Coconut source)
    return True  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_permutation)  #248 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[_coconut_typevar_A_14], IO[T.Any]], mv: MVector[_coconut_typevar_A_14]) -> IO[Unit]:  #264 (line in Coconut source)
    """
    mapM_ :: PrimMonad m => (a -> m b) -> MVector (PrimState m) a -> m ()
    -- (func's results are IO actions, run in order)
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ident((), side_effect=lambda _: (consume)((map)(_coconut_base_compose(func, (unIO, 0, False)), _elems(mv)))))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #264 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #272 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def imapM_(func: _coconut.typing.Callable[[int, _coconut_typevar_A_15], IO[T.Any]], mv: MVector[_coconut_typevar_A_15]) -> IO[Unit]:  #272 (line in Coconut source)
    """
    imapM_ :: PrimMonad m => (Int -> a -> m b) -> MVector (PrimState m) a -> m ()
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #276 (line in Coconut source)
        lambda: ident((),  #277 (line in Coconut source)
            side_effect=lambda _:  #279 (line in Coconut source)
            (consume)(  #281 (line in Coconut source)
            (starmap)(  #279 (line in Coconut source)
                _coconut_base_compose(func, (unIO, 0, False)),  #280 (line in Coconut source)
            (enumerate)(_elems(mv))))))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapM_)  #272 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #286 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #286 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def foldl(func: _coconut.typing.Callable[[_coconut_typevar_B_0, _coconut_typevar_A_16], _coconut_typevar_B_0], init: _coconut_typevar_B_0, mv: MVector[_coconut_typevar_A_16]) -> IO[_coconut_typevar_B_0]:  #286 (line in Coconut source)
    """
    foldl :: PrimMonad m => (b -> a -> b) -> b -> MVector (PrimState m) a -> m b
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: reduce(func, _elems(mv), init))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #286 (line in Coconut source)


foldl_ = foldl  #293 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #296 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #296 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def ifoldl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, int, _coconut_typevar_A_17], _coconut_typevar_B_1], init: _coconut_typevar_B_1, mv: MVector[_coconut_typevar_A_17]) -> IO[_coconut_typevar_B_1]:  #296 (line in Coconut source)
    """
    ifoldl :: PrimMonad m => (b -> Int -> a -> b) -> b -> MVector (PrimState m) a -> m b
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: reduce(lambda acc, ix: func(acc, ix[0], ix[1]), enumerate(_elems(mv)), init))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldl)  #296 (line in Coconut source)


ifoldl_ = ifoldl  #303 (line in Coconut source)


IOVector = STVector = MVector  #306 (line in Coconut source)
unsafeSlice = slice  #307 (line in Coconut source)
unsafeInit = init  #308 (line in Coconut source)
unsafeTail = tail  #309 (line in Coconut source)
unsafeTake = take  #310 (line in Coconut source)
unsafeDrop = drop  #311 (line in Coconut source)
unsafeGrow = grow  #312 (line in Coconut source)
unsafeRead = read  #313 (line in Coconut source)
unsafeWrite = write  #314 (line in Coconut source)
unsafeModify = modify  #315 (line in Coconut source)
unsafeSwap = swap  #316 (line in Coconut source)
unsafeExchange = exchange  #317 (line in Coconut source)
unsafeCopy = copy  #318 (line in Coconut source)
unsafeMove = move  #319 (line in Coconut source)


def overlaps(mv1: MVector, mv2: MVector) -> bool:  #322 (line in Coconut source)
    """
    overlaps :: MVector s a -> MVector s a -> Bool
    -- whether they share any elements
    """  #326 (line in Coconut source)
    return mv1._items is mv2._items and max(mv1._offset, mv2._offset) < min(  #327 (line in Coconut source)
        mv1._offset + mv1._length, mv2._offset + mv2._length)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlaps)  #322 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def replicateM(n: int, action: IO[_coconut_typevar_A_18]) -> IO[MVector[_coconut_typevar_A_18]]:  #332 (line in Coconut source)
    """
    replicateM :: PrimMonad m => Int -> m a -> m (MVector (PrimState m) a)
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(generateM)(n, lambda _: action)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #332 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def generateM(n: int, func: _coconut.typing.Callable[[int], IO[_coconut_typevar_A_19]]) -> IO[MVector[_coconut_typevar_A_19]]:  #339 (line in Coconut source)
    """
    generateM :: PrimMonad m => Int -> (Int -> m a) -> m (MVector (PrimState m) a)
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MVector([unIO(func(i)) for i in range(n)]))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateM)  #339 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def clear(mv: MVector[T.Any]) -> IO[Unit]:  #346 (line in Coconut source)
    """
    clear :: PrimMonad m => MVector (PrimState m) a -> m ()
    -- drops the references to its elements
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(set)(mv, None)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clear)  #346 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #354 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def modifyM(mv: MVector[_coconut_typevar_A_20], func: _coconut.typing.Callable[[_coconut_typevar_A_20], IO[_coconut_typevar_A_20]], i: int) -> IO[Unit]:  #354 (line in Coconut source)
    """
    modifyM :: PrimMonad m => MVector (PrimState m) a -> (a -> m a) -> Int -> m ()
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (() if (__coconut_none_coalesce_2__ := _put(mv, i, unIO(func(_get(mv, i))))) is None else __coconut_none_coalesce_2__))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyM)  #354 (line in Coconut source)


unsafeModifyM = modifyM  #361 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def forM_(mv: MVector[_coconut_typevar_A_21], func: _coconut.typing.Callable[[_coconut_typevar_A_21], IO[T.Any]]) -> IO[Unit]:  #364 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, mv)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #364 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #367 (line in Coconut source)

@_coconut_tco  #367 (line in Coconut source)
def iforM_(mv: MVector[_coconut_typevar_A_22], func: _coconut.typing.Callable[[int, _coconut_typevar_A_22], IO[T.Any]]) -> IO[Unit]:  #367 (line in Coconut source)
    return _coconut_tail_call_of(imapM_)(func, mv)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforM_)  #367 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #370 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #370 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def ifoldr(func: _coconut.typing.Callable[[int, _coconut_typevar_A_23, _coconut_typevar_B_2], _coconut_typevar_B_2], init: _coconut_typevar_B_2, mv: MVector[_coconut_typevar_A_23]) -> IO[_coconut_typevar_B_2]:  #370 (line in Coconut source)
    """
    ifoldr :: PrimMonad m => (Int -> a -> b -> b) -> b -> MVector (PrimState m) a -> m b
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #374 (line in Coconut source)
        lambda: reduce(  #375 (line in Coconut source)
            lambda acc, ix: func(ix[0], ix[1], acc), _coconut_iter_getitem(enumerate(_elems(mv)), _coconut.slice(None, None, -1)), init))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldr)  #370 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #381 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #381 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def foldr(func: _coconut.typing.Callable[[_coconut_typevar_A_24, _coconut_typevar_B_3], _coconut_typevar_B_3], init: _coconut_typevar_B_3, mv: MVector[_coconut_typevar_A_24]) -> IO[_coconut_typevar_B_3]:  #381 (line in Coconut source)
    """
    foldr :: PrimMonad m => (a -> b -> b) -> b -> MVector (PrimState m) a -> m b
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(ifoldr)(lambda _, x, acc: func(x, acc), init, mv)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #381 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #388 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #388 (line in Coconut source)

@_coconut_tco  #391 (line in Coconut source)
def foldM(func: _coconut.typing.Callable[[_coconut_typevar_B_4, _coconut_typevar_A_25], IO[_coconut_typevar_B_4]], init: _coconut_typevar_B_4, mv: MVector[_coconut_typevar_A_25]) -> IO[_coconut_typevar_B_4]:  #388 (line in Coconut source)
    """
    foldM :: PrimMonad m => (b -> a -> m b) -> b -> MVector (PrimState m) a -> m b
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(foldl)(_coconut_base_compose(func, (unIO, 0, False)), init, mv)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #388 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #395 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #395 (line in Coconut source)

@_coconut_tco  #398 (line in Coconut source)
def ifoldM(func: _coconut.typing.Callable[[_coconut_typevar_B_5, int, _coconut_typevar_A_26], IO[_coconut_typevar_B_5]], init: _coconut_typevar_B_5, mv: MVector[_coconut_typevar_A_26]) -> IO[_coconut_typevar_B_5]:  #395 (line in Coconut source)
    """
    ifoldM :: PrimMonad m => (b -> Int -> a -> m b) -> b -> MVector (PrimState m) a -> m b
    """  #398 (line in Coconut source)
    return _coconut_tail_call_of(ifoldl)(_coconut_base_compose(func, (unIO, 0, False)), init, mv)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldM)  #395 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #402 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #402 (line in Coconut source)

@_coconut_tco  #405 (line in Coconut source)
def foldrM(func: _coconut.typing.Callable[[_coconut_typevar_A_27, _coconut_typevar_B_6], IO[_coconut_typevar_B_6]], init: _coconut_typevar_B_6, mv: MVector[_coconut_typevar_A_27]) -> IO[_coconut_typevar_B_6]:  #402 (line in Coconut source)
    """
    foldrM :: PrimMonad m => (a -> b -> m b) -> b -> MVector (PrimState m) a -> m b
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(_coconut_base_compose(func, (unIO, 0, False)), init, mv)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrM)  #402 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #409 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #409 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def ifoldrM(func: _coconut.typing.Callable[[int, _coconut_typevar_A_28, _coconut_typevar_B_7], IO[_coconut_typevar_B_7]], init: _coconut_typevar_B_7, mv: MVector[_coconut_typevar_A_28]) -> IO[_coconut_typevar_B_7]:  #409 (line in Coconut source)
    """
    ifoldrM :: PrimMonad m => (Int -> a -> b -> m b) -> b -> MVector (PrimState m) a -> m b
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of(ifoldr)(_coconut_base_compose(func, (unIO, 0, False)), init, mv)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldrM)  #409 (line in Coconut source)


foldM_ = foldM  # foldM' (and so on: evaluation is already strict)  #416 (line in Coconut source)
ifoldM_ = ifoldM  #417 (line in Coconut source)
foldr_ = foldr  #418 (line in Coconut source)
ifoldr_ = ifoldr  #419 (line in Coconut source)
foldrM_ = foldrM  #420 (line in Coconut source)
ifoldrM_ = ifoldrM  #421 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def nextPermutationBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], mv: MVector[T.Any]) -> IO[bool]:  #424 (line in Coconut source)
    """
    nextPermutationBy :: PrimMonad m => (e -> e -> Ordering) -> MVector (PrimState m) e -> m Bool
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _next_permutation(lambda x, y: cmp(x, y) == lt, mv))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nextPermutationBy)  #424 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def prevPermutation(mv: MVector[T.Any]) -> IO[bool]:  #431 (line in Coconut source)
    """
    prevPermutation :: (PrimMonad m, Ord e) => MVector (PrimState m) e -> m Bool
    -- nextPermutation the other way, returning False at the first one
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _next_permutation((_coconut.operator.gt), mv))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prevPermutation)  #431 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def prevPermutationBy(cmp: _coconut.typing.Callable[[T.Any, T.Any], Ordering], mv: MVector[T.Any]) -> IO[bool]:  #439 (line in Coconut source)
    """
    prevPermutationBy :: PrimMonad m => (e -> e -> Ordering) -> MVector (PrimState m) e -> m Bool
    """  #442 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _next_permutation(lambda x, y: cmp(x, y) == gt, mv))  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prevPermutationBy)  #439 (line in Coconut source)


__all__ = [  #446 (line in Coconut source)
    "MVector",  #447 (line in Coconut source)
    "new",  #448 (line in Coconut source)
    "unsafeNew",  #449 (line in Coconut source)
    "replicate",  #450 (line in Coconut source)
    "generate",  #451 (line in Coconut source)
    "thaw",  #452 (line in Coconut source)
    "unsafeThaw",  #453 (line in Coconut source)
    "freeze",  #454 (line in Coconut source)
    "unsafeFreeze",  #455 (line in Coconut source)
    "clone",  #456 (line in Coconut source)
    "grow",  #457 (line in Coconut source)
    "length",  #458 (line in Coconut source)
    "null",  #459 (line in Coconut source)
    "slice",  #460 (line in Coconut source)
    "take",  #461 (line in Coconut source)
    "drop",  #462 (line in Coconut source)
    "splitAt",  #463 (line in Coconut source)
    "init",  #464 (line in Coconut source)
    "tail",  #465 (line in Coconut source)
    "read",  #466 (line in Coconut source)
    "readMaybe",  #467 (line in Coconut source)
    "write",  #468 (line in Coconut source)
    "modify",  #469 (line in Coconut source)
    "exchange",  #470 (line in Coconut source)
    "swap",  #471 (line in Coconut source)
    "set",  #472 (line in Coconut source)
    "copy",  #473 (line in Coconut source)
    "move",  #474 (line in Coconut source)
    "nextPermutation",  #475 (line in Coconut source)
    "mapM_",  #476 (line in Coconut source)
    "imapM_",  #477 (line in Coconut source)
    "foldl",  #478 (line in Coconut source)
    "foldl_",  #479 (line in Coconut source)
    "ifoldl",  #480 (line in Coconut source)
    "ifoldl_",  #481 (line in Coconut source)
    "IOVector",  #482 (line in Coconut source)
    "STVector",  #483 (line in Coconut source)
    "unsafeSlice",  #484 (line in Coconut source)
    "unsafeInit",  #485 (line in Coconut source)
    "unsafeTail",  #486 (line in Coconut source)
    "unsafeTake",  #487 (line in Coconut source)
    "unsafeDrop",  #488 (line in Coconut source)
    "overlaps",  #489 (line in Coconut source)
    "replicateM",  #490 (line in Coconut source)
    "generateM",  #491 (line in Coconut source)
    "unsafeGrow",  #492 (line in Coconut source)
    "clear",  #493 (line in Coconut source)
    "modifyM",  #494 (line in Coconut source)
    "unsafeRead",  #495 (line in Coconut source)
    "unsafeWrite",  #496 (line in Coconut source)
    "unsafeModify",  #497 (line in Coconut source)
    "unsafeModifyM",  #498 (line in Coconut source)
    "unsafeSwap",  #499 (line in Coconut source)
    "unsafeExchange",  #500 (line in Coconut source)
    "unsafeCopy",  #501 (line in Coconut source)
    "unsafeMove",  #502 (line in Coconut source)
    "forM_",  #503 (line in Coconut source)
    "iforM_",  #504 (line in Coconut source)
    "foldM",  #505 (line in Coconut source)
    "foldM_",  #506 (line in Coconut source)
    "foldr",  #507 (line in Coconut source)
    "foldr_",  #508 (line in Coconut source)
    "foldrM",  #509 (line in Coconut source)
    "foldrM_",  #510 (line in Coconut source)
    "ifoldM",  #511 (line in Coconut source)
    "ifoldM_",  #512 (line in Coconut source)
    "ifoldr",  #513 (line in Coconut source)
    "ifoldr_",  #514 (line in Coconut source)
    "ifoldrM",  #515 (line in Coconut source)
    "ifoldrM_",  #516 (line in Coconut source)
    "nextPermutationBy",  #517 (line in Coconut source)
    "prevPermutation",  #518 (line in Coconut source)
    "prevPermutationBy"]  #519 (line in Coconut source)
