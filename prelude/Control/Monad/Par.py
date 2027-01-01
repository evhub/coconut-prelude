#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4abd541a

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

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
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #37 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #38 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #38 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newTMVarIO  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import readTMVar  #39 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryPutTMVar  #39 (line in Coconut source)
from prelude.Control.Exception import mask  #46 (line in Coconut source)
from prelude.Control.Exception import throwIO  #46 (line in Coconut source)
from prelude.Control.Exception import try_  #46 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #47 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #47 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #47 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #47 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #47 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #47 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #47 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #47 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #47 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #47 (line in Coconut source)
from prelude.Data.IORef import IORef  #59 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #59 (line in Coconut source)
from prelude.Data.IORef import newIORef  #59 (line in Coconut source)


class Forks(_coconut.NamedTuple("Forks", [("started", 'IORef[T.List[Async]]'), ("failure", 'TVar[Maybe[Exception]]')])):  #62 (line in Coconut source)
    """The forks that nothing has waited for yet, and the first exception in any thread, if there was one."""  #63 (line in Coconut source)


    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('started', 'failure')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        started: IORef[T.List[Async]]  #62 (line in Coconut source)
        failure: TVar[Maybe[Exception]]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (started, failure,) = _coconut.data_field_getters(2)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('started', 'failure'))  #62 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #82 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    class _coconut_data_fields_Par(_coconut.typing.Tuple['_coconut.typing.Callable[[Forks], IO[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
        __match_args__ = ('run',)  #66 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[Forks], IO[_coconut_typevar_A_0]]'):  #66 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[Forks], IO[_coconut_typevar_A_0]]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    class _coconut_data_fields_Par(_coconut.NamedTuple("Par", [("run", '_coconut.typing.Callable[[Forks], IO[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
        __slots__ = ()  #66 (line in Coconut source)
class Par(_coconut_data_fields_Par[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #66 (line in Coconut source)
    """
    data Par a
    -- run gets what all of the threads share
    """  #70 (line in Coconut source)

    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('run',)  #66 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        run: _coconut.typing.Callable[[Forks], IO[_coconut_typevar_A_0]]  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #66 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #66 (line in Coconut source)
        __iter_getitem__ = None  #66 (line in Coconut source)

    def __fmap__(  #72 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Par[_coconut_typevar_B_0]:  #73 (line in Coconut source)
        return Par(  #72 (line in Coconut source)
            lambda forks: (fmap)(func, self.run(forks)))  #73 (line in Coconut source)


    @staticmethod  #76 (line in Coconut source)
    def __pure__(x: T.Any) -> Par[T.Any]:  #77 (line in Coconut source)
        return Par(lambda _: IO(lambda: x))  #77 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def __ap__(self, other: T.Any) -> Par[T.Any]:  #79 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda func: (fmap)(func, ((asTypeOf)(other, self))))  #80 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Par[_coconut_typevar_B_1]]) -> Par[_coconut_typevar_B_1]:  #82 (line in Coconut source)
        return Par(lambda forks: (bind)(self.run(forks), (lambda x: ((asTypeOf)(func(x), self)).run(forks))))  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #83 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #86 (line in Coconut source)
if TYPE_CHECKING:  #86 (line in Coconut source)
    class _coconut_data_fields_IVar(_coconut.typing.Tuple['TMVar[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
        __match_args__ = ('var',)  #86 (line in Coconut source)
        def __new__(cls, var: 'TMVar[_coconut_typevar_A_1]'):  #86 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def var(self) -> 'TMVar[_coconut_typevar_A_1]':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    class _coconut_data_fields_IVar(_coconut.NamedTuple("IVar", [("var", 'TMVar[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
        __slots__ = ()  #86 (line in Coconut source)
class IVar(_coconut_data_fields_IVar[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
    """
    data IVar a
    -- a variable that's filled once
    """  #90 (line in Coconut source)


    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('var',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        var: TMVar[_coconut_typevar_A_1]  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #86 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #93 (line in Coconut source)

def _lift(action: IO[_coconut_typevar_A_2]) -> Par[_coconut_typevar_A_2]:  #93 (line in Coconut source)
    return Par(lambda _: action)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lift)  #93 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def runPar(p: Par[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #96 (line in Coconut source)
    """
    runPar :: Par a -> a
    -- (an exception in any fork is raised here)
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runParIO(p))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPar)  #96 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #104 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def runParIO(p: Par[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #104 (line in Coconut source)
    """
    runParIO :: Par a -> IO a
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftA2(Forks, newIORef([]), newTVarIO(nothing)),  #108 (line in Coconut source)
        (lambda forks: (bind)((bind)(_noting(forks, p), (_coconut_partial(_finish, forks))), _coconut_partial(either, throwIO, pure))))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParIO)  #104 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def _noting(forks: Forks, p: Par[_coconut_typevar_A_5]) -> IO[Either[Exception, _coconut_typevar_A_5]]:  #113 (line in Coconut source)
    """What p gives, or the exception that it raises, which is noted if it's the first."""  #114 (line in Coconut source)
    return _coconut_tail_call_of((bind))(try_(p.run(forks)), _coconut_lambda_partial(either,  #115 (line in Coconut source)
        lambda err:  #116 (line in Coconut source)
        (fmap)(const(Left(err)),  #118 (line in Coconut source)
        atomically(  #116 (line in Coconut source)
            modifyTVar(forks.failure, lambda first: (_coconut_op_U3c_U7c_U3e)(first, Just(err))))),  #117 (line in Coconut source)
        _coconut_base_compose(Right, (pure, 0, False))))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noting)  #113 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  # (waits for all of the forks, and any that they start in the meantime)  #124 (line in Coconut source)
def _finish(forks: Forks, result: Either[Exception, _coconut_typevar_A_6]) -> IO[Either[Exception, _coconut_typevar_A_6]]:  #123 (line in Coconut source)

    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #125 (line in Coconut source)
        if TYPE_CHECKING:  #125 (line in Coconut source)
            started = _coconut.typing.cast(_coconut.typing.Any, None)  #125 (line in Coconut source)
        else:  #125 (line in Coconut source)
            try: started = _coconut_lambda_locals_0['started'] if 'started' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #125 (line in Coconut source)
            except _coconut.NameError: pass  #125 (line in Coconut source)
        @_coconut_tco  #125 (line in Coconut source)
        def _coconut_lambda_0(first: Maybe[Exception]) -> Either[Exception, _coconut_typevar_A_6]:  #130 (line in Coconut source)
            return _coconut_tail_call_of(maybe)(  #130 (line in Coconut source)
                            result, Left, first)  #131 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #125 (line in Coconut source)
                    lambda: {"Maybe": lambda: Maybe, "Exception": lambda: Exception, "Either": lambda: Either, "_coconut_typevar_A_6": lambda: _coconut_typevar_A_6})  #130 (line in Coconut source)




        return _coconut_lambda_0  #125 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomicModifyIORef(forks.started, lambda started: ([], started)),  #125 (line in Coconut source)
        (lambda started: (bind)(traverse(waitCatch, started), (lambda _: _finish(forks, result)))  #126 (line in Coconut source)
        if started  #127 (line in Coconut source)
        else (fmap)((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: started, )))), readTVarIO(forks.failure))))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finish)  #123 (line in Coconut source)


