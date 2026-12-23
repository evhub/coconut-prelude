#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x316003bf

# Compiled with Coconut version 3.4.0-post_dev24
# This file was compiled from ../../../prelude-source/Control/Monad/Par.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Par (from the monad-par package): parallel computations that
always give the same result.

    @do
    async def fib(n: int) -> Par[int]:
        if n < 2:
            return pure(n)
        left = await spawn(fib(n - 1))
        right = await fib(n - 2)
        return pure(await get(left) + right)

    runPar(fib(10)) == 55

Each fork runs in its own thread. Threads communicate through IVars, which can
only be filled once, and which can only be read by waiting until they're full, so
the result doesn't depend on which thread runs first.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev24', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)

from prelude.base.classes import Monadic  #22 (line in Coconut source)
from prelude.base.classes import asTypeOf  #22 (line in Coconut source)
from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.io import unIO  #23 (line in Coconut source)
from prelude.base.foldable import foldlM  #24 (line in Coconut source)
from prelude.base.foldable import traverse  #24 (line in Coconut source)
from prelude.base.types import Either  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.base.types import either  #25 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #26 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #26 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #26 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #27 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #27 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #27 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #27 (line in Coconut source)
from prelude.Control.Concurrent.MVar import tryPutMVar  #27 (line in Coconut source)
from prelude.Control.Exception import mask  #28 (line in Coconut source)
from prelude.Control.Exception import throwIO  #28 (line in Coconut source)
from prelude.Control.Exception import try_  #28 (line in Coconut source)
from prelude.Data.IORef import IORef  #29 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #29 (line in Coconut source)
from prelude.Data.IORef import newIORef  #29 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields_Par(_coconut.typing.Tuple['_coconut.typing.Callable[[IORef[T.List[Async]]], IO[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __match_args__ = ('run',)  #32 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[IORef[T.List[Async]]], IO[_coconut_typevar_A_0]]'):  #32 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[IORef[T.List[Async]]], IO[_coconut_typevar_A_0]]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_Par(_coconut.typing.NamedTuple("Par", [("run", '_coconut.typing.Callable[[IORef[T.List[Async]]], IO[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class Par(_coconut_data_fields_Par[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #32 (line in Coconut source)
    """
    data Par a
    -- run gets a reference to the forks that nothing has waited for yet
    """  #36 (line in Coconut source)

    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('run',)  #32 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        run: _coconut.typing.Callable[[IORef[T.List[Async]]], IO[_coconut_typevar_A_0]]  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Par[_coconut_typevar_B_0]:  #38 (line in Coconut source)
        return Par(lambda forks: (fmap)(func, self.run(forks)))  #38 (line in Coconut source)


    @staticmethod  #40 (line in Coconut source)
    def __pure__(x: T.Any) -> Par[T.Any]:  #41 (line in Coconut source)
        return Par(lambda _: IO(lambda: x))  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __ap__(self, other: T.Any) -> Par[T.Any]:  #43 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda func: (fmap)(func, ((asTypeOf)(other, self))))  #44 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Par[_coconut_typevar_B_1]]) -> Par[_coconut_typevar_B_1]:  #46 (line in Coconut source)
        return Par(lambda forks: (bind)(self.run(forks), (lambda x: ((asTypeOf)(func(x), self)).run(forks))))  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #47 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields_IVar(_coconut.typing.Tuple['MVar[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #50 (line in Coconut source)
        __match_args__ = ('var',)  #50 (line in Coconut source)
        def __new__(cls, var: 'MVar[_coconut_typevar_A_1]'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def var(self) -> 'MVar[_coconut_typevar_A_1]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields_IVar(_coconut.typing.NamedTuple("IVar", [("var", 'MVar[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class IVar(_coconut_data_fields_IVar[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #50 (line in Coconut source)
    """
    data IVar a
    -- a variable that's filled once
    """  #54 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('var',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        var: MVar[_coconut_typevar_A_1]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #50 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #57 (line in Coconut source)

def _lift(action: IO[_coconut_typevar_A_2]) -> Par[_coconut_typevar_A_2]:  #57 (line in Coconut source)
    return Par(lambda _: action)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift)  #57 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #60 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def runPar(p: Par[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #60 (line in Coconut source)
    """
    runPar :: Par a -> a
    -- (an exception in any fork is raised here)
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runParIO(p))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPar)  #60 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def runParIO(p: Par[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #68 (line in Coconut source)
    """
    runParIO :: Par a -> IO a
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(newIORef([]), (lambda forks: (bind)(try_(p.run(forks)), (_coconut_partial(_finish, forks, []))))), _coconut_partial(either, throwIO, pure))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParIO)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _finish(forks: IORef, failures: T.List[T.Any], result: Either) -> IO[Either]:  #75 (line in Coconut source)
# (waits for all of the forks, and any that they start in the meantime)
    return _coconut_tail_call_of((bind))(atomicModifyIORef(forks, lambda started: ([], started)), (lambda started:  #77 (line in Coconut source)
        ((bind)(traverse(waitCatch, started),  #78 (line in Coconut source)
            (lambda results: _finish(forks, failures + [r for r in results if (isinstance)(r, Left)], result)))  #79 (line in Coconut source)
        if started  #81 (line in Coconut source)
        else pure(_coconut_iter_getitem((_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: failures), lambda: [result,])))), 0)))))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #75 (line in Coconut source)


def fork(p: Par[T.Any]) -> Par[Unit]:  #86 (line in Coconut source)
    """
    fork :: Par () -> Par ()
    """  #89 (line in Coconut source)
    return Par(lambda forks: mask(lambda _: (bind)(async_(p.run(forks)), (lambda a: atomicModifyIORef(forks, lambda others: (others + [a,], ()))))))  #90 (line in Coconut source)


