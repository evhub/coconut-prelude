#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaa91e9f4

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../../prelude-source/Data/Array/MArray.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Array.MArray: mutable arrays, read and written in IO or ST.

An MArray is the one mutable array type here: IOArray, IOUArray (in
Data.Array.IO), STArray, and STUArray (in Data.Array.ST) are all
MArray, since Python has no unboxed arrays. freeze and thaw copy to and
from an immutable Data.Array.Array. Elements that newArray_ leaves unset
raise ErrorCall when read.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import asIO  #13 (line in Coconut source)
from prelude.base.foldable import traverse  #14 (line in Coconut source)
from prelude.Data.Array import Array  #15 (line in Coconut source)
from prelude.Data.Array import _unset  #15 (line in Coconut source)
from prelude.Data.Array import _defined  #15 (line in Coconut source)
from prelude.Data.Ix import range_  #16 (line in Coconut source)
from prelude.Data.Ix import rangeSize  #16 (line in Coconut source)
from prelude.Data.Ix import index as ix_index  #16 (line in Coconut source)


class MArray():  #19 (line in Coconut source)
    """
    class Monad m => MArray a e m
    data IOArray i e
    data STArray s i e
    -- a mutable array with fixed bounds, holding its elements in
    --  range_(bounds) order; only accessible through IO (or ST) actions
    """  #26 (line in Coconut source)
    __slots__ = ("arrBounds", "_elems")  #27 (line in Coconut source)

    def __init__(self, bounds: (_coconut.typing.Tuple[T.Any, T.Any]), elems: T.List[T.Any]) -> None:  #29 (line in Coconut source)
        self.arrBounds = bounds  # NOQA (mutable arrays are mutable by design)  #30 (line in Coconut source)
        self._elems = elems  # NOQA (mutable arrays are mutable by design)  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __repr__(self) -> str:  #33 (line in Coconut source)
        return _coconut_tail_call("<MArray {_coconut_format_0!r}>".format, _coconut_format_0=(self.arrBounds))  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #33 (line in Coconut source)

def _store(arr: MArray, i: T.Any, x: T.Any) -> tuple:  #36 (line in Coconut source)
    arr._elems[ix_index(arr.arrBounds, i)] = x  # NOQA (mutable arrays are mutable by design)  #37 (line in Coconut source)
    return ()  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_store)  #36 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def newArray(bnds: (_coconut.typing.Tuple[T.Any, T.Any]), x: T.Any) -> IO:  #41 (line in Coconut source)
    """
    newArray :: (MArray a e m, Ix i) => (i, i) -> e -> m (a i e)
    -- an array with every element x
    """  #45 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: MArray(bnds, [x,] * rangeSize(bnds)))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newArray)  #41 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def newArray_(bnds: (_coconut.typing.Tuple[T.Any, T.Any])) -> IO:  #49 (line in Coconut source)
    """
    newArray_ :: (MArray a e m, Ix i) => (i, i) -> m (a i e)
    -- an array whose elements are undefined until written
    """  #53 (line in Coconut source)
    return _coconut_tail_call(newArray, bnds, _unset)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newArray_)  #49 (line in Coconut source)


