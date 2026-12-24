#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb1296fd7

# Compiled with Coconut version 3.4.0-post_dev37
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
the result doesn't depend on which thread runs first. If one of them raises an
exception, so does the whole computation, and get stops waiting for the others.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #21 (line in Coconut source)

from prelude.base.classes import Monadic  #23 (line in Coconut source)
from prelude.base.classes import asTypeOf  #23 (line in Coconut source)
from prelude.base.classes import fmap  #23 (line in Coconut source)
from prelude.base.classes import bind  #23 (line in Coconut source)
from prelude.base.classes import liftA2  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.io import IO  #24 (line in Coconut source)
from prelude.base.io import unIO  #24 (line in Coconut source)
from prelude.base.foldable import foldlM  #25 (line in Coconut source)
from prelude.base.foldable import traverse  #25 (line in Coconut source)
from prelude.base.types import Either  #26 (line in Coconut source)
from prelude.base.types import Left  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Unit  #26 (line in Coconut source)
from prelude.base.types import either  #26 (line in Coconut source)
from prelude.base.types import maybe  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.base.types import Right  #26 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #27 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #28 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #28 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #28 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newTMVarIO  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import readTMVar  #29 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryPutTMVar  #29 (line in Coconut source)
from prelude.Control.Exception import mask  #30 (line in Coconut source)
from prelude.Control.Exception import throwIO  #30 (line in Coconut source)
from prelude.Control.Exception import try_  #30 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #31 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #31 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #31 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #31 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #31 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #31 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #31 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #31 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #31 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #31 (line in Coconut source)
from prelude.Data.IORef import IORef  #43 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #43 (line in Coconut source)
from prelude.Data.IORef import newIORef  #43 (line in Coconut source)


class Forks(_coconut.typing.NamedTuple("Forks", [("started", 'IORef[T.List[Async]]'), ("failure", 'TVar[Maybe[Exception]]')])):  #46 (line in Coconut source)
    """The forks that nothing has waited for yet, and the first exception in any thread, if there was one."""  #47 (line in Coconut source)


    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('started', 'failure')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        started: IORef[T.List[Async]]  #46 (line in Coconut source)
        failure: TVar[Maybe[Exception]]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (started, failure,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('started', 'failure'))  #46 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #64 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields_Par(_coconut.typing.Tuple['_coconut.typing.Callable[[Forks], IO[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __match_args__ = ('run',)  #50 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[Forks], IO[_coconut_typevar_A_0]]'):  #50 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[Forks], IO[_coconut_typevar_A_0]]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields_Par(_coconut.typing.NamedTuple("Par", [("run", '_coconut.typing.Callable[[Forks], IO[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class Par(_coconut_data_fields_Par[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #50 (line in Coconut source)
    """
    data Par a
    -- run gets what all of the threads share
    """  #54 (line in Coconut source)

    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('run',)  #50 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        run: _coconut.typing.Callable[[Forks], IO[_coconut_typevar_A_0]]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Par[_coconut_typevar_B_0]:  #56 (line in Coconut source)
        return Par(lambda forks: (fmap)(func, self.run(forks)))  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    def __pure__(x: T.Any) -> Par[T.Any]:  #59 (line in Coconut source)
        return Par(lambda _: IO(lambda: x))  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __ap__(self, other: T.Any) -> Par[T.Any]:  #61 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda func: (fmap)(func, ((asTypeOf)(other, self))))  #62 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Par[_coconut_typevar_B_1]]) -> Par[_coconut_typevar_B_1]:  #64 (line in Coconut source)
        return Par(lambda forks: (bind)(self.run(forks), (lambda x: ((asTypeOf)(func(x), self)).run(forks))))  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #65 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #68 (line in Coconut source)
