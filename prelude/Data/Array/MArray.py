#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc6c6e902

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import asIO  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.foldable import traverse  #15 (line in Coconut source)
from prelude.base.foldable import mapM_  #15 (line in Coconut source)
from prelude.base.foldable import foldrM  #15 (line in Coconut source)
from prelude.base.foldable import foldlM  #15 (line in Coconut source)
from prelude.Data.Array import Array  #16 (line in Coconut source)
from prelude.Data.Array import _unset  #16 (line in Coconut source)
from prelude.Data.Array import _defined  #16 (line in Coconut source)
from prelude.Data.Ix import range_  #17 (line in Coconut source)
from prelude.Data.Ix import rangeSize  #17 (line in Coconut source)
from prelude.Data.Ix import index as ix_index  #17 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #20 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #20 (line in Coconut source)
class MArray(_coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_E_0]):  #20 (line in Coconut source)
    """
    class Monad m => MArray a e m
    data IOArray i e
    data STArray s i e
    -- a mutable array with fixed bounds, holding its elements in
    --  range_(bounds) order; only accessible through IO (or ST) actions
    """  #27 (line in Coconut source)
    __slots__ = ("arrBounds", "_elems")  #28 (line in Coconut source)

    def __init__(self, bounds: (_coconut.typing.Tuple[_coconut_typevar_I_0, _coconut_typevar_I_0]), elems: T.List[_coconut_typevar_E_0]) -> None:  #30 (line in Coconut source)
        self.arrBounds = bounds  # NOQA (mutable arrays are mutable by design)  #31 (line in Coconut source)
        self._elems = elems  # NOQA (mutable arrays are mutable by design)  #32 (line in Coconut source)


    def __repr__(self) -> str:  #34 (line in Coconut source)
        return f"<MArray {self.arrBounds!r}>"  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #34 (line in Coconut source)

def _store(arr: MArray, i: T.Any, x: T.Any) -> tuple:  #37 (line in Coconut source)
    arr._elems[ix_index(arr.arrBounds, i)] = x  # NOQA (mutable arrays are mutable by design)  #38 (line in Coconut source)
    return ()  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_store)  #37 (line in Coconut source)


def _store_from(arr: MArray, xs: _coconut.typing.Sequence[T.Any]) -> int:  #42 (line in Coconut source)
    """Overwrites the start of arr with xs, and returns how many elements that is."""  #43 (line in Coconut source)
    if len(xs) > len(arr._elems):  #44 (line in Coconut source)
        raise IndexError("the array is too small to hold that many elements")  #45 (line in Coconut source)
    arr._elems[:len(xs)] = xs  # NOQA (mutable arrays are mutable by design)  #46 (line in Coconut source)
    return len(xs)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_store_from)  #42 (line in Coconut source)


_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def newArray(bnds: (_coconut.typing.Tuple[_coconut_typevar_I_1, _coconut_typevar_I_1]), x: _coconut_typevar_E_1) -> IO[MArray[_coconut_typevar_I_1, _coconut_typevar_E_1]]:  #50 (line in Coconut source)
    """
    newArray :: (MArray a e m, Ix i) => (i, i) -> e -> m (a i e)
    -- an array with every element x
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MArray(bnds, [x,] * rangeSize(bnds)))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newArray)  #50 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def newArray_(bnds: (_coconut.typing.Tuple[_coconut_typevar_I_2, _coconut_typevar_I_2])) -> IO[MArray[_coconut_typevar_I_2, T.Any]]:  #58 (line in Coconut source)
    """
    newArray_ :: (MArray a e m, Ix i) => (i, i) -> m (a i e)
    -- an array whose elements are undefined until written
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(newArray)(bnds, _unset)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newArray_)  #58 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #70 (line in Coconut source)
def newListArray(bnds: (_coconut.typing.Tuple[_coconut_typevar_I_3, _coconut_typevar_I_3]), xs: _coconut.typing.Iterable[_coconut_typevar_E_2]) -> IO[MArray[_coconut_typevar_I_3, _coconut_typevar_E_2]]:  #66 (line in Coconut source)
    """
    newListArray :: (MArray a e m, Ix i) => (i, i) -> [e] -> m (a i e)
    -- fills the array in index order; a short list leaves the rest undefined
    """  #70 (line in Coconut source)
    _coconut_where_size_0 = rangeSize(bnds)  #72 (line in Coconut source)
    _coconut_where_items_0 = (list)(_coconut_iter_getitem(xs, _coconut.slice(None, _coconut_where_size_0)))  #73 (line in Coconut source)


    return _coconut_tail_call_of(IO)(lambda: MArray(bnds, _coconut_where_items_0 + [_unset,] * (_coconut_where_size_0 - len(_coconut_where_items_0))))  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newListArray)  #66 (line in Coconut source)


