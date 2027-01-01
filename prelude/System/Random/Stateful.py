#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x41d7fc0c

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)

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
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.System.Random")  # NOQA  #39 (line in Coconut source)
from prelude.System.Random import *  # NOQA  #39 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #39 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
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
    def __modifyGen__(  #97 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_G_0], (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_G_0])]) -> IO[_coconut_typevar_A_0]:  #98 (line in Coconut source)
        return _coconut_tail_call_of((bind))(readIORef(self.unIOGenM), _coconut_partial(_step, _coconut_partial(writeIORef, self.unIOGenM), func))  #98 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __thaw__(self, g: _coconut_typevar_G_0) -> IO[IOGenM[_coconut_typevar_G_0]]:  #101 (line in Coconut source)
        return _coconut_tail_call_of(newIOGenM)(g)  #101 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #101 (line in Coconut source)

_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", infer_variance=True)  #104 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #113 (line in Coconut source)
class AtomicGenM(_coconut.typing.Generic[_coconut_typevar_G_1]):  #104 (line in Coconut source)
    """
    newtype AtomicGenM g = AtomicGenM {unAtomicGenM :: IORef g}
    -- safe to use from several threads
    """  #108 (line in Coconut source)

    def __init__(self, unAtomicGenM: IORef[_coconut_typevar_G_1]) -> None:  #110 (line in Coconut source)
        self.unAtomicGenM = unAtomicGenM  #111 (line in Coconut source)


    @_coconut_tco  #113 (line in Coconut source)
    def __modifyGen__(  #113 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_G_1], (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_G_1])]) -> IO[_coconut_typevar_A_1]:  #114 (line in Coconut source)
        return _coconut_tail_call_of(atomicModifyIORef)(  #113 (line in Coconut source)
            self.unAtomicGenM, _coconut_base_compose(func, (swap, 0, False)))  #114 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def __thaw__(self, g: _coconut_typevar_G_1) -> IO[AtomicGenM[_coconut_typevar_G_1]]:  #117 (line in Coconut source)
        return _coconut_tail_call_of(newAtomicGenM)(g)  #117 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #117 (line in Coconut source)

_coconut_typevar_G_2 = _coconut.typing.TypeVar("_coconut_typevar_G_2", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #128 (line in Coconut source)
class STGenM(_coconut.typing.Generic[_coconut_typevar_G_2]):  #120 (line in Coconut source)
    """
    newtype STGenM g s = STGenM {unSTGenM :: STRef s g}
    """  #123 (line in Coconut source)

    def __init__(self, unSTGenM: STRef[_coconut_typevar_G_2]) -> None:  #125 (line in Coconut source)
        self.unSTGenM = unSTGenM  #126 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def __modifyGen__(self, func: _coconut.typing.Callable[[_coconut_typevar_G_2], (_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_G_2])]) -> IO[_coconut_typevar_A_2]:  #128 (line in Coconut source)
        return _coconut_tail_call_of(IOGenM(  #128 (line in Coconut source)
            self.unSTGenM  #129 (line in Coconut source)
            ).__modifyGen__)(func)  #130 (line in Coconut source)


    @_coconut_tco  #132 (line in Coconut source)
    def __thaw__(self, g: _coconut_typevar_G_2) -> IO[STGenM[_coconut_typevar_G_2]]:  #132 (line in Coconut source)
        return _coconut_tail_call_of(newSTGenM)(g)  #132 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #132 (line in Coconut source)

_coconut_typevar_G_3 = _coconut.typing.TypeVar("_coconut_typevar_G_3", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #144 (line in Coconut source)
class TGenM(_coconut.typing.Generic[_coconut_typevar_G_3]):  #135 (line in Coconut source)
    """
    newtype TGenM g = TGenM {unTGenM :: TVar g}
    -- in STM
    """  #139 (line in Coconut source)

    def __init__(self, unTGenM: TVar[_coconut_typevar_G_3]) -> None:  #141 (line in Coconut source)
        self.unTGenM = unTGenM  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def __modifyGen__(  #144 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_G_3], (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_G_3])]) -> STM[_coconut_typevar_A_3]:  #145 (line in Coconut source)
        return _coconut_tail_call_of((bind))(readTVar(self.unTGenM), _coconut_partial(_step, _coconut_partial(writeTVar, self.unTGenM), func))  #145 (line in Coconut source)


    @_coconut_tco  #148 (line in Coconut source)
    def __thaw__(self, g: _coconut_typevar_G_3) -> STM[TGenM[_coconut_typevar_G_3]]:  #148 (line in Coconut source)
        return _coconut_tail_call_of(newTGenM)(g)  #148 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #148 (line in Coconut source)

_coconut_typevar_G_4 = _coconut.typing.TypeVar("_coconut_typevar_G_4", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def newIOGenM(g: _coconut_typevar_G_4) -> IO[IOGenM[_coconut_typevar_G_4]]:  #151 (line in Coconut source)
    """
    newIOGenM :: MonadIO m => g -> m (IOGenM g)
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(IOGenM, newIORef(g))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newIOGenM)  #151 (line in Coconut source)


_coconut_typevar_G_5 = _coconut.typing.TypeVar("_coconut_typevar_G_5", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def newAtomicGenM(g: _coconut_typevar_G_5) -> IO[AtomicGenM[_coconut_typevar_G_5]]:  #158 (line in Coconut source)
    """
    newAtomicGenM :: MonadIO m => g -> m (AtomicGenM g)
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(AtomicGenM, newIORef(g))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newAtomicGenM)  #158 (line in Coconut source)


_coconut_typevar_G_6 = _coconut.typing.TypeVar("_coconut_typevar_G_6", infer_variance=True)  #165 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def newSTGenM(g: _coconut_typevar_G_6) -> IO[STGenM[_coconut_typevar_G_6]]:  #165 (line in Coconut source)
    """
    newSTGenM :: g -> ST s (STGenM g s)
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(STGenM, newIORef(g))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newSTGenM)  #165 (line in Coconut source)


_coconut_typevar_G_7 = _coconut.typing.TypeVar("_coconut_typevar_G_7", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def newTGenM(g: _coconut_typevar_G_7) -> STM[TGenM[_coconut_typevar_G_7]]:  #172 (line in Coconut source)
    """
    newTGenM :: g -> STM (TGenM g)
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(TGenM, newTVar(g))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTGenM)  #172 (line in Coconut source)


_coconut_typevar_G_8 = _coconut.typing.TypeVar("_coconut_typevar_G_8", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def newTGenMIO(g: _coconut_typevar_G_8) -> IO[TGenM[_coconut_typevar_G_8]]:  #179 (line in Coconut source)
    """
    newTGenMIO :: MonadIO m => g -> m (TGenM g)
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(TGenM, newTVarIO(g))  #183 (line in Coconut source)


#: globalStdGen :: AtomicGenM StdGen
#: -- the generator that randomIO and the others like it use
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTGenMIO)  #179 (line in Coconut source)


globalStdGen: AtomicGenM = AtomicGenM(_theStdGen)  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)


# Using a generator:


@_coconut_tco  #194 (line in Coconut source)
def modifyGen(gen: T.Any, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #194 (line in Coconut source)
    """
    modifyGen :: FrozenGen f m => MutableGen f m -> (f -> (a, f)) -> m a
    -- applies func to the pure generator, keeps the new one, and gives the
    --  value
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(method(gen, "__modifyGen__"))(func)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyGen)  #194 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def applyRandomGenM(func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])], gen: T.Any) -> T.Any:  #203 (line in Coconut source)
    """
    applyRandomGenM :: RandomGenM g r m => (r -> (a, r)) -> g -> m a
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, func)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyRandomGenM)  #203 (line in Coconut source)


applyIOGen = applyAtomicGen = applySTGen = applyTGen = applyRandomGenM  #210 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def freezeGen(gen: T.Any) -> T.Any:  #213 (line in Coconut source)
    """
    freezeGen :: FrozenGen f m => MutableGen f m -> m f
    -- the pure generator that it holds
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, lambda g: (g, g))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(freezeGen)  #213 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def overwriteGen(gen: T.Any, g: T.Any) -> T.Any:  #221 (line in Coconut source)
    """
    overwriteGen :: FrozenGen f m => MutableGen f m -> f -> m ()
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, lambda _: ((), g))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overwriteGen)  #221 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def thawGen(like: T.Any, g: T.Any) -> T.Any:  #228 (line in Coconut source)
    """
    thawGen :: ThawedGen f m => f -> m (MutableGen f m)
    -- thawGen(like, g): a new mutable generator that holds g, of the same
    --  kind as like
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(method(like, "__thaw__"))(g)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thawGen)  #228 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def splitGenM(gen: T.Any) -> T.Any:  #237 (line in Coconut source)
    """
    splitGenM :: (SplitGen f, FrozenGen f m) => MutableGen f m -> m f
    -- splits the pure generator, keeping one half and giving the other
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(split, (swap, 0, False)))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitGenM)  #237 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def splitMutableGenM(gen: T.Any) -> T.Any:  #245 (line in Coconut source)
    """
    splitMutableGenM :: (SplitGen f, ThawedGen f m) => MutableGen f m -> m (MutableGen f m)
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of((bind))(splitGenM(gen), _coconut_partial(thawGen, gen))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitMutableGenM)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def uniformM(tp: T.Any, gen: T.Any) -> T.Any:  #252 (line in Coconut source)
    """
    uniformM :: (Uniform a, StatefulGen g m) => g -> m a
    -- a value of type tp
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(random, tp))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformM)  #252 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def uniformRM(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), gen: T.Any) -> T.Any:  #260 (line in Coconut source)
    """
    uniformRM :: (UniformRange a, StatefulGen g m) => (a, a) -> g -> m a
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(randomR, bounds))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformRM)  #260 (line in Coconut source)