def fork(p: Par[T.Any]) -> Par[Unit]:  #138 (line in Coconut source)
    """
    fork :: Par () -> Par ()
    """  #141 (line in Coconut source)
    return Par(lambda forks: mask(  #142 (line in Coconut source)
        lambda _: (bind)(async_(_noting(forks, p)),  #143 (line in Coconut source)
            (lambda a: atomicModifyIORef(forks.started, lambda others: (others + [a,], ()))))))  #144 (line in Coconut source)


#: new :: Par (IVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fork)  #138 (line in Coconut source)


new: Par[IVar[T.Any]] = _lift((fmap)(IVar, newEmptyTMVarIO))  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def newFull(x: _coconut_typevar_A_7) -> Par[IVar[_coconut_typevar_A_7]]:  #153 (line in Coconut source)
    """
    newFull :: a -> Par (IVar a)
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_lift)((fmap)(IVar, newTMVarIO(x)))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFull)  #153 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #160 (line in Coconut source)

def get(ivar: IVar[_coconut_typevar_A_8]) -> Par[_coconut_typevar_A_8]:  #160 (line in Coconut source)
    """
    get :: IVar a -> Par a
    -- waits until ivar is full
    """  #164 (line in Coconut source)
    return Par(lambda forks: atomically((orElse)(readTMVar(ivar.var), _failure(forks))))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #160 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _failure(forks: Forks) -> STM[T.Any]:  #168 (line in Coconut source)
    # (what would have filled an IVar may not come, or not matter)
    return _coconut_tail_call_of((bind))(readTVar(forks.failure), _coconut_partial(maybe, retry, throwSTM))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #168 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def put(ivar: IVar[_coconut_typevar_A_9], x: _coconut_typevar_A_9) -> Par[Unit]:  #173 (line in Coconut source)
    """
    put :: IVar a -> a -> Par ()
    -- an error if ivar is full already
    """  #177 (line in Coconut source)
    @_coconut_tco  #178 (line in Coconut source)
    def _coconut_lambda_1(ok: bool):  #178 (line in Coconut source)
        if ok:  #179 (line in Coconut source)
            return _coconut_tail_call_of(pure)(())  #179 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(  #179 (line in Coconut source)
                ValueError("Control.Monad.Par.put: the IVar is already full"))  #180 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"bool": lambda: bool})  #178 (line in Coconut source)



    return _coconut_tail_call_of(_lift)((bind)(atomically(tryPutTMVar(ivar.var, x)), (_coconut_lambda_1)))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #173 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def spawn(p: Par[_coconut_typevar_A_10]) -> Par[IVar[_coconut_typevar_A_10]]:  #185 (line in Coconut source)
    """
    spawn :: Par a -> Par (IVar a)
    -- fork, with an IVar for the result
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of((bind))(new, (lambda ivar: (fmap)(lambda _: ivar, fork((bind)(p, _coconut_partial(put, ivar))))))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawn)  #185 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def spawnP(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_11]) -> Par[IVar[_coconut_typevar_A_11]]:  #193 (line in Coconut source)
    """
    spawnP :: a -> Par (IVar a)
    -- spawn, for a computation without effects (a thunk, since Python would
    --  evaluate anything else before calling this)
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(spawn)(_lift(IO(thunk)))  #199 (line in Coconut source)


# (Python is strict, so these are the same)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(spawnP)  #193 (line in Coconut source)


newFull_ = newFull  #203 (line in Coconut source)
put_ = put  #204 (line in Coconut source)
spawn_ = spawn  #205 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def parMap(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> Par[T.Any]:  #208 (line in Coconut source)
    """
    parMap :: Traversable t => (a -> b) -> t a -> Par (t b)
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(parMapM)(lambda x: _lift(IO(lambda: func(x))), xs)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parMap)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def parMapM(func: _coconut.typing.Callable[[T.Any], Par[T.Any]], xs: T.Any) -> Par[T.Any]:  #215 (line in Coconut source)
    """
    parMapM :: Traversable t => (a -> Par b) -> t a -> Par (t b)
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of((bind))(traverse(_coconut_base_compose(func, (spawn, 0, False)), xs), (lambda ivars: traverse(get, ivars)))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parMapM)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def parMapReduceRange(  #222 (line in Coconut source)
    threshold: int,  #223 (line in Coconut source)
    bounds: (_coconut.typing.Tuple[int, int]),  #224 (line in Coconut source)
    func: _coconut.typing.Callable[[int], Par[T.Any]],  #225 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], Par[T.Any]],  #226 (line in Coconut source)
    init: T.Any  #227 (line in Coconut source)
    ) -> Par[T.Any]:  #228 (line in Coconut source)
    """
    parMapReduceRange :: InclusiveRange -> (Int -> Par a) -> (a -> a -> Par a) -> a -> Par a
    -- func of every int in bounds (inclusive), put together with combine;
    --  up to threshold of them are done in the same thread
    """  #233 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    def _coconut_where_go_0(low: int, high: int) -> Par[T.Any]:  #235 (line in Coconut source)
        if high - low < threshold:  #236 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(  #237 (line in Coconut source)
                foldlM(  #238 (line in Coconut source)
                    lambda acc, i: (bind)(func(i), _coconut_partial(combine, acc)),  #239 (line in Coconut source)
                    init,  #240 (line in Coconut source)
                    range(low, high + 1)),  #241 (line in Coconut source)
                _none)  #243 (line in Coconut source)
        middle = (low + high) // 2  #245 (line in Coconut source)
        return _coconut_tail_call_of((bind))(spawn(_coconut_where_go_0(low, middle)),  #246 (line in Coconut source)
            (lambda left: (bind)(_coconut_where_go_0(middle + 1, high),  #247 (line in Coconut source)
                (lambda y: (bind)(get(left), (lambda x: combine(x, y)))))))  #248 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_0, None, lambda: {"int": lambda: int, "Par": lambda: Par, "T": lambda: T})  #235 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_0)(*bounds)  #234 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parMapReduceRange)  #222 (line in Coconut source)


_none: Par[None] = Par.__pure__(None)  #253 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #253 (line in Coconut source)


__all__ = [  #256 (line in Coconut source)
    "Par",  #257 (line in Coconut source)
    "IVar",  #258 (line in Coconut source)
    "runPar",  #259 (line in Coconut source)
    "runParIO",  #260 (line in Coconut source)
    "fork",  #261 (line in Coconut source)
    "new",  #262 (line in Coconut source)
    "newFull",  #263 (line in Coconut source)
    "get",  #264 (line in Coconut source)
    "put",  #265 (line in Coconut source)
    "spawn",  #266 (line in Coconut source)
    "spawnP",  #267 (line in Coconut source)
    "newFull_",  #268 (line in Coconut source)
    "put_",  #269 (line in Coconut source)
    "spawn_",  #270 (line in Coconut source)
    "parMap",  #271 (line in Coconut source)
    "parMapM",  #272 (line in Coconut source)
    "parMapReduceRange"]  #273 (line in Coconut source)