_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #76 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #76 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def newGenArray(bnds: (_coconut.typing.Tuple[_coconut_typevar_I_4, _coconut_typevar_I_4]), func: _coconut.typing.Callable[[_coconut_typevar_I_4], IO[_coconut_typevar_E_3]]) -> IO[MArray[_coconut_typevar_I_4, _coconut_typevar_E_3]]:  #76 (line in Coconut source)
    """
    newGenArray :: (MArray a e m, Ix i) => (i, i) -> (i -> m e) -> m (a i e)
    -- each element is the result of running func on its index, in order
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(asIO(traverse(func, range_(bnds))).__fmap__)(lambda xs: MArray(bnds, list(xs)))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newGenArray)  #76 (line in Coconut source)


_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def readArray(arr: MArray[_coconut_typevar_I_5, _coconut_typevar_E_4], i: _coconut_typevar_I_5) -> IO[_coconut_typevar_E_4]:  #84 (line in Coconut source)
    """
    readArray :: (MArray a e m, Ix i) => a i e -> i -> m e
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _defined(arr._elems[ix_index(arr.arrBounds, i)]))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readArray)  #84 (line in Coconut source)


_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def writeArray(arr: MArray[_coconut_typevar_I_6, _coconut_typevar_E_5], i: _coconut_typevar_I_6, x: _coconut_typevar_E_5) -> IO[Unit]:  #91 (line in Coconut source)
    """
    writeArray :: (MArray a e m, Ix i) => a i e -> i -> e -> m ()
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _store(arr, i, x))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeArray)  #91 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def modifyArray(arr: MArray[_coconut_typevar_I_7, _coconut_typevar_E_6], i: _coconut_typevar_I_7, func: _coconut.typing.Callable[[_coconut_typevar_E_6], _coconut_typevar_E_6]) -> IO[Unit]:  #98 (line in Coconut source)
    """
    modifyArray :: (MArray a e m, Ix i) => a i e -> i -> (e -> e) -> m ()
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(readArray(arr, i).__bind__)(lambda x: writeArray(arr, i, func(x)))  #102 (line in Coconut source)


#: modifyArray' (evaluation is already strict)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyArray)  #98 (line in Coconut source)


modifyArray_ = modifyArray  #106 (line in Coconut source)


_coconut_typevar_I_8 = _coconut.typing.TypeVar("_coconut_typevar_I_8", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def getBounds(arr: MArray[_coconut_typevar_I_8, T.Any]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_I_8, _coconut_typevar_I_8])]:  #109 (line in Coconut source)
    """
    getBounds :: (MArray a e m, Ix i) => a i e -> m (i, i)
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: arr.arrBounds)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBounds)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def getNumElements(arr: MArray[T.Any, T.Any]) -> IO[int]:  #116 (line in Coconut source)
    """
    getNumElements :: (MArray a e m, Ix i) => a i e -> m Int
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: len(arr._elems))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getNumElements)  #116 (line in Coconut source)


_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def getElems(arr: MArray[T.Any, _coconut_typevar_E_7]) -> IO[T.List[_coconut_typevar_E_7]]:  #123 (line in Coconut source)
    """
    getElems :: (MArray a e m, Ix i) => a i e -> m [e]
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (list)((map)(_defined, arr._elems)))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getElems)  #123 (line in Coconut source)


_coconut_typevar_I_9 = _coconut.typing.TypeVar("_coconut_typevar_I_9", infer_variance=True)  #130 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #133 (line in Coconut source)
def getAssocs(arr: MArray[_coconut_typevar_I_9, _coconut_typevar_E_8]) -> IO[T.List[(_coconut.typing.Tuple[_coconut_typevar_I_9, _coconut_typevar_E_8])]]:  #130 (line in Coconut source)
    """
    getAssocs :: (MArray a e m, Ix i) => a i e -> m [(i, e)]
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (list)(zip(range_(arr.arrBounds), (map)(_defined, arr._elems))))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAssocs)  #130 (line in Coconut source)