randomM = uniformEnumM = uniformM  #267 (line in Coconut source)
randomRM = uniformEnumRM = uniformRM  #268 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def uniformListM(n: int, tp: T.Any, gen: T.Any) -> T.Any:  #271 (line in Coconut source)
    """
    uniformListM :: (StatefulGen g m, Uniform a) => Int -> g -> m [a]
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(uniformList, n, tp))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformListM)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def uniformListRM(n: int, bounds: (_coconut.typing.Tuple[T.Any, T.Any]), gen: T.Any) -> T.Any:  #278 (line in Coconut source)
    """
    uniformListRM :: (StatefulGen g m, UniformRange a) => Int -> (a, a) -> g -> m [a]
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(uniformListR, n, bounds))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformListRM)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def uniformShuffleListM(xs: _coconut.typing.Iterable[T.Any], gen: T.Any) -> T.Any:  #285 (line in Coconut source)
    """
    uniformShuffleListM :: StatefulGen g m => [a] -> g -> m [a]
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(uniformShuffleList, list(xs)))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformShuffleListM)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def uniformByteStringM(n: int, gen: T.Any) -> T.Any:  #292 (line in Coconut source)
    """
    uniformByteStringM :: StatefulGen g m => Int -> g -> m ByteString
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(uniformByteString, n))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformByteStringM)  #292 (line in Coconut source)


