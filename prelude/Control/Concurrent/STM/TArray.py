#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1b261118

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Concurrent/STM/TArray.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM.TArray: transactional arrays. A TArray is an
immutable array of TVars, with the functions of Data.Array.MArray, run in
STM instead of IO (so import one module's or the other's).

Two transactions only conflict here if they use the same elements in
Haskell; since all transactions run one at a time here, that makes no
difference to what a program can see.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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

from prelude.base.foldable import traverse  #13 (line in Coconut source)
from prelude.base.foldable import mapM_  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #15 (line in Coconut source)
from prelude.Control.Monad.STM import asSTM  #15 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #15 (line in Coconut source)
from prelude.Data.Array import Array  #24 (line in Coconut source)
from prelude.Data.Array import _unset  #24 (line in Coconut source)
from prelude.Data.Array import _defined  #24 (line in Coconut source)
from prelude.Data.Array import index  #24 (line in Coconut source)
from prelude.Data.Array import listArray  #24 (line in Coconut source)
from prelude.Data.Array import bounds  #24 (line in Coconut source)
from prelude.Data.Array import assocs  #24 (line in Coconut source)
from prelude.Data.Array import elems  #24 (line in Coconut source)
from prelude.Data.Ix import range_  #34 (line in Coconut source)
from prelude.Data.Ix import rangeSize  #34 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_TArray(_coconut.typing.Tuple['Array[TVar[_coconut_typevar_E_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0]):  #37 (line in Coconut source)
        __match_args__ = ('arrVars',)  #37 (line in Coconut source)
        def __new__(cls, arrVars: 'Array[TVar[_coconut_typevar_E_0]]'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def arrVars(self) -> 'Array[TVar[_coconut_typevar_E_0]]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_TArray(_coconut.NamedTuple("TArray", [("arrVars", 'Array[TVar[_coconut_typevar_E_0]]')]), _coconut.typing.Generic[_coconut_typevar_E_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class TArray(_coconut_data_fields_TArray[_coconut_typevar_E_0], _coconut.typing.Generic[_coconut_typevar_E_0]):  #37 (line in Coconut source)
    """
    data TArray i e
    """  #40 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('arrVars',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        arrVars: Array[TVar[_coconut_typevar_E_0]]  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arrVars,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    def __repr__(self) -> str:  #41 (line in Coconut source)
        return f"<TArray {bounds(self.arrVars)!r}>"  #41 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arrVars',))  #41 (line in Coconut source)

_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def newGenArray(bnds: (_coconut.typing.Tuple[T.Any, T.Any]), func: _coconut.typing.Callable[[T.Any], STM[_coconut_typevar_E_1]]) -> STM[TArray[_coconut_typevar_E_1]]:  #44 (line in Coconut source)
    """
    newGenArray :: Ix i => (i, i) -> (i -> STM e) -> STM (TArray i e)
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(asSTM(traverse(lambda i: func(i).__bind__(newTVar), range_(bnds))).__fmap__)(  #48 (line in Coconut source)
        lambda vs: TArray(listArray(bnds, vs)))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newGenArray)  #44 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def newListArray(bnds: (_coconut.typing.Tuple[T.Any, T.Any]), xs: _coconut.typing.Iterable[_coconut_typevar_E_2]) -> STM[TArray[_coconut_typevar_E_2]]:  #53 (line in Coconut source)
    """
    newListArray :: Ix i => (i, i) -> [e] -> STM (TArray i e)
    """  #56 (line in Coconut source)
    _coconut_where_size_0 = rangeSize(bnds)  #58 (line in Coconut source)
    _coconut_where_given_0 = (list)(_coconut_iter_getitem(xs, _coconut.slice(None, _coconut_where_size_0)))  #59 (line in Coconut source)
    _coconut_where_elems__0: T.List[T.Any] = _coconut_where_given_0 + [_unset,] * (_coconut_where_size_0 - len(_coconut_where_given_0))  #60 (line in Coconut source)


    return _coconut_tail_call_of(asSTM(traverse(newTVar, _coconut_where_elems__0)).__fmap__)(lambda vs: TArray(listArray(bnds, vs)))  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newListArray)  #53 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def newArray(bnds: (_coconut.typing.Tuple[T.Any, T.Any]), x: _coconut_typevar_E_3) -> STM[TArray[_coconut_typevar_E_3]]:  #63 (line in Coconut source)
    """
    newArray :: Ix i => (i, i) -> e -> STM (TArray i e)
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(newListArray)(bnds, [x,] * rangeSize(bnds))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newArray)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def newArray_(bnds: (_coconut.typing.Tuple[T.Any, T.Any])) -> STM[TArray[T.Any]]:  #70 (line in Coconut source)
    """
    newArray_ :: Ix i => (i, i) -> STM (TArray i e)
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(newListArray)(bnds, [])  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newArray_)  #70 (line in Coconut source)


_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def readArray(arr: TArray[_coconut_typevar_E_4], i: T.Any) -> STM[_coconut_typevar_E_4]:  #77 (line in Coconut source)
    """
    readArray :: Ix i => TArray i e -> i -> STM e
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(readTVar(index(arr.arrVars, i)).__fmap__)(_defined)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readArray)  #77 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def writeArray(arr: TArray[_coconut_typevar_E_5], i: T.Any, x: _coconut_typevar_E_5) -> STM[Unit]:  #84 (line in Coconut source)
    """
    writeArray :: Ix i => TArray i e -> i -> e -> STM ()
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(writeTVar)(index(arr.arrVars, i), x)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeArray)  #84 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def modifyArray(arr: TArray[_coconut_typevar_E_6], i: T.Any, func: _coconut.typing.Callable[[_coconut_typevar_E_6], _coconut_typevar_E_6]) -> STM[Unit]:  #91 (line in Coconut source)
    """
    modifyArray :: Ix i => TArray i e -> i -> (e -> e) -> STM ()
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(modifyTVar)(index(arr.arrVars, i), _coconut_base_compose(_defined, (func, 0, False)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyArray)  #91 (line in Coconut source)


modifyArray_ = modifyArray  # modifyArray' (evaluation is already strict)  #98 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def getBounds(arr: TArray[T.Any]) -> STM[(_coconut.typing.Tuple[T.Any, T.Any])]:  #101 (line in Coconut source)
    """
    getBounds :: Ix i => TArray i e -> STM (i, i)
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(STM.__pure__)(bounds(arr.arrVars))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getBounds)  #101 (line in Coconut source)


_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def getElems(arr: TArray[_coconut_typevar_E_7]) -> STM[T.List[_coconut_typevar_E_7]]:  #108 (line in Coconut source)
    """
    getElems :: Ix i => TArray i e -> STM [e]
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(asSTM)(traverse(lambda var: readTVar(var).__fmap__(_defined), elems(arr.arrVars)))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getElems)  #108 (line in Coconut source)


