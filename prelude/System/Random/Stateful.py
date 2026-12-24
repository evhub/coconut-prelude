#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x18d5bccc

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/System/Random/Stateful.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Random.Stateful: random numbers from generators that live in a monad
(the random package).

A mutable generator holds a pure one: an IOGenM, AtomicGenM, or STGenM in
an IORef, a TGenM in a TVar, and a StateGenM is the state of a State monad.
Every action here works with any of them, and gives an action in its monad:

    @do
    async def roll(gen):
        dice = await uniformListRM(2, (1, 6), gen)
        coin = await uniformM(bool, gen)
        return pure((sum(dice), coin))

    runStateGen_(mkStdGen(42), roll)             # in State
    newIOGenM(mkStdGen(42)) `bind` roll          # in IO
    globalStdGen |> roll |> unIO

As in System.Random, uniformM takes the type to generate. A type of
generator supports all of this by defining __modifyGen__(func), an action
that applies func, which returns (value, next generator), to the pure
generator it holds, and __thaw__(pure generator), an action that makes
another one like it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #26 (line in Coconut source)

from prelude.base.instances import method  #28 (line in Coconut source)
from prelude.base.classes import bind  #29 (line in Coconut source)
from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.Control.Monad.State import State  #31 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #31 (line in Coconut source)
from prelude.Control.Monad.State import runState  #31 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #31 (line in Coconut source)
from prelude.Control.Monad.State.Class import state  #32 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #33 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #33 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #33 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #33 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #33 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #33 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #34 (line in Coconut source)
from prelude.Data.IORef import IORef  #35 (line in Coconut source)
from prelude.Data.IORef import newIORef  #35 (line in Coconut source)
from prelude.Data.IORef import readIORef  #35 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #35 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #35 (line in Coconut source)
from prelude.Data.Tuple import swap  #36 (line in Coconut source)
from prelude.Data.STRef import STRef  #37 (line in Coconut source)
import prelude.System.Random as _Random  #38 (line in Coconut source)
from prelude.System.Random import *  # NOQA  #39 (line in Coconut source)
from prelude.System.Random import Seed  #40 (line in Coconut source)
from prelude.System.Random import toSeed  #40 (line in Coconut source)
from prelude.System.Random import fromSeed  #40 (line in Coconut source)
from prelude.System.Random import split  #40 (line in Coconut source)
from prelude.System.Random import randomR  #40 (line in Coconut source)
from prelude.System.Random import random  #40 (line in Coconut source)
from prelude.System.Random import genWord8  #40 (line in Coconut source)
from prelude.System.Random import genWord16  #40 (line in Coconut source)
from prelude.System.Random import genWord32  #40 (line in Coconut source)
from prelude.System.Random import genWord64  #40 (line in Coconut source)
from prelude.System.Random import genWord64R  #40 (line in Coconut source)
from prelude.System.Random import uniformList  #40 (line in Coconut source)
from prelude.System.Random import uniformListR  #40 (line in Coconut source)
from prelude.System.Random import uniformShuffleList  #40 (line in Coconut source)
from prelude.System.Random import uniformByteString  #40 (line in Coconut source)
from prelude.System.Random import _theStdGen  #40 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def _step(write: _coconut.typing.Callable[[T.Any], T.Any], func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], g: T.Any) -> T.Any:  #60 (line in Coconut source)
    """An action that writes the generator that func gives, and gives func's value."""  #61 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_g2_0 = func(g)  #63 (line in Coconut source)


# The kinds of generators:


    return _coconut_tail_call_of((fmap))(const(_coconut_where_x_0), write(_coconut_where_g2_0))  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #60 (line in Coconut source)


class StatefulGen(T.Protocol):  #69 (line in Coconut source)
    """
    class Monad m => StatefulGen g m
    -- a mutable generator
    """  #73 (line in Coconut source)
    def __modifyGen__(self, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], /) -> T.Any:  #74 (line in Coconut source)
        ...  #74 (line in Coconut source)


    def __thaw__(self, g: T.Any, /) -> T.Any:  #76 (line in Coconut source)
        ...  #76 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #76 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #76 (line in Coconut source)