uniformShortByteStringM = uniformByteStringM  #299 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def uniformWord8(gen: T.Any) -> T.Any:  #302 (line in Coconut source)
    """
    uniformWord8 :: StatefulGen g m => g -> m Word8
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, genWord8)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformWord8)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def uniformWord16(gen: T.Any) -> T.Any:  #309 (line in Coconut source)
    """
    uniformWord16 :: StatefulGen g m => g -> m Word16
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, genWord16)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformWord16)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def uniformWord32(gen: T.Any) -> T.Any:  #316 (line in Coconut source)
    """
    uniformWord32 :: StatefulGen g m => g -> m Word32
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, genWord32)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformWord32)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def uniformWord64(gen: T.Any) -> T.Any:  #323 (line in Coconut source)
    """
    uniformWord64 :: StatefulGen g m => g -> m Word64
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, genWord64)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformWord64)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def uniformWord64R(m: int, gen: T.Any) -> T.Any:  #330 (line in Coconut source)
    """
    uniformWord64R :: StatefulGen g m => Word64 -> g -> m Word64
    -- from 0 to m
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(modifyGen)(gen, _coconut_partial(genWord64R, m))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformWord64R)  #330 (line in Coconut source)


uniformWord32R = uniformWord64R  #338 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def uniformDouble01M(gen: T.Any) -> T.Any:  #341 (line in Coconut source)
    """
    uniformDouble01M :: StatefulGen g m => g -> m Double
    -- from 0 to 1, both included
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(uniformRM)((0.0, 1.0), gen)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformDouble01M)  #341 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def uniformDoublePositive01M(gen: T.Any) -> T.Any:  #349 (line in Coconut source)
    """
    uniformDoublePositive01M :: StatefulGen g m => g -> m Double
    -- from 0 to 1, without 0
    """  #353 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #354 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)
        if TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_match_set_name_w = _coconut.unmatched  #354 (line in Coconut source)
            _coconut_match_set_name_g = _coconut.unmatched  #354 (line in Coconut source)
            w = _coconut.unmatched  #354 (line in Coconut source)
            g = _coconut.unmatched  #354 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #354 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((w, g))', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #354 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #354 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((w, g))', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)
        _coconut_match_set_name_w = _coconut_match_temp_0[0]  #354 (line in Coconut source)
        _coconut_match_set_name_g = _coconut_match_temp_0[1]  #354 (line in Coconut source)
        if _coconut_match_kwargs:  #354 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((w, g))', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)
        w = _coconut_match_set_name_w  #354 (line in Coconut source)
        g = _coconut_match_set_name_g  #354 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #354 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((w, g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #354 (line in Coconut source)
        return ((w + 1) / 2**64, g)  #354 (line in Coconut source)

    return _coconut_tail_call_of(modifyGen)(gen, _coconut_base_compose(genWord64, (_coconut_lambda_0, 0, False)))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniformDoublePositive01M)  #349 (line in Coconut source)