def newListArray(bnds: (_coconut.typing.Tuple[T.Any, T.Any]), xs: _coconut.typing.Iterable[T.Any]) -> IO:  #57 (line in Coconut source)
    """
    newListArray :: (MArray a e m, Ix i) => (i, i) -> [e] -> m (a i e)
    -- fills the array in index order; a short list leaves the rest undefined
    """  #61 (line in Coconut source)
    _coconut_where_size_0 = rangeSize(bnds)  #63 (line in Coconut source)
    _coconut_where_items_0 = (list)(_coconut_iter_getitem(xs, _coconut.slice(None, _coconut_where_size_0)))  #64 (line in Coconut source)


    return IO(lambda: MArray(bnds, _coconut_where_items_0 + [_unset,] * (_coconut_where_size_0 - len(_coconut_where_items_0))))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newListArray)  #57 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def newGenArray(bnds: (_coconut.typing.Tuple[T.Any, T.Any]), func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #67 (line in Coconut source)
    """
    newGenArray :: (MArray a e m, Ix i) => (i, i) -> (i -> m e) -> m (a i e)
    -- each element is the result of running func on its index, in order
    """  #71 (line in Coconut source)
    return _coconut_tail_call(asIO(traverse(func, range_(bnds))).__fmap__, lambda xs: MArray(bnds, list(xs)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newGenArray)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def readArray(arr: MArray, i: T.Any) -> IO:  #75 (line in Coconut source)
    """
    readArray :: (MArray a e m, Ix i) => a i e -> i -> m e
    """  #78 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _defined(arr._elems[ix_index(arr.arrBounds, i)]))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readArray)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def writeArray(arr: MArray, i: T.Any, x: T.Any) -> IO:  #82 (line in Coconut source)
    """
    writeArray :: (MArray a e m, Ix i) => a i e -> i -> e -> m ()
    """  #85 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _store(arr, i, x))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeArray)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def modifyArray(arr: MArray, i: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #89 (line in Coconut source)
    """
    modifyArray :: (MArray a e m, Ix i) => a i e -> i -> (e -> e) -> m ()
    """  #92 (line in Coconut source)
    return _coconut_tail_call(readArray(arr, i).__bind__, lambda x: writeArray(arr, i, func(x)))  #93 (line in Coconut source)


#: modifyArray' (evaluation is already strict)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyArray)  #89 (line in Coconut source)


modifyArray_ = modifyArray  #97 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def getBounds(arr: MArray) -> IO:  #100 (line in Coconut source)
    """
    getBounds :: (MArray a e m, Ix i) => a i e -> m (i, i)
    """  #103 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: arr.arrBounds)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBounds)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def getNumElements(arr: MArray) -> IO:  #107 (line in Coconut source)
    """
    getNumElements :: (MArray a e m, Ix i) => a i e -> m Int
    """  #110 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: len(arr._elems))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getNumElements)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def getElems(arr: MArray) -> IO:  #114 (line in Coconut source)
    """
    getElems :: (MArray a e m, Ix i) => a i e -> m [e]
    """  #117 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: (list)((map)(_defined, arr._elems)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getElems)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def getAssocs(arr: MArray) -> IO:  #121 (line in Coconut source)
    """
    getAssocs :: (MArray a e m, Ix i) => a i e -> m [(i, e)]
    """  #124 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: (list)(zip(range_(arr.arrBounds), (map)(_defined, arr._elems))))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAssocs)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def freeze(arr: MArray) -> IO:  #128 (line in Coconut source)
    """
    freeze :: (Ix i, MArray a e m, IArray b e) => a i e -> m (b i e)
    -- an immutable copy
    """  #132 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: Array(arr.arrBounds, tuple(arr._elems)))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeze)  #128 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def thaw(arr: Array) -> IO:  #136 (line in Coconut source)
    """
    thaw :: (Ix i, IArray a e, MArray b e m) => a i e -> m (b i e)
    -- a mutable copy
    """  #140 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: MArray(arr.arrBounds, list(arr.arrElems)))  #141 (line in Coconut source)


#: unsafeFreeze and unsafeThaw copy too, which is always safe
if not TYPE_CHECKING: _coconut_lazy_annotate_def(thaw)  #136 (line in Coconut source)


unsafeFreeze = freeze  #145 (line in Coconut source)
unsafeThaw = thaw  #146 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def mapArray(func: _coconut.typing.Callable[[T.Any], T.Any], arr: MArray) -> IO:  #149 (line in Coconut source)
    """
    mapArray :: (MArray a e' m, MArray a e m, Ix i) => (e' -> e) -> a i e' -> m (a i e)
    -- a new array of func applied to each element
    """  #153 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: MArray(arr.arrBounds, [x if x is _unset else func(x) for x in arr._elems]))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapArray)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def mapIndices(bnds: (_coconut.typing.Tuple[T.Any, T.Any]), func: _coconut.typing.Callable[[T.Any], T.Any], arr: MArray) -> IO:  #157 (line in Coconut source)
    """
    mapIndices :: (MArray a e m, Ix i, Ix j) => (i, i) -> (i -> j) -> a j e -> m (a i e)
    -- a new array with bounds bnds, whose element at i is arr's at func(i)
    """  #161 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: MArray(bnds, [arr._elems[ix_index(arr.arrBounds, func(i))] for i in range_(bnds)]))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapIndices)  #157 (line in Coconut source)


__all__ = ["MArray", "newArray", "newArray_", "newListArray", "newGenArray", "readArray", "writeArray", "modifyArray", "modifyArray_", "getBounds", "getNumElements", "getElems", "getAssocs", "freeze", "thaw", "unsafeFreeze", "unsafeThaw", "mapArray", "mapIndices"]  #165 (line in Coconut source)