class StateGenM(_coconut.collections.namedtuple("StateGenM", ())):  #79 (line in Coconut source)
    """
    data StateGenM g = StateGenM
    -- the generator that's the state of a State or StateT
    """  #83 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)

    @_coconut_tco  #84 (line in Coconut source)
    def __modifyGen__(self, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #84 (line in Coconut source)
        return _coconut_tail_call_of(state)(func)  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __thaw__(self, g: T.Any) -> T.Any:  #86 (line in Coconut source)
        return _coconut_tail_call_of(state)(lambda _: (self, g))  #86 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #86 (line in Coconut source)

_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", infer_variance=True)  #89 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #97 (line in Coconut source)
class IOGenM(_coconut.typing.Generic[_coconut_typevar_G_0]):  #89 (line in Coconut source)
    """
    newtype IOGenM g = IOGenM {unIOGenM :: IORef g}
    """  #92 (line in Coconut source)

    def __init__(self, unIOGenM: IORef[_coconut_typevar_G_0]) -> None:  #94 (line in Coconut source)
        self.unIOGenM = unIOGenM  #95 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __modifyGen__(self, func: _coconut.typing.Callable[[_coconut_typevar_G_0], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_G_0])]) -> IO[_coconut_typevar_A_0]:  #97 (line in Coconut source)
        return _coconut_tail_call_of((bind))(readIORef(self.unIOGenM), _coconut_partial(_step, _coconut_partial(writeIORef, self.unIOGenM), func))  #97 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __thaw__(self, g: _coconut_typevar_G_0) -> IO[IOGenM[_coconut_typevar_G_0]]:  #99 (line in Coconut source)
        return _coconut_tail_call_of(newIOGenM)(g)  #99 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #99 (line in Coconut source)

_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #111 (line in Coconut source)
class AtomicGenM(_coconut.typing.Generic[_coconut_typevar_G_1]):  #102 (line in Coconut source)
    """
    newtype AtomicGenM g = AtomicGenM {unAtomicGenM :: IORef g}
    -- safe to use from several threads
    """  #106 (line in Coconut source)

    def __init__(self, unAtomicGenM: IORef[_coconut_typevar_G_1]) -> None:  #108 (line in Coconut source)
        self.unAtomicGenM = unAtomicGenM  #109 (line in Coconut source)


    @_coconut_tco  #111 (line in Coconut source)
    def __modifyGen__(self, func: _coconut.typing.Callable[[_coconut_typevar_G_1], (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_G_1])]) -> IO[_coconut_typevar_A_1]:  #111 (line in Coconut source)
        return _coconut_tail_call_of(atomicModifyIORef)(self.unAtomicGenM, _coconut_base_compose(func, (swap, 0, False)))  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __thaw__(self, g: _coconut_typevar_G_1) -> IO[AtomicGenM[_coconut_typevar_G_1]]:  #113 (line in Coconut source)
        return _coconut_tail_call_of(newAtomicGenM)(g)  #113 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #113 (line in Coconut source)

_coconut_typevar_G_2 = _coconut.typing.TypeVar("_coconut_typevar_G_2", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #124 (line in Coconut source)
class STGenM(_coconut.typing.Generic[_coconut_typevar_G_2]):  #116 (line in Coconut source)
    """
    newtype STGenM g s = STGenM {unSTGenM :: STRef s g}
    """  #119 (line in Coconut source)

    def __init__(self, unSTGenM: STRef[_coconut_typevar_G_2]) -> None:  #121 (line in Coconut source)
        self.unSTGenM = unSTGenM  #122 (line in Coconut source)


    @_coconut_tco  #124 (line in Coconut source)
    def __modifyGen__(self, func: _coconut.typing.Callable[[_coconut_typevar_G_2], (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_G_2])]) -> IO[_coconut_typevar_A_2]:  #124 (line in Coconut source)
        return _coconut_tail_call_of(IOGenM(self.unSTGenM).__modifyGen__)(func)  #124 (line in Coconut source)


    @_coconut_tco  #126 (line in Coconut source)
    def __thaw__(self, g: _coconut_typevar_G_2) -> IO[STGenM[_coconut_typevar_G_2]]:  #126 (line in Coconut source)
        return _coconut_tail_call_of(newSTGenM)(g)  #126 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #126 (line in Coconut source)