_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def freeze(arr: MArray[T.Any, _coconut_typevar_E_9]) -> IO[Array[_coconut_typevar_E_9]]:  #137 (line in Coconut source)
    """
    freeze :: (Ix i, MArray a e m, IArray b e) => a i e -> m (b i e)
    -- an immutable copy
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Array(arr.arrBounds, tuple(arr._elems)))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeze)  #137 (line in Coconut source)


_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def thaw(arr: Array[_coconut_typevar_E_10]) -> IO[MArray[T.Any, _coconut_typevar_E_10]]:  #145 (line in Coconut source)
    """
    thaw :: (Ix i, IArray a e, MArray b e m) => a i e -> m (b i e)
    -- a mutable copy
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: MArray(arr.arrBounds, list(arr.arrElems)))  #150 (line in Coconut source)


#: unsafeFreeze and unsafeThaw copy too, which is always safe
if not TYPE_CHECKING: _coconut_lazy_annotate_def(thaw)  #145 (line in Coconut source)


unsafeFreeze = freeze  #154 (line in Coconut source)
unsafeThaw = thaw  #155 (line in Coconut source)


_coconut_typevar_I_10 = _coconut.typing.TypeVar("_coconut_typevar_I_10", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def mapArray(func: _coconut.typing.Callable[[_coconut_typevar_E_11], _coconut_typevar_F_0], arr: MArray[_coconut_typevar_I_10, _coconut_typevar_E_11]) -> IO[MArray[_coconut_typevar_I_10, _coconut_typevar_F_0]]:  #158 (line in Coconut source)
    """
    mapArray :: (MArray a e' m, MArray a e m, Ix i) => (e' -> e) -> a i e' -> m (a i e)
    -- a new array of func applied to each element
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #163 (line in Coconut source)
        lambda: MArray(  #164 (line in Coconut source)
            arr.arrBounds,  #165 (line in Coconut source)
            [T.cast(T.Any, x) if x is _unset else func(x) for x in arr._elems]))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapArray)  #158 (line in Coconut source)


_coconut_typevar_I_11 = _coconut.typing.TypeVar("_coconut_typevar_I_11", infer_variance=True)  #171 (line in Coconut source)
_coconut_typevar_J_0 = _coconut.typing.TypeVar("_coconut_typevar_J_0", infer_variance=True)  #171 (line in Coconut source)
_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def mapIndices(  #171 (line in Coconut source)
    bnds: (_coconut.typing.Tuple[_coconut_typevar_I_11, _coconut_typevar_I_11]),  #172 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_I_11], _coconut_typevar_J_0],  #173 (line in Coconut source)
    arr: MArray[_coconut_typevar_J_0, _coconut_typevar_E_12]  #174 (line in Coconut source)
    ) -> IO[MArray[_coconut_typevar_I_11, _coconut_typevar_E_12]]:  #175 (line in Coconut source)
    """
    mapIndices :: (MArray a e m, Ix i, Ix j) => (i, i) -> (i -> j) -> a j e -> m (a i e)
    -- a new array with bounds bnds, whose element at i is arr's at func(i)
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #180 (line in Coconut source)
        lambda: MArray(  #181 (line in Coconut source)
            bnds, [arr._elems[ix_index(arr.arrBounds, func(i))] for i in range_(bnds)]))  #182 (line in Coconut source)


# Folds over an array's elements, all of which read the whole array first:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapIndices)  #171 (line in Coconut source)


_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #190 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #190 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def foldlMArray_(func: _coconut.typing.Callable[[_coconut_typevar_B_0, _coconut_typevar_E_13], _coconut_typevar_B_0], z: _coconut_typevar_B_0, arr: MArray[T.Any, _coconut_typevar_E_13]) -> IO[_coconut_typevar_B_0]:  #190 (line in Coconut source)
    """
    foldlMArray' :: (MArray a e m, Ix i) => (b -> e -> b) -> b -> a i e -> m b
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(getElems(arr).__fmap__)(lambda xs: reduce(func, xs, z))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlMArray_)  #190 (line in Coconut source)


_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #197 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def foldrMArray_(func: _coconut.typing.Callable[[_coconut_typevar_E_14, _coconut_typevar_B_1], _coconut_typevar_B_1], z: _coconut_typevar_B_1, arr: MArray[T.Any, _coconut_typevar_E_14]) -> IO[_coconut_typevar_B_1]:  #197 (line in Coconut source)
    """
    foldrMArray' :: (MArray a e m, Ix i) => (e -> b -> b) -> b -> a i e -> m b
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(getElems(arr).__fmap__)(lambda xs: reduce(lambda acc, x: func(x, acc), reversed(xs), z))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrMArray_)  #197 (line in Coconut source)