uniformFloat01M = uniformDouble01M  #357 (line in Coconut source)
uniformFloatPositive01M = uniformDoublePositive01M  #358 (line in Coconut source)


# Running actions with a pure generator:


@_coconut_tco  #364 (line in Coconut source)
def withMutableGen(like: T.Any, g: T.Any, action: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #364 (line in Coconut source)
    """
    withMutableGen :: ThawedGen f m => f -> (MutableGen f m -> m a) -> m (a, f)
    -- runs action with a mutable generator of the same kind as like that
    --  starts as g, and gives its result and the final pure generator
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of((bind))(thawGen(like, g),  #370 (line in Coconut source)
        (lambda gen: (bind)(action(gen),  #371 (line in Coconut source)
            (lambda x: (fmap)(lambda g2: (x, g2), freezeGen(gen))))))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMutableGen)  #364 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def withMutableGen_(like: T.Any, g: T.Any, action: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #377 (line in Coconut source)
    """
    withMutableGen_ :: ThawedGen f m => f -> (MutableGen f m -> m a) -> m a
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of((bind))(thawGen(like, g), action)  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withMutableGen_)  #377 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def withSeedMutableGen(like: T.Any, seed: Seed, action: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #384 (line in Coconut source)
    """
    withSeedMutableGen :: (SeedGen g, ThawedGen g m) => Seed g -> (MutableGen g m -> m a) -> m (a, Seed g)
    """  #387 (line in Coconut source)
    if TYPE_CHECKING:  #388 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((x, toSeed(g))) for [x, g] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #388 (line in Coconut source)
    else:  #388 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #388 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
            if TYPE_CHECKING:  #388 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #388 (line in Coconut source)
                _coconut_match_set_name_g = _coconut.unmatched  #388 (line in Coconut source)
                x = _coconut.unmatched  #388 (line in Coconut source)
                g = _coconut.unmatched  #388 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #388 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, g))', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #388 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #388 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, g))', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #388 (line in Coconut source)
            _coconut_match_set_name_g = _coconut_match_temp_1[1]  #388 (line in Coconut source)
            if _coconut_match_kwargs:  #388 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, g))', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)
            x = _coconut_match_set_name_x  #388 (line in Coconut source)
            g = _coconut_match_set_name_g  #388 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #388 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, g))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #388 (line in Coconut source)
            return (x, toSeed(g))  #388 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([((x, toSeed(g))) for [x, g] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), withMutableGen(like, fromSeed(seed), action))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeedMutableGen)  #384 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def withSeedMutableGen_(like: T.Any, seed: Seed, action: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #391 (line in Coconut source)
    """
    withSeedMutableGen_ :: (SeedGen g, ThawedGen g m) => Seed g -> (MutableGen g m -> m a) -> m a
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(withMutableGen_)(like, fromSeed(seed), action)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSeedMutableGen_)  #391 (line in Coconut source)


_coconut_typevar_G_9 = _coconut.typing.TypeVar("_coconut_typevar_G_9", infer_variance=True)  #398 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #401 (line in Coconut source)
def runStateGen(g: _coconut_typevar_G_9, action: _coconut.typing.Callable[[StateGenM], State[_coconut_typevar_G_9, _coconut_typevar_A_4]]) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_G_9]):  #398 (line in Coconut source)
    """
    runStateGen :: RandomGen g => g -> (StateGenM g -> State g a) -> (a, g)
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(runState)(action(StateGenM()), g)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateGen)  #398 (line in Coconut source)