_coconut_typevar_G_3 = _coconut.typing.TypeVar("_coconut_typevar_G_3", infer_variance=True)  #129 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #138 (line in Coconut source)
class TGenM(_coconut.typing.Generic[_coconut_typevar_G_3]):  #129 (line in Coconut source)
    """
    newtype TGenM g = TGenM {unTGenM :: TVar g}
    -- in STM
    """  #133 (line in Coconut source)

    def __init__(self, unTGenM: TVar[_coconut_typevar_G_3]) -> None:  #135 (line in Coconut source)
        self.unTGenM = unTGenM  #136 (line in Coconut source)


    @_coconut_tco  #138 (line in Coconut source)
    def __modifyGen__(self, func: _coconut.typing.Callable[[_coconut_typevar_G_3], (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_G_3])]) -> STM[_coconut_typevar_A_3]:  #138 (line in Coconut source)
        return _coconut_tail_call_of((bind))(readTVar(self.unTGenM), _coconut_partial(_step, _coconut_partial(writeTVar, self.unTGenM), func))  #138 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def __thaw__(self, g: _coconut_typevar_G_3) -> STM[TGenM[_coconut_typevar_G_3]]:  #140 (line in Coconut source)
        return _coconut_tail_call_of(newTGenM)(g)  #140 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #140 (line in Coconut source)

_coconut_typevar_G_4 = _coconut.typing.TypeVar("_coconut_typevar_G_4", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def newIOGenM(g: _coconut_typevar_G_4) -> IO[IOGenM[_coconut_typevar_G_4]]:  #143 (line in Coconut source)
    """
    newIOGenM :: MonadIO m => g -> m (IOGenM g)
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(IOGenM, newIORef(g))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newIOGenM)  #143 (line in Coconut source)


_coconut_typevar_G_5 = _coconut.typing.TypeVar("_coconut_typevar_G_5", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def newAtomicGenM(g: _coconut_typevar_G_5) -> IO[AtomicGenM[_coconut_typevar_G_5]]:  #150 (line in Coconut source)
    """
    newAtomicGenM :: MonadIO m => g -> m (AtomicGenM g)
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(AtomicGenM, newIORef(g))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newAtomicGenM)  #150 (line in Coconut source)


_coconut_typevar_G_6 = _coconut.typing.TypeVar("_coconut_typevar_G_6", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def newSTGenM(g: _coconut_typevar_G_6) -> IO[STGenM[_coconut_typevar_G_6]]:  #157 (line in Coconut source)
    """
    newSTGenM :: g -> ST s (STGenM g s)
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(STGenM, newIORef(g))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newSTGenM)  #157 (line in Coconut source)


_coconut_typevar_G_7 = _coconut.typing.TypeVar("_coconut_typevar_G_7", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def newTGenM(g: _coconut_typevar_G_7) -> STM[TGenM[_coconut_typevar_G_7]]:  #164 (line in Coconut source)
    """
    newTGenM :: g -> STM (TGenM g)
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(TGenM, newTVar(g))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTGenM)  #164 (line in Coconut source)