_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def mapMArrayM_(func: _coconut.typing.Callable[[_coconut_typevar_E_15], IO[T.Any]], arr: MArray[T.Any, _coconut_typevar_E_15]) -> IO[Unit]:  #204 (line in Coconut source)
    """
    mapMArrayM_ :: (MArray a e m, Ix i) => (e -> m b) -> a i e -> m ()
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(getElems(arr).__bind__)(lambda xs: asIO(mapM_(func, xs)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMArrayM_)  #204 (line in Coconut source)


_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def forMArrayM_(arr: MArray[T.Any, _coconut_typevar_E_16], func: _coconut.typing.Callable[[_coconut_typevar_E_16], IO[T.Any]]) -> IO[Unit]:  #211 (line in Coconut source)
    """
    forMArrayM_ :: (MArray a e m, Ix i) => a i e -> (e -> m b) -> m ()
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(mapMArrayM_)(func, arr)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forMArrayM_)  #211 (line in Coconut source)


_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def foldlMArrayM_(func: _coconut.typing.Callable[[_coconut_typevar_B_2, _coconut_typevar_E_17], IO[_coconut_typevar_B_2]], z: _coconut_typevar_B_2, arr: MArray[T.Any, _coconut_typevar_E_17]) -> IO[_coconut_typevar_B_2]:  #218 (line in Coconut source)
    """
    foldlMArrayM' :: (MArray a e m, Ix i) => (b -> e -> m b) -> b -> a i e -> m b
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(getElems(arr).__bind__)(lambda xs: asIO(foldlM(func, z, xs)))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlMArrayM_)  #218 (line in Coconut source)


_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #225 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #225 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def foldrMArrayM_(func: _coconut.typing.Callable[[_coconut_typevar_E_18, _coconut_typevar_B_3], IO[_coconut_typevar_B_3]], z: _coconut_typevar_B_3, arr: MArray[T.Any, _coconut_typevar_E_18]) -> IO[_coconut_typevar_B_3]:  #225 (line in Coconut source)
    """
    foldrMArrayM' :: (MArray a e m, Ix i) => (e -> b -> m b) -> b -> a i e -> m b
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(getElems(arr).__bind__)(lambda xs: asIO(foldrM(func, z, xs)))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrMArrayM_)  #225 (line in Coconut source)


__all__ = [  #232 (line in Coconut source)
    "MArray",  #233 (line in Coconut source)
    "newArray",  #234 (line in Coconut source)
    "newArray_",  #235 (line in Coconut source)
    "newListArray",  #236 (line in Coconut source)
    "newGenArray",  #237 (line in Coconut source)
    "readArray",  #238 (line in Coconut source)
    "writeArray",  #239 (line in Coconut source)
    "modifyArray",  #240 (line in Coconut source)
    "modifyArray_",  #241 (line in Coconut source)
    "getBounds",  #242 (line in Coconut source)
    "getNumElements",  #243 (line in Coconut source)
    "getElems",  #244 (line in Coconut source)
    "getAssocs",  #245 (line in Coconut source)
    "freeze",  #246 (line in Coconut source)
    "thaw",  #247 (line in Coconut source)
    "unsafeFreeze",  #248 (line in Coconut source)
    "unsafeThaw",  #249 (line in Coconut source)
    "mapArray",  #250 (line in Coconut source)
    "mapIndices",  #251 (line in Coconut source)
    "foldlMArray_",  #252 (line in Coconut source)
    "foldrMArray_",  #253 (line in Coconut source)
    "mapMArrayM_",  #254 (line in Coconut source)
    "forMArrayM_",  #255 (line in Coconut source)
    "foldlMArrayM_",  #256 (line in Coconut source)
    "foldrMArrayM_"]  #257 (line in Coconut source)