if TYPE_CHECKING:  #68 (line in Coconut source)
    class _coconut_data_fields_IVar(_coconut.typing.Tuple['TMVar[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #68 (line in Coconut source)
        __match_args__ = ('var',)  #68 (line in Coconut source)
        def __new__(cls, var: 'TMVar[_coconut_typevar_A_1]'):  #68 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def var(self) -> 'TMVar[_coconut_typevar_A_1]':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    class _coconut_data_fields_IVar(_coconut.typing.NamedTuple("IVar", [("var", 'TMVar[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #68 (line in Coconut source)
        __slots__ = ()  #68 (line in Coconut source)
class IVar(_coconut_data_fields_IVar[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #68 (line in Coconut source)
    """
    data IVar a
    -- a variable that's filled once
    """  #72 (line in Coconut source)


    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('var',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        var: TMVar[_coconut_typevar_A_1]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #68 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #75 (line in Coconut source)

def _lift(action: IO[_coconut_typevar_A_2]) -> Par[_coconut_typevar_A_2]:  #75 (line in Coconut source)
    return Par(lambda _: action)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift)  #75 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def runPar(p: Par[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #78 (line in Coconut source)
    """
    runPar :: Par a -> a
    -- (an exception in any fork is raised here)
    """  #82 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runParIO(p))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPar)  #78 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def runParIO(p: Par[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #86 (line in Coconut source)
    """
    runParIO :: Par a -> IO a
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftA2(Forks, newIORef([]), newTVarIO(nothing)),  #90 (line in Coconut source)
        (lambda forks: (bind)((bind)(_noting(forks, p), (_coconut_partial(_finish, forks))), _coconut_partial(either, throwIO, pure))))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParIO)  #86 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def _noting(forks: Forks, p: Par[_coconut_typevar_A_5]) -> IO[Either[Exception, _coconut_typevar_A_5]]:  #95 (line in Coconut source)
    """What p gives, or the exception that it raises, which is noted if it's the first."""  #96 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(p.run(forks)), _coconut_lambda_partial(either,  #97 (line in Coconut source)
        lambda err: (fmap)(const(Left(err)), atomically(modifyTVar(forks.failure, lambda first: (_coconut_op_U3c_U7c_U3e)(first, Just(err))))),  #98 (line in Coconut source)
        _coconut_base_compose(Right, (pure, 0, False))))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noting)  #95 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def _finish(forks: Forks, result: Either[Exception, _coconut_typevar_A_6]) -> IO[Either[Exception, _coconut_typevar_A_6]]:  #103 (line in Coconut source)
# (waits for all of the forks, and any that they start in the meantime)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            started = _coconut.typing.cast(_coconut.typing.Any, None)  #105 (line in Coconut source)
        else:  #105 (line in Coconut source)
            try: started = _coconut_lambda_locals_0['started'] if 'started' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #105 (line in Coconut source)
            except _coconut.NameError: pass  #105 (line in Coconut source)
        @_coconut_tco  #105 (line in Coconut source)
        def _coconut_lambda_0(first: Maybe[Exception]) -> Either[Exception, _coconut_typevar_A_6]:  #108 (line in Coconut source)
            return _coconut_tail_call_of(maybe)(result, Left, first)  #108 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #105 (line in Coconut source)
                lambda: {"Maybe": lambda: Maybe, "Exception": lambda: Exception, "Either": lambda: Either, "_coconut_typevar_A_6": lambda: _coconut_typevar_A_6})  #108 (line in Coconut source)



        return _coconut_lambda_0  #111 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomicModifyIORef(forks.started, lambda started: ([], started)),  #105 (line in Coconut source)
        (lambda started: (bind)(traverse(waitCatch, started), (lambda _: _finish(forks, result))) if started  #106 (line in Coconut source)
        else (fmap)((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: started, )))), readTVarIO(forks.failure))))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #103 (line in Coconut source)


def fork(p: Par[T.Any]) -> Par[Unit]:  #113 (line in Coconut source)
    """
    fork :: Par () -> Par ()
    """  #116 (line in Coconut source)
    return Par(lambda forks: mask(  #117 (line in Coconut source)
        lambda _: (bind)(async_(_noting(forks, p)), (lambda a: atomicModifyIORef(forks.started, lambda others: (others + [a,], ()))))))  #118 (line in Coconut source)


#: new :: Par (IVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fork)  #113 (line in Coconut source)