_coconut_typevar_G_8 = _coconut.typing.TypeVar("_coconut_typevar_G_8", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def newTGenMIO(g: _coconut_typevar_G_8) -> IO[TGenM[_coconut_typevar_G_8]]:  #171 (line in Coconut source)
    """
    newTGenMIO :: MonadIO m => g -> m (TGenM g)
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(TGenM, newTVarIO(g))  #175 (line in Coconut source)


#: globalStdGen :: AtomicGenM StdGen
#: -- the generator that randomIO and the others like it use
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTGenMIO)  #171 (line in Coconut source)


globalStdGen: AtomicGenM = AtomicGenM(_theStdGen)  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)


# Using a generator:


@_coconut_tco  #186 (line in Coconut source)
def modifyGen(gen: T.Any, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #186 (line in Coconut source)
    """
    modifyGen :: FrozenGen f m => MutableGen f m -> (f -> (a, f)) -> m a
    -- applies func to the pure generator, keeps the new one, and gives the
    --  value
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(method(gen, "__modifyGen__"))(func)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyGen)  #186 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def applyRandomGenM(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], gen: T.Any) -> T.Any:  #195 (line in Coconut source)
    """
    applyRandomGenM :: RandomGenM g r m => (r -> (a, r)) -> g -> m a
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, func)  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyRandomGenM)  #195 (line in Coconut source)


applyIOGen = applyAtomicGen = applySTGen = applyTGen = applyRandomGenM  #202 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def freezeGen(gen: T.Any) -> T.Any:  #205 (line in Coconut source)
    """
    freezeGen :: FrozenGen f m => MutableGen f m -> m f
    -- the pure generator that it holds
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, lambda g: (g, g))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeGen)  #205 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def overwriteGen(gen: T.Any, g: T.Any) -> T.Any:  #213 (line in Coconut source)
    """
    overwriteGen :: FrozenGen f m => MutableGen f m -> f -> m ()
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, lambda _: ((), g))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overwriteGen)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def thawGen(like: T.Any, g: T.Any) -> T.Any:  #220 (line in Coconut source)
    """
    thawGen :: ThawedGen f m => f -> m (MutableGen f m)
    -- thawGen(like, g): a new mutable generator that holds g, of the same
    --  kind as like
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(method(like, "__thaw__"))(g)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thawGen)  #220 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def splitGenM(gen: T.Any) -> T.Any:  #229 (line in Coconut source)
    """
    splitGenM :: (SplitGen f, FrozenGen f m) => MutableGen f m -> m f
    -- splits the pure generator, keeping one half and giving the other
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(split, (swap, 0, False)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitGenM)  #229 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def splitMutableGenM(gen: T.Any) -> T.Any:  #237 (line in Coconut source)
    """
    splitMutableGenM :: (SplitGen f, ThawedGen f m) => MutableGen f m -> m (MutableGen f m)
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of((bind))(splitGenM(gen), _coconut_partial(thawGen, gen))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitMutableGenM)  #237 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def uniformM(tp: T.Any, gen: T.Any) -> T.Any:  #244 (line in Coconut source)
    """
    uniformM :: (Uniform a, StatefulGen g m) => g -> m a
    -- a value of type tp
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(random, tp))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformM)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def uniformRM(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), gen: T.Any) -> T.Any:  #252 (line in Coconut source)
    """
    uniformRM :: (UniformRange a, StatefulGen g m) => (a, a) -> g -> m a
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(randomR, bounds))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformRM)  #252 (line in Coconut source)


randomM = uniformEnumM = uniformM  #259 (line in Coconut source)
randomRM = uniformEnumRM = uniformRM  #260 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def uniformListM(n: int, tp: T.Any, gen: T.Any) -> T.Any:  #263 (line in Coconut source)
    """
    uniformListM :: (StatefulGen g m, Uniform a) => Int -> g -> m [a]
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(uniformList, n, tp))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformListM)  #263 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def uniformListRM(n: int, bounds: (_coconut.typing.Tuple[T.Any, T.Any]), gen: T.Any) -> T.Any:  #270 (line in Coconut source)
    """
    uniformListRM :: (StatefulGen g m, UniformRange a) => Int -> (a, a) -> g -> m [a]
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(uniformListR, n, bounds))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformListRM)  #270 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def uniformShuffleListM(xs: _coconut.typing.Iterable[T.Any], gen: T.Any) -> T.Any:  #277 (line in Coconut source)
    """
    uniformShuffleListM :: StatefulGen g m => [a] -> g -> m [a]
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(uniformShuffleList, list(xs)))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformShuffleListM)  #277 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def uniformByteStringM(n: int, gen: T.Any) -> T.Any:  #284 (line in Coconut source)
    """
    uniformByteStringM :: StatefulGen g m => Int -> g -> m ByteString
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(uniformByteString, n))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformByteStringM)  #284 (line in Coconut source)