_coconut_typevar_G_10 = _coconut.typing.TypeVar("_coconut_typevar_G_10", infer_variance=True)  #405 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #405 (line in Coconut source)

def runStateGen_(g: _coconut_typevar_G_10, action: _coconut.typing.Callable[[StateGenM], State[_coconut_typevar_G_10, _coconut_typevar_A_5]]) -> _coconut_typevar_A_5:  #405 (line in Coconut source)
    """
    runStateGen_ :: RandomGen g => g -> (StateGenM g -> State g a) -> a
    """  #408 (line in Coconut source)
    return runStateGen(g, action)[0]  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateGen_)  #405 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def runStateGenT(g: T.Any, action: _coconut.typing.Callable[[StateGenM], StateT]) -> T.Any:  #412 (line in Coconut source)
    """
    runStateGenT :: RandomGen g => g -> (StateGenM g -> StateT g m a) -> m (a, g)
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(runStateT)(action(StateGenM()), g)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateGenT)  #412 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def runStateGenT_(g: T.Any, action: _coconut.typing.Callable[[StateGenM], StateT]) -> T.Any:  #419 (line in Coconut source)
    """
    runStateGenT_ :: (RandomGen g, Functor f) => g -> (StateGenM g -> StateT g f a) -> f a
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), runStateGenT(g, action))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runStateGenT_)  #419 (line in Coconut source)


_coconut_typevar_G_11 = _coconut.typing.TypeVar("_coconut_typevar_G_11", infer_variance=True)  #426 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #426 (line in Coconut source)