new: Par[IVar[T.Any]] = _lift((fmap)(IVar, newEmptyTMVarIO))  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def newFull(x: _coconut_typevar_A_7) -> Par[IVar[_coconut_typevar_A_7]]:  #126 (line in Coconut source)
    """
    newFull :: a -> Par (IVar a)
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_lift)((fmap)(IVar, newTMVarIO(x)))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFull)  #126 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #133 (line in Coconut source)

def get(ivar: IVar[_coconut_typevar_A_8]) -> Par[_coconut_typevar_A_8]:  #133 (line in Coconut source)
    """
    get :: IVar a -> Par a
    -- waits until ivar is full
    """  #137 (line in Coconut source)
    return Par(lambda forks: atomically((orElse)(readTMVar(ivar.var), _failure(forks))))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #133 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def _failure(forks: Forks) -> STM[T.Any]:  #141 (line in Coconut source)
# (what would have filled an IVar may not come, or not matter)
    return _coconut_tail_call_of((bind))(readTVar(forks.failure), _coconut_partial(maybe, retry, throwSTM))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #141 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #146 (line in Coconut source)

@_coconut_tco  #146 (line in Coconut source)
def put(ivar: IVar[_coconut_typevar_A_9], x: _coconut_typevar_A_9) -> Par[Unit]:  #146 (line in Coconut source)
    """
    put :: IVar a -> a -> Par ()
    -- an error if ivar is full already
    """  #150 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def _coconut_lambda_1(ok: bool):  #151 (line in Coconut source)
        if ok:  #152 (line in Coconut source)
            return _coconut_tail_call_of(pure)(())  #152 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(ValueError("Control.Monad.Par.put: the IVar is already full"))  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"bool": lambda: bool})  #151 (line in Coconut source)



    return _coconut_tail_call_of(_lift)((bind)(atomically(tryPutTMVar(ivar.var, x)), (_coconut_lambda_1)))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #146 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def spawn(p: Par[_coconut_typevar_A_10]) -> Par[IVar[_coconut_typevar_A_10]]:  #156 (line in Coconut source)
    """
    spawn :: Par a -> Par (IVar a)
    -- fork, with an IVar for the result
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of((bind))(new, (lambda ivar: (fmap)(lambda _: ivar, fork((bind)(p, _coconut_partial(put, ivar))))))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawn)  #156 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def spawnP(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_11]) -> Par[IVar[_coconut_typevar_A_11]]:  #164 (line in Coconut source)
    """
    spawnP :: a -> Par (IVar a)
    -- spawn, for a computation without effects (a thunk, since Python would
    --  evaluate anything else before calling this)
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(spawn)(_lift(IO(thunk)))  #170 (line in Coconut source)


# (Python is strict, so these are the same)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnP)  #164 (line in Coconut source)


newFull_ = newFull  #174 (line in Coconut source)
put_ = put  #175 (line in Coconut source)
spawn_ = spawn  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def parMap(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> Par[T.Any]:  #179 (line in Coconut source)
    """
    parMap :: Traversable t => (a -> b) -> t a -> Par (t b)
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(parMapM)(lambda x: _lift(IO(lambda: func(x))), xs)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parMap)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def parMapM(func: _coconut.typing.Callable[[T.Any], Par[T.Any]], xs: T.Any) -> Par[T.Any]:  #186 (line in Coconut source)
    """
    parMapM :: Traversable t => (a -> Par b) -> t a -> Par (t b)
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of((bind))(traverse(_coconut_base_compose(func, (spawn, 0, False)), xs), (lambda ivars: traverse(get, ivars)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parMapM)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def parMapReduceRange(  #193 (line in Coconut source)
    threshold: int,  #194 (line in Coconut source)
    bounds: (_coconut.typing.Tuple[int, int]),  #195 (line in Coconut source)
    func: _coconut.typing.Callable[[int], Par[T.Any]],  #196 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], Par[T.Any]],  #197 (line in Coconut source)
    init: T.Any,  #198 (line in Coconut source)
    ) -> Par[T.Any]:  #199 (line in Coconut source)
    """
    parMapReduceRange :: InclusiveRange -> (Int -> Par a) -> (a -> a -> Par a) -> a -> Par a
    -- func of every int in bounds (inclusive), put together with combine;
    --  up to threshold of them are done in the same thread
    """  #204 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def _coconut_where_go_0(low: int, high: int) -> Par[T.Any]:  #206 (line in Coconut source)
        if high - low < threshold:  #207 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(foldlM(lambda acc, i: (bind)(func(i), _coconut_partial(combine, acc)), init, range(low, high + 1)), _none)  #208 (line in Coconut source)
        middle = (low + high) // 2  #209 (line in Coconut source)
        return _coconut_tail_call_of((bind))(spawn(_coconut_where_go_0(low, middle)),  #210 (line in Coconut source)
            (lambda left: (bind)(_coconut_where_go_0(middle + 1, high), (lambda y: (bind)(get(left), (lambda x: combine(x, y)))))))  #211 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"int": lambda: int, "Par": lambda: Par, "T": lambda: T})  #206 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)(*bounds)  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parMapReduceRange)  #193 (line in Coconut source)


_none: Par[None] = Par.__pure__(None)  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)


__all__ = [  #218 (line in Coconut source)
    "Par",  #219 (line in Coconut source)
    "IVar",  #220 (line in Coconut source)
    "runPar",  #221 (line in Coconut source)
    "runParIO",  #222 (line in Coconut source)
    "fork",  #223 (line in Coconut source)
    "new",  #224 (line in Coconut source)
    "newFull",  #225 (line in Coconut source)
    "get",  #226 (line in Coconut source)
    "put",  #227 (line in Coconut source)
    "spawn",  #228 (line in Coconut source)
    "spawnP",  #229 (line in Coconut source)
    "newFull_",  #230 (line in Coconut source)
    "put_",  #231 (line in Coconut source)
    "spawn_",  #232 (line in Coconut source)
    "parMap",  #233 (line in Coconut source)
    "parMapM",  #234 (line in Coconut source)
    "parMapReduceRange"]  #235 (line in Coconut source)