_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def getAssocs(arr: TArray[_coconut_typevar_E_8]) -> STM[T.List[(_coconut.typing.Tuple[T.Any, _coconut_typevar_E_8])]]:  #115 (line in Coconut source)
    """
    getAssocs :: Ix i => TArray i e -> STM [(i, e)]
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(getElems(arr).__fmap__)(lambda xs: (list)(zip([i for i, _ in assocs(arr.arrVars)], xs)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAssocs)  #115 (line in Coconut source)


_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def freeze(arr: TArray[_coconut_typevar_E_9]) -> STM[Array[_coconut_typevar_E_9]]:  #122 (line in Coconut source)
    """
    freeze :: Ix i => TArray i e -> STM (Array i e)
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(asSTM(traverse(readTVar, elems(arr.arrVars))).__fmap__)(  #126 (line in Coconut source)
        lambda xs: listArray(bounds(arr.arrVars), xs))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freeze)  #122 (line in Coconut source)


_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def thaw(arr: Array[_coconut_typevar_E_10]) -> STM[TArray[_coconut_typevar_E_10]]:  #131 (line in Coconut source)
    """
    thaw :: Ix i => Array i e -> STM (TArray i e)
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(newListArray)(arr.arrBounds, arr.arrElems)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thaw)  #131 (line in Coconut source)


_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def mapMArrayM_(func: _coconut.typing.Callable[[_coconut_typevar_E_11], STM[T.Any]], arr: TArray[_coconut_typevar_E_11]) -> STM[Unit]:  #138 (line in Coconut source)
    """
    mapMArrayM_ :: Ix i => (e -> STM b) -> TArray i e -> STM ()
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(getElems(arr).__bind__)(lambda xs: asSTM(mapM_(func, xs)))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMArrayM_)  #138 (line in Coconut source)


__all__ = [  #145 (line in Coconut source)
    "TArray",  #146 (line in Coconut source)
    "newArray",  #147 (line in Coconut source)
    "newArray_",  #148 (line in Coconut source)
    "newListArray",  #149 (line in Coconut source)
    "newGenArray",  #150 (line in Coconut source)
    "readArray",  #151 (line in Coconut source)
    "writeArray",  #152 (line in Coconut source)
    "modifyArray",  #153 (line in Coconut source)
    "modifyArray_",  #154 (line in Coconut source)
    "getBounds",  #155 (line in Coconut source)
    "getElems",  #156 (line in Coconut source)
    "getAssocs",  #157 (line in Coconut source)
    "freeze",  #158 (line in Coconut source)
    "thaw",  #159 (line in Coconut source)
    "mapMArrayM_"]  #160 (line in Coconut source)