uniformShortByteStringM = uniformByteStringM  #291 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def uniformWord8(gen: T.Any) -> T.Any:  #294 (line in Coconut source)
    """
    uniformWord8 :: StatefulGen g m => g -> m Word8
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, genWord8)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformWord8)  #294 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def uniformWord16(gen: T.Any) -> T.Any:  #301 (line in Coconut source)
    """
    uniformWord16 :: StatefulGen g m => g -> m Word16
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, genWord16)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformWord16)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def uniformWord32(gen: T.Any) -> T.Any:  #308 (line in Coconut source)
    """
    uniformWord32 :: StatefulGen g m => g -> m Word32
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, genWord32)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformWord32)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def uniformWord64(gen: T.Any) -> T.Any:  #315 (line in Coconut source)
    """
    uniformWord64 :: StatefulGen g m => g -> m Word64
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, genWord64)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformWord64)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def uniformWord64R(m: int, gen: T.Any) -> T.Any:  #322 (line in Coconut source)
    """
    uniformWord64R :: StatefulGen g m => Word64 -> g -> m Word64
    -- from 0 to m
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(genWord64R, m))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformWord64R)  #322 (line in Coconut source)


uniformWord32R = uniformWord64R  #330 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def uniformDouble01M(gen: T.Any) -> T.Any:  #333 (line in Coconut source)
    """
    uniformDouble01M :: StatefulGen g m => g -> m Double
    -- from 0 to 1, both included
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(uniformRM)((0.0, 1.0), gen)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformDouble01M)  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def uniformDoublePositive01M(gen: T.Any) -> T.Any:  #341 (line in Coconut source)
    """
    uniformDoublePositive01M :: StatefulGen g m => g -> m Double
    -- from 0 to 1, without 0
    """  #345 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #346 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #346 (line in Coconut source)
        _coconut_match_check_0 = False  #346 (line in Coconut source)
        if TYPE_CHECKING:  #346 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #346 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_sentinel  #346 (line in Coconut source)
            w = _coconut_sentinel  #346 (line in Coconut source)
            g = _coconut_sentinel  #346 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #346 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #346 (line in Coconut source)
        if _coconut_match_args_len == 1:  #346 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #346 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #346 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_0[0]  #346 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_temp_0[1]  #346 (line in Coconut source)
                if not _coconut_match_kwargs:  #346 (line in Coconut source)
                    _coconut_match_check_0 = True  #346 (line in Coconut source)
        if _coconut_match_check_0:  #346 (line in Coconut source)
            w = _coconut_match_set_name_w  #346 (line in Coconut source)
            g = _coconut_match_set_name_g  #346 (line in Coconut source)
        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #346 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'modifyGen(gen, genWord64 ..> def ((w, g)) => ((w + 1) / 2**64, g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #346 (line in Coconut source)
        if _coconut_match_check_0 is False:  #346 (line in Coconut source)
            raise _coconut_FunctionMatchError('modifyGen(gen, genWord64 ..> def ((w, g)) => ((w + 1) / 2**64, g))', _coconut_match_args, _coconut_match_kwargs)  #346 (line in Coconut source)
        return ((w + 1) / 2**64, g)  #346 (line in Coconut source)

    return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(genWord64, (_coconut_lambda_0, 0, False)))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformDoublePositive01M)  #341 (line in Coconut source)


uniformFloat01M = uniformDouble01M  #349 (line in Coconut source)
uniformFloatPositive01M = uniformDoublePositive01M  #350 (line in Coconut source)


# Running actions with a pure generator:


@_coconut_tco  #356 (line in Coconut source)
def withMutableGen(like: T.Any, g: T.Any, action: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #356 (line in Coconut source)
    """
    withMutableGen :: ThawedGen f m => f -> (MutableGen f m -> m a) -> m (a, f)
    -- runs action with a mutable generator of the same kind as like that
    --  starts as g, and gives its result and the final pure generator
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of((bind))(thawGen(like, g),  #362 (line in Coconut source)
        (lambda gen: (bind)(action(gen), (lambda x: (fmap)(lambda g2: (x, g2), freezeGen(gen))))))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMutableGen)  #356 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def withMutableGen_(like: T.Any, g: T.Any, action: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #367 (line in Coconut source)
    """
    withMutableGen_ :: ThawedGen f m => f -> (MutableGen f m -> m a) -> m a
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of((bind))(thawGen(like, g), action)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMutableGen_)  #367 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def withSeedMutableGen(like: T.Any, seed: Seed, action: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #374 (line in Coconut source)
    """
    withSeedMutableGen :: (SeedGen g, ThawedGen g m) => Seed g -> (MutableGen g m -> m a) -> m (a, Seed g)
    """  #377 (line in Coconut source)
    if TYPE_CHECKING:  #378 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((x, toSeed(g))) for [x, g] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #378 (line in Coconut source)
    else:  #378 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #378 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)
            _coconut_match_check_1 = False  #378 (line in Coconut source)
            if TYPE_CHECKING:  #378 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #378 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #378 (line in Coconut source)
                x = _coconut_sentinel  #378 (line in Coconut source)
                g = _coconut_sentinel  #378 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
            if _coconut_match_args_len == 1:  #378 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #378 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #378 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #378 (line in Coconut source)
                    _coconut_match_set_name_g = _coconut_match_temp_1[1]  #378 (line in Coconut source)
                    if not _coconut_match_kwargs:  #378 (line in Coconut source)
                        _coconut_match_check_1 = True  #378 (line in Coconut source)
            if _coconut_match_check_1:  #378 (line in Coconut source)
                x = _coconut_match_set_name_x  #378 (line in Coconut source)
                g = _coconut_match_set_name_g  #378 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #378 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'withMutableGen(like, fromSeed(seed), action) |> fmap$(def ((x, g)) => (x, toSeed(g)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #378 (line in Coconut source)
            if _coconut_match_check_1 is False:  #378 (line in Coconut source)
                raise _coconut_FunctionMatchError('withMutableGen(like, fromSeed(seed), action) |> fmap$(def ((x, g)) => (x, toSeed(g)))', _coconut_match_args, _coconut_match_kwargs)  #378 (line in Coconut source)
            return (x, toSeed(g))  #378 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((x, toSeed(g))) for [x, g] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), withMutableGen(like, fromSeed(seed), action))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeedMutableGen)  #374 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def withSeedMutableGen_(like: T.Any, seed: Seed, action: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #381 (line in Coconut source)
    """
    withSeedMutableGen_ :: (SeedGen g, ThawedGen g m) => Seed g -> (MutableGen g m -> m a) -> m a
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(withMutableGen_)(like, fromSeed(seed), action)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeedMutableGen_)  #381 (line in Coconut source)


_coconut_typevar_G_9 = _coconut.typing.TypeVar("_coconut_typevar_G_9", infer_variance=True)  #388 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #388 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def runStateGen(g: _coconut_typevar_G_9, action: _coconut.typing.Callable[[StateGenM], State[_coconut_typevar_G_9, _coconut_typevar_A_4]]) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_G_9]):  #388 (line in Coconut source)
    """
    runStateGen :: RandomGen g => g -> (StateGenM g -> State g a) -> (a, g)
    """  #391 (line in Coconut source)
    return _coconut_tail_call_of(runState)(action(StateGenM()), g)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateGen)  #388 (line in Coconut source)


_coconut_typevar_G_10 = _coconut.typing.TypeVar("_coconut_typevar_G_10", infer_variance=True)  #395 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #395 (line in Coconut source)

def runStateGen_(g: _coconut_typevar_G_10, action: _coconut.typing.Callable[[StateGenM], State[_coconut_typevar_G_10, _coconut_typevar_A_5]]) -> _coconut_typevar_A_5:  #395 (line in Coconut source)
    """
    runStateGen_ :: RandomGen g => g -> (StateGenM g -> State g a) -> a
    """  #398 (line in Coconut source)
    return runStateGen(g, action)[0]  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateGen_)  #395 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def runStateGenT(g: T.Any, action: _coconut.typing.Callable[[StateGenM], StateT]) -> T.Any:  #402 (line in Coconut source)
    """
    runStateGenT :: RandomGen g => g -> (StateGenM g -> StateT g m a) -> m (a, g)
    """  #405 (line in Coconut source)
    return _coconut_tail_call_of(runStateT)(action(StateGenM()), g)  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateGenT)  #402 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def runStateGenT_(g: T.Any, action: _coconut.typing.Callable[[StateGenM], StateT]) -> T.Any:  #409 (line in Coconut source)
    """
    runStateGenT_ :: (RandomGen g, Functor f) => g -> (StateGenM g -> StateT g f a) -> f a
    """  #412 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), runStateGenT(g, action))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateGenT_)  #409 (line in Coconut source)


_coconut_typevar_G_11 = _coconut.typing.TypeVar("_coconut_typevar_G_11", infer_variance=True)  #416 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #416 (line in Coconut source)
def runSTGen(g: _coconut_typevar_G_11, action: _coconut.typing.Callable[[STGenM[_coconut_typevar_G_11]], IO[_coconut_typevar_A_6]]) -> (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_G_11]):  #416 (line in Coconut source)
    """
    runSTGen :: RandomGen g => g -> (forall s. STGenM g s -> ST s a) -> (a, g)
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(runST)(  #420 (line in Coconut source)
        (bind)  #422 (line in Coconut source)
        (  #420 (line in Coconut source)
        newSTGenM(g),  #421 (line in Coconut source)
        (lambda gen: (bind)(action(gen), (lambda x: (fmap)(lambda g2: (x, g2), freezeGen(gen)))))))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSTGen)  #416 (line in Coconut source)