@_coconut_tco  #429 (line in Coconut source)
def runSTGen(g: _coconut_typevar_G_11, action: _coconut.typing.Callable[[STGenM[_coconut_typevar_G_11]], IO[_coconut_typevar_A_6]]) -> (_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_G_11]):  #426 (line in Coconut source)
    """
    runSTGen :: RandomGen g => g -> (forall s. STGenM g s -> ST s a) -> (a, g)
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(runST)(  #430 (line in Coconut source)
        (bind)  #432 (line in Coconut source)
        (  #430 (line in Coconut source)
        newSTGenM(g),  #431 (line in Coconut source)
            (lambda gen: (bind)(action(gen),  #433 (line in Coconut source)
                (lambda x: (fmap)(lambda g2: (x, g2), freezeGen(gen)))))))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSTGen)  #426 (line in Coconut source)


_coconut_typevar_G_12 = _coconut.typing.TypeVar("_coconut_typevar_G_12", infer_variance=True)  #440 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #440 (line in Coconut source)

def runSTGen_(g: _coconut_typevar_G_12, action: _coconut.typing.Callable[[STGenM[_coconut_typevar_G_12]], IO[_coconut_typevar_A_7]]) -> _coconut_typevar_A_7:  #440 (line in Coconut source)
    """
    runSTGen_ :: RandomGen g => g -> (forall s. STGenM g s -> ST s a) -> a
    """  #443 (line in Coconut source)
    return runSTGen(g, action)[0]  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSTGen_)  #440 (line in Coconut source)


__all__ = [  #447 (line in Coconut source)
    "StatefulGen",  #448 (line in Coconut source)
    "StateGenM",  #449 (line in Coconut source)
    "IOGenM",  #450 (line in Coconut source)
    "AtomicGenM",  #451 (line in Coconut source)
    "STGenM",  #452 (line in Coconut source)
    "TGenM",  #453 (line in Coconut source)
    "newIOGenM",  #454 (line in Coconut source)
    "newAtomicGenM",  #455 (line in Coconut source)
    "newSTGenM",  #456 (line in Coconut source)
    "newTGenM",  #457 (line in Coconut source)
    "newTGenMIO",  #458 (line in Coconut source)
    "globalStdGen",  #459 (line in Coconut source)
    "modifyGen",  #460 (line in Coconut source)
    "applyRandomGenM",  #461 (line in Coconut source)
    "applyIOGen",  #462 (line in Coconut source)
    "applyAtomicGen",  #463 (line in Coconut source)
    "applySTGen",  #464 (line in Coconut source)
    "applyTGen",  #465 (line in Coconut source)
    "freezeGen",  #466 (line in Coconut source)
    "overwriteGen",  #467 (line in Coconut source)
    "thawGen",  #468 (line in Coconut source)
    "splitGenM",  #469 (line in Coconut source)
    "splitMutableGenM",  #470 (line in Coconut source)
    "uniformM",  #471 (line in Coconut source)
    "uniformRM",  #472 (line in Coconut source)
    "randomM",  #473 (line in Coconut source)
    "randomRM",  #474 (line in Coconut source)
    "uniformEnumM",  #475 (line in Coconut source)
    "uniformEnumRM",  #476 (line in Coconut source)
    "uniformListM",  #477 (line in Coconut source)
    "uniformListRM",  #478 (line in Coconut source)
    "uniformShuffleListM",  #479 (line in Coconut source)
    "uniformByteStringM",  #480 (line in Coconut source)
    "uniformShortByteStringM",  #481 (line in Coconut source)
    "uniformWord8",  #482 (line in Coconut source)
    "uniformWord16",  #483 (line in Coconut source)
    "uniformWord32",  #484 (line in Coconut source)
    "uniformWord64",  #485 (line in Coconut source)
    "uniformWord32R",  #486 (line in Coconut source)
    "uniformWord64R",  #487 (line in Coconut source)
    "uniformDouble01M",  #488 (line in Coconut source)
    "uniformDoublePositive01M",  #489 (line in Coconut source)
    "uniformFloat01M",  #490 (line in Coconut source)
    "uniformFloatPositive01M",  #491 (line in Coconut source)
    "withMutableGen",  #492 (line in Coconut source)
    "withMutableGen_",  #493 (line in Coconut source)
    "withSeedMutableGen",  #494 (line in Coconut source)
    "withSeedMutableGen_",  #495 (line in Coconut source)
    "runStateGen",  #496 (line in Coconut source)
    "runStateGen_",  #497 (line in Coconut source)
    "runStateGenT",  #498 (line in Coconut source)
    "runStateGenT_",  #499 (line in Coconut source)
    "runSTGen",  #500 (line in Coconut source)
    "runSTGen_"]  #501 (line in Coconut source)
__all__.extend(_Random.__all__)  # NOQA (re-exported; pyright reads this form)  #503 (line in Coconut source)
