#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb4bc8b06

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/RIO/Deque.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
RIO.Deque: double-ended queues that change, on Python's own.

    dq = await newDeque
    await pushBackDeque(dq, 1)
    await pushFrontDeque(dq, 0)
    await popFrontDeque(dq)    # Just 0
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)
from collections import deque as _deque  #11 (line in Coconut source)

from prelude.base.classes import liftIO  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Monad import foldM  #16 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import lifted  #17 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #20 (line in Coconut source)
class Deque(_coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
    """
    newtype Deque v s a
    -- (there's just one kind, whatever it holds: UDeque, SDeque, and BDeque)
    """  #24 (line in Coconut source)

    def __init__(self) -> None:  #26 (line in Coconut source)
        self._items: T.Deque[_coconut_typevar_A_0] = _deque()  # NOQA (it's mutable)  #27 (line in Coconut source)


    def __repr__(self) -> str:  #29 (line in Coconut source)
        return "<Deque>"  #29 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)

UDeque = Deque  #32 (line in Coconut source)
SDeque = Deque  #33 (line in Coconut source)
BDeque = Deque  #34 (line in Coconut source)

asUDeque = ident  #36 (line in Coconut source)
asSDeque = ident  #37 (line in Coconut source)
asBDeque = ident  #38 (line in Coconut source)

#: newDeque :: (MVector v a, PrimMonad m) => m (Deque v (PrimState m) a)
newDeque: T.Any = liftIO(IO(Deque))  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


@lifted  #44 (line in Coconut source)
@_coconut_tco  #45 (line in Coconut source)
def getDequeSize(dq: Deque[T.Any]) -> IO[int]:  #45 (line in Coconut source)
    """
    getDequeSize :: PrimMonad m => Deque v (PrimState m) a -> m Int
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: len(dq._items))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getDequeSize)  #44 (line in Coconut source)


def _popped(pop: _coconut.typing.Callable[[], T.Any]) -> Maybe[T.Any]:  #52 (line in Coconut source)
    try:  #53 (line in Coconut source)
        return Just(pop())  #54 (line in Coconut source)
    except IndexError:  #55 (line in Coconut source)
        return nothing  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_popped)  #52 (line in Coconut source)


@lifted  #59 (line in Coconut source)
@_coconut_tco  #60 (line in Coconut source)
def popFrontDeque(dq: Deque[T.Any]) -> IO[Maybe[T.Any]]:  #60 (line in Coconut source)
    """
    popFrontDeque :: (MVector v a, PrimMonad m) => Deque v (PrimState m) a -> m (Maybe a)
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _popped(dq._items.popleft))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(popFrontDeque)  #59 (line in Coconut source)


@lifted  #67 (line in Coconut source)
@_coconut_tco  #68 (line in Coconut source)
def popBackDeque(dq: Deque[T.Any]) -> IO[Maybe[T.Any]]:  #68 (line in Coconut source)
    """
    popBackDeque :: (MVector v a, PrimMonad m) => Deque v (PrimState m) a -> m (Maybe a)
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _popped(dq._items.pop))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(popBackDeque)  #67 (line in Coconut source)


@lifted  #75 (line in Coconut source)
@_coconut_tco  #76 (line in Coconut source)
def pushFrontDeque(dq: Deque[T.Any], x: T.Any) -> IO[Unit]:  #76 (line in Coconut source)
    """
    pushFrontDeque :: (MVector v a, PrimMonad m) => Deque v (PrimState m) a -> a -> m ()
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: dq._items.appendleft(x) or ())  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushFrontDeque)  #75 (line in Coconut source)


@lifted  #83 (line in Coconut source)
@_coconut_tco  #84 (line in Coconut source)
def pushBackDeque(dq: Deque[T.Any], x: T.Any) -> IO[Unit]:  #84 (line in Coconut source)
    """
    pushBackDeque :: (MVector v a, PrimMonad m) => Deque v (PrimState m) a -> a -> m ()
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: dq._items.append(x) or ())  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushBackDeque)  #83 (line in Coconut source)


@lifted  #91 (line in Coconut source)
@_coconut_tco  #92 (line in Coconut source)
def dequeToList(dq: Deque[T.Any]) -> IO[T.List[T.Any]]:  #92 (line in Coconut source)
    """
    dequeToList :: (MVector v a, PrimMonad m) => Deque v (PrimState m) a -> m [a]
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: list(dq._items))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dequeToList)  #91 (line in Coconut source)


@lifted  #99 (line in Coconut source)
@_coconut_tco  #100 (line in Coconut source)
def dequeToVector(dq: Deque[T.Any]) -> IO[T.Tuple[T.Any, ...]]:  #100 (line in Coconut source)
    """
    dequeToVector :: (Vector v' a, MVector v a, PrimMonad m) => Deque v (PrimState m) a -> m (v' a)
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: tuple(dq._items))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dequeToVector)  #99 (line in Coconut source)


freezeDeque = dequeToVector  #107 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def foldlDeque(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, dq: Deque[T.Any]) -> T.Any:  #110 (line in Coconut source)
    """
    foldlDeque :: (MVector v a, PrimMonad m) => (acc -> a -> m acc) -> acc -> Deque v (PrimState m) a -> m acc
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(dequeToList(dq).__bind__)(_coconut_partial(foldM, func, acc))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlDeque)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def foldrDeque(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, dq: Deque[T.Any]) -> T.Any:  #117 (line in Coconut source)
    """
    foldrDeque :: (MVector v a, PrimMonad m) => (a -> acc -> m acc) -> acc -> Deque v (PrimState m) a -> m acc
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(dequeToList(dq).__bind__)(_coconut_base_compose(reversed, (_coconut_partial(foldM, flip(func), acc), 0, False)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrDeque)  #117 (line in Coconut source)


__all__ = [  #124 (line in Coconut source)
    "Deque",  #125 (line in Coconut source)
    "UDeque",  #126 (line in Coconut source)
    "SDeque",  #127 (line in Coconut source)
    "BDeque",  #128 (line in Coconut source)
    "asUDeque",  #129 (line in Coconut source)
    "asSDeque",  #130 (line in Coconut source)
    "asBDeque",  #131 (line in Coconut source)
    "newDeque",  #132 (line in Coconut source)
    "getDequeSize",  #133 (line in Coconut source)
    "popFrontDeque",  #134 (line in Coconut source)
    "popBackDeque",  #135 (line in Coconut source)
    "pushFrontDeque",  #136 (line in Coconut source)
    "pushBackDeque",  #137 (line in Coconut source)
    "dequeToList",  #138 (line in Coconut source)
    "dequeToVector",  #139 (line in Coconut source)
    "freezeDeque",  #140 (line in Coconut source)
    "foldlDeque",  #141 (line in Coconut source)
    "foldrDeque"]  #142 (line in Coconut source)