_coconut_typevar_G_12 = _coconut.typing.TypeVar("_coconut_typevar_G_12", infer_variance=True)  #426 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #426 (line in Coconut source)

def runSTGen_(g: _coconut_typevar_G_12, action: _coconut.typing.Callable[[STGenM[_coconut_typevar_G_12]], IO[_coconut_typevar_A_7]]) -> _coconut_typevar_A_7:  #426 (line in Coconut source)
    """
    runSTGen_ :: RandomGen g => g -> (forall s. STGenM g s -> ST s a) -> a
    """  #429 (line in Coconut source)
    return runSTGen(g, action)[0]  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSTGen_)  #426 (line in Coconut source)


__all__ = [  #433 (line in Coconut source)
    "StatefulGen",  #434 (line in Coconut source)
    "StateGenM",  #435 (line in Coconut source)
    "IOGenM",  #436 (line in Coconut source)
    "AtomicGenM",  #437 (line in Coconut source)
    "STGenM",  #438 (line in Coconut source)
    "TGenM",  #439 (line in Coconut source)
    "newIOGenM",  #440 (line in Coconut source)
    "newAtomicGenM",  #441 (line in Coconut source)
    "newSTGenM",  #442 (line in Coconut source)
    "newTGenM",  #443 (line in Coconut source)
    "newTGenMIO",  #444 (line in Coconut source)
    "globalStdGen",  #445 (line in Coconut source)
    "modifyGen",  #446 (line in Coconut source)
    "applyRandomGenM",  #447 (line in Coconut source)
    "applyIOGen",  #448 (line in Coconut source)
    "applyAtomicGen",  #449 (line in Coconut source)
    "applySTGen",  #450 (line in Coconut source)
    "applyTGen",  #451 (line in Coconut source)
    "freezeGen",  #452 (line in Coconut source)
    "overwriteGen",  #453 (line in Coconut source)
    "thawGen",  #454 (line in Coconut source)
    "splitGenM",  #455 (line in Coconut source)
    "splitMutableGenM",  #456 (line in Coconut source)
    "uniformM",  #457 (line in Coconut source)
    "uniformRM",  #458 (line in Coconut source)
    "randomM",  #459 (line in Coconut source)
    "randomRM",  #460 (line in Coconut source)
    "uniformEnumM",  #461 (line in Coconut source)
    "uniformEnumRM",  #462 (line in Coconut source)
    "uniformListM",  #463 (line in Coconut source)
    "uniformListRM",  #464 (line in Coconut source)
    "uniformShuffleListM",  #465 (line in Coconut source)
    "uniformByteStringM",  #466 (line in Coconut source)
    "uniformShortByteStringM",  #467 (line in Coconut source)
    "uniformWord8",  #468 (line in Coconut source)
    "uniformWord16",  #469 (line in Coconut source)
    "uniformWord32",  #470 (line in Coconut source)
    "uniformWord64",  #471 (line in Coconut source)
    "uniformWord32R",  #472 (line in Coconut source)
    "uniformWord64R",  #473 (line in Coconut source)
    "uniformDouble01M",  #474 (line in Coconut source)
    "uniformDoublePositive01M",  #475 (line in Coconut source)
    "uniformFloat01M",  #476 (line in Coconut source)
    "uniformFloatPositive01M",  #477 (line in Coconut source)
    "withMutableGen",  #478 (line in Coconut source)
    "withMutableGen_",  #479 (line in Coconut source)
    "withSeedMutableGen",  #480 (line in Coconut source)
    "withSeedMutableGen_",  #481 (line in Coconut source)
    "runStateGen",  #482 (line in Coconut source)
    "runStateGen_",  #483 (line in Coconut source)
    "runStateGenT",  #484 (line in Coconut source)
    "runStateGenT_",  #485 (line in Coconut source)
    "runSTGen",  #486 (line in Coconut source)
    "runSTGen_"]  #487 (line in Coconut source)
__all__.extend(_Random.__all__)  # NOQA (re-exported; pyright reads this form)  #489 (line in Coconut source)