#: new :: Par (IVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fork)  #86 (line in Coconut source)


new: Par[IVar[T.Any]] = _lift((fmap)(IVar, newEmptyMVar))  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def newFull(x: _coconut_typevar_A_5) -> Par[IVar[_coconut_typevar_A_5]]:  #97 (line in Coconut source)
    """
    newFull :: a -> Par (IVar a)
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_lift)((fmap)(IVar, newMVar(x)))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFull)  #97 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def get(ivar: IVar[_coconut_typevar_A_6]) -> Par[_coconut_typevar_A_6]:  #104 (line in Coconut source)
    """
    get :: IVar a -> Par a
    -- waits until ivar is full
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(_lift)(readMVar(ivar.var))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #104 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def put(ivar: IVar[_coconut_typevar_A_7], x: _coconut_typevar_A_7) -> Par[Unit]:  #112 (line in Coconut source)
    """
    put :: IVar a -> a -> Par ()
    -- an error if ivar is full already
    """  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def _coconut_lambda_0(ok: bool):  #117 (line in Coconut source)
        if ok:  #118 (line in Coconut source)
            return _coconut_tail_call_of(pure)(())  #118 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(ValueError("Control.Monad.Par.put: the IVar is already full"))  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"bool": lambda: bool})  #117 (line in Coconut source)



    return _coconut_tail_call_of(_lift)((bind)(tryPutMVar(ivar.var, x), (_coconut_lambda_0)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #112 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def spawn(p: Par[_coconut_typevar_A_8]) -> Par[IVar[_coconut_typevar_A_8]]:  #122 (line in Coconut source)
    """
    spawn :: Par a -> Par (IVar a)
    -- fork, with an IVar for the result
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of((bind))(new, (lambda ivar: (fmap)(lambda _: ivar, fork((bind)(p, _coconut_partial(put, ivar))))))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawn)  #122 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def spawnP(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_9]) -> Par[IVar[_coconut_typevar_A_9]]:  #130 (line in Coconut source)
    """
    spawnP :: a -> Par (IVar a)
    -- spawn, for a computation without effects (a thunk, since Python would
    --  evaluate anything else before calling this)
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(spawn)(_lift(IO(thunk)))  #136 (line in Coconut source)


# (Python is strict, so these are the same)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnP)  #130 (line in Coconut source)


newFull_ = newFull  #140 (line in Coconut source)
put_ = put  #141 (line in Coconut source)
spawn_ = spawn  #142 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def parMap(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> Par[T.Any]:  #145 (line in Coconut source)
    """
    parMap :: Traversable t => (a -> b) -> t a -> Par (t b)
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(parMapM)(lambda x: _lift(IO(lambda: func(x))), xs)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parMap)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def parMapM(func: _coconut.typing.Callable[[T.Any], Par[T.Any]], xs: T.Any) -> Par[T.Any]:  #152 (line in Coconut source)
    """
    parMapM :: Traversable t => (a -> Par b) -> t a -> Par (t b)
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of((bind))(traverse(_coconut_base_compose(func, (spawn, 0, False)), xs), (lambda ivars: traverse(get, ivars)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parMapM)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def parMapReduceRange(  #159 (line in Coconut source)
    threshold: int,  #160 (line in Coconut source)
    bounds: (_coconut.typing.Tuple[int, int]),  #161 (line in Coconut source)
    func: _coconut.typing.Callable[[int], Par[T.Any]],  #162 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], Par[T.Any]],  #163 (line in Coconut source)
    init: T.Any,  #164 (line in Coconut source)
    ) -> Par[T.Any]:  #165 (line in Coconut source)
    """
    parMapReduceRange :: InclusiveRange -> (Int -> Par a) -> (a -> a -> Par a) -> a -> Par a
    -- func of every int in bounds (inclusive), put together with combine;
    --  up to threshold of them are done in the same thread
    """  #170 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _coconut_where_go_0(low: int, high: int) -> Par[T.Any]:  #172 (line in Coconut source)
        if high - low < threshold:  #173 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(foldlM(lambda acc, i: (bind)(func(i), _coconut_partial(combine, acc)), init, range(low, high + 1)), _none)  #174 (line in Coconut source)
        middle = (low + high) // 2  #175 (line in Coconut source)
        return _coconut_tail_call_of((bind))(spawn(_coconut_where_go_0(low, middle)),  #176 (line in Coconut source)
            (lambda left: (bind)(_coconut_where_go_0(middle + 1, high), (lambda y: (bind)(get(left), (lambda x: combine(x, y)))))))  #177 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, {"int": lambda: int, "Par": lambda: Par, "T": lambda: T})  #172 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)(*bounds)  #171 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parMapReduceRange)  #159 (line in Coconut source)


_none: Par[None] = Par.__pure__(None)  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #181 (line in Coconut source)


__all__ = [  #184 (line in Coconut source)
    "Par",  #185 (line in Coconut source)
    "IVar",  #186 (line in Coconut source)
    "runPar",  #187 (line in Coconut source)
    "runParIO",  #188 (line in Coconut source)
    "fork",  #189 (line in Coconut source)
    "new",  #190 (line in Coconut source)
    "newFull",  #191 (line in Coconut source)
    "get",  #192 (line in Coconut source)
    "put",  #193 (line in Coconut source)
    "spawn",  #194 (line in Coconut source)
    "spawnP",  #195 (line in Coconut source)
    "newFull_",  #196 (line in Coconut source)
    "put_",  #197 (line in Coconut source)
    "spawn_",  #198 (line in Coconut source)
    "parMap",  #199 (line in Coconut source)
    "parMapM",  #200 (line in Coconut source)
    "parMapReduceRange"]  #201 (line in Coconut source)
