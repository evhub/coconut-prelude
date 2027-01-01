#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x33b7dad5

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Distributed/Process/Async.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Distributed.Process.Async (the distributed-process-async package):
processes that work something out, and what they gave.

    from prelude import do, pure
    from prelude.Control.Distributed.Process import expect, NodeId, Process, send
    from prelude.Control.Distributed.Process.Async import (
        async_, AsyncDone, asyncWorker, remoteTask, task, waitBoth,
    )
    from prelude.Control.Distributed.Process.Closure import mkClosure, remotable

    @remotable
    def count(n: int) -> Process[int] = Process.__pure__(n + 1)

    @do
    async def both(nid: NodeId) -> Process[int]:
        there = await async_(remoteTask(nid, mkClosure(count)(1)))
        here = await async_(task(expect(int)))
        await send(asyncWorker(here), 2)
        a, b = await waitBoth(there, here)
        return pure(a.x + b.x if a `isinstance` AsyncDone and b `isinstance` AsyncDone else -1)

What there is to wait for is AsyncDone(x), or says why there isn't an x.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)

from prelude.base.classes import pure  #28 (line in Coconut source)
from prelude.base.do_notation import do  #29 (line in Coconut source)
from prelude.base.foldable import mapM_  #30 (line in Coconut source)
from prelude.base.types import Either  #31 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import Left  #31 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.base.types import Right  #31 (line in Coconut source)
from prelude.base.types import Unit  #31 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  #32 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  #32 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import readTMVar  #32 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import takeTMVar  #32 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #32 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryPutTMVar  #32 (line in Coconut source)
from prelude.Control.Distributed.Process import call  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import Closure  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import DiedReason  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import exit  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import finally_  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import getSelfPid  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import kill  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import liftIO  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import match  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import matchIf  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import matchSTM  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import monitor  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import MonitorRef  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import NodeId  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessId  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessMonitorNotification  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import receiveTimeout  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import receiveWait  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import send  #35 (line in Coconut source)
from prelude.Control.Distributed.Process import spawnLocal  #35 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #58 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #58 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #58 (line in Coconut source)

if TYPE_CHECKING:  #60 (line in Coconut source)
    AsyncRef = _coconut.TypeAliasType("AsyncRef", 'ProcessId')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    AsyncRef = _coconut_type_alias('AsyncRef', 'ProcessId', _coconut.globals())  #60 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #74 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_AsyncResult: 'AsyncResult[_coconut.typing.Any]'  #63 (line in Coconut source)
class _coconut_union_AsyncResult(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #63 (line in Coconut source)
    """
    data AsyncResult a = AsyncDone a | AsyncFailed DiedReason | AsyncLinkFailed DiedReason | AsyncCancelled | AsyncPending
    """  #66 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AsyncResult[_coconut.typing.Any]], ...]]'  #63 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AsyncResult[_coconut.typing.Any]]]'  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        _coconut_union_variants = ('AsyncDone', 'AsyncFailed', 'AsyncLinkFailed', 'AsyncCancelled', 'AsyncPending')  #63 (line in Coconut source)

    if TYPE_CHECKING:  #74 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[AsyncDone[_coconut_typevar_A_0], AsyncFailed[_coconut_typevar_A_0], AsyncLinkFailed[_coconut_typevar_A_0], AsyncCancelled[_coconut_typevar_A_0], AsyncPending[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> AsyncResult[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)

            if _coconut.isinstance(self, AsyncDone):  #76 (line in Coconut source)
                x = self.x  #76 (line in Coconut source)
                return AsyncDone(func(x))  #76 (line in Coconut source)
            other = self  #77 (line in Coconut source)
            return T.cast(T.Any, other)  #77 (line in Coconut source)


    else:  #74 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #74 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #74 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #74 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
            if not _coconut_match_check_0:  #76 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #76 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #76 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, AsyncDone):  #76 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is AsyncDone and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, AsyncDone, 'AsyncDone', 1)  #76 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #76 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #76 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_0 = True  #76 (line in Coconut source)
                if _coconut_match_check_0:  #76 (line in Coconut source)
                    x = _coconut_match_set_name_x  #76 (line in Coconut source)
                    func = _coconut_match_set_name_func  #76 (line in Coconut source)

                    return AsyncDone(func(x))  #76 (line in Coconut source)

            if not _coconut_match_check_0:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("other" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_args[0]  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_0 = True  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    other = _coconut_match_set_name_other  #77 (line in Coconut source)

                    return T.cast(T.Any, other)  #77 (line in Coconut source)



            if _coconut_match_check_0 is False:  #74 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #63 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AsyncResult = _coconut.class_named(_coconut_py_str('AsyncResult'))(_coconut_union_AsyncResult)  #63 (line in Coconut source)
if TYPE_CHECKING:  #67 (line in Coconut source)
    class _coconut_data_fields_AsyncDone(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #67 (line in Coconut source)
        __match_args__ = ('x',)  #67 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #67 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    class _coconut_data_fields_AsyncDone(_coconut.NamedTuple("AsyncDone", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #67 (line in Coconut source)
        __slots__ = ()  #67 (line in Coconut source)
class AsyncDone(_coconut_union_AsyncResult[_coconut_typevar_A_0], _coconut_data_fields_AsyncDone[_coconut_typevar_A_0], _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('x',)  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        x: _coconut_typevar_A_0  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #67 (line in Coconut source)
if TYPE_CHECKING:  #68 (line in Coconut source)
    class _coconut_data_fields_AsyncFailed(_coconut.typing.Tuple['DiedReason'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #68 (line in Coconut source)
        __match_args__ = ('reason',)  #68 (line in Coconut source)
        def __new__(cls, reason: 'DiedReason') -> 'AsyncFailed[_coconut.typing.Any]':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
        @_coconut.property  #68 (line in Coconut source)
        def reason(self) -> 'DiedReason':  #68 (line in Coconut source)
            raise _coconut.NotImplementedError()  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    class _coconut_data_fields_AsyncFailed(_coconut.NamedTuple("AsyncFailed", [("reason", 'DiedReason')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #68 (line in Coconut source)
        __slots__ = ()  #68 (line in Coconut source)
class AsyncFailed(_coconut_union_AsyncResult[_coconut_typevar_A_0], _coconut_data_fields_AsyncFailed[_coconut_typevar_A_0], _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('reason',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        reason: DiedReason  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #68 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    class _coconut_data_fields_AsyncLinkFailed(_coconut.typing.Tuple['DiedReason'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #69 (line in Coconut source)
        __match_args__ = ('reason',)  #69 (line in Coconut source)
        def __new__(cls, reason: 'DiedReason') -> 'AsyncLinkFailed[_coconut.typing.Any]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def reason(self) -> 'DiedReason':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    class _coconut_data_fields_AsyncLinkFailed(_coconut.NamedTuple("AsyncLinkFailed", [("reason", 'DiedReason')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #69 (line in Coconut source)
        __slots__ = ()  #69 (line in Coconut source)
class AsyncLinkFailed(_coconut_union_AsyncResult[_coconut_typevar_A_0], _coconut_data_fields_AsyncLinkFailed[_coconut_typevar_A_0], _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('reason',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        reason: DiedReason  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reason,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reason',))  #69 (line in Coconut source)
class AsyncCancelled(_coconut_union_AsyncResult[_coconut_typevar_A_0], _coconut.collections.namedtuple("AsyncCancelled", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

class AsyncPending(_coconut_union_AsyncResult[_coconut_typevar_A_0], _coconut.collections.namedtuple("AsyncPending", ()), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    AsyncResult: _coconut.typing.TypeAlias = _coconut.typing.Union[AsyncDone[_coconut_typevar_A_0], AsyncFailed[_coconut_typevar_A_0], AsyncLinkFailed[_coconut_typevar_A_0], AsyncCancelled[_coconut_typevar_A_0], AsyncPending[_coconut_typevar_A_0]]  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    _coconut_union_AsyncResult.__union_variants__ = (AsyncDone, AsyncFailed, AsyncLinkFailed, AsyncCancelled, AsyncPending)  #63 (line in Coconut source)
    _coconut_union_AsyncResult.__union__ = _coconut_union_AsyncResult  #63 (line in Coconut source)
    AsyncResult = _coconut_union_AsyncResult  #63 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #89 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.typing.Tuple['ProcessId', 'ProcessId', 'STM[AsyncResult[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
        __match_args__ = ('asyncWorker', 'asyncMonitor', 'asyncWait')  #80 (line in Coconut source)
        def __new__(cls,  #80 (line in Coconut source)
            asyncWorker: 'ProcessId',  #81 (line in Coconut source)
            asyncMonitor: 'ProcessId',  #82 (line in Coconut source)
            asyncWait: 'STM[AsyncResult[_coconut_typevar_A_1]]'):  #83 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def asyncWorker(self) -> 'ProcessId':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def asyncMonitor(self) -> 'ProcessId':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def asyncWait(self) -> 'STM[AsyncResult[_coconut_typevar_A_1]]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_Async(_coconut.NamedTuple("Async", [("asyncWorker", 'ProcessId'), ("asyncMonitor", 'ProcessId'), ("asyncWait", 'STM[AsyncResult[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
class Async(_coconut_data_fields_Async[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
    """
    data Async a
    """  #87 (line in Coconut source)

    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('asyncWorker', 'asyncMonitor', 'asyncWait')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        asyncWorker: ProcessId  #80 (line in Coconut source)
        asyncMonitor: ProcessId  #80 (line in Coconut source)
        asyncWait: STM[AsyncResult[_coconut_typevar_A_1]]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (asyncWorker, asyncMonitor, asyncWait,) = _coconut.data_field_getters(3)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Async[_coconut_typevar_B_1]:  #89 (line in Coconut source)
        return Async(  #89 (line in Coconut source)
            self.asyncWorker,  #90 (line in Coconut source)
            self.asyncMonitor,  #91 (line in Coconut source)
            self.asyncWait.__fmap__(_coconut.operator.methodcaller("__fmap__", func)))  #92 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #95 (line in Coconut source)
        return (_coconut.isinstance)(other, Async) and self.asyncMonitor == other.asyncMonitor  #96 (line in Coconut source)


    def __hash__(self) -> int:  #98 (line in Coconut source)
        return hash(self.asyncMonitor)  #98 (line in Coconut source)


    def __repr__(self) -> str:  #100 (line in Coconut source)
        return f"<Async {self.asyncWorker.__show__()}>"  #100 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('asyncWorker', 'asyncMonitor', 'asyncWait'))  #100 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #103 (line in Coconut source)
if TYPE_CHECKING:  #103 (line in Coconut source)
    class _coconut_data_fields_AsyncTask(_coconut.typing.Tuple['Process[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #103 (line in Coconut source)
        __match_args__ = ('asyncTask',)  #103 (line in Coconut source)
        def __new__(cls, asyncTask: 'Process[_coconut_typevar_A_2]'):  #103 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #103 (line in Coconut source)
        @_coconut.property  #103 (line in Coconut source)
        def asyncTask(self) -> 'Process[_coconut_typevar_A_2]':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    class _coconut_data_fields_AsyncTask(_coconut.NamedTuple("AsyncTask", [("asyncTask", 'Process[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #103 (line in Coconut source)
        __slots__ = ()  #103 (line in Coconut source)
class AsyncTask(_coconut_data_fields_AsyncTask[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #103 (line in Coconut source)
    """
    data AsyncTask a
    """  #106 (line in Coconut source)


    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('asyncTask',)  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        asyncTask: Process[_coconut_typevar_A_2]  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (asyncTask,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('asyncTask',))  #103 (line in Coconut source)

class _CancelWait(_coconut.collections.namedtuple("_CancelWait", ())):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ()  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #112 (line in Coconut source)

def task(proc: Process[_coconut_typevar_A_3]) -> AsyncTask[_coconut_typevar_A_3]:  #112 (line in Coconut source)
    """
    task :: Process a -> AsyncTask a
    -- something to do on this node
    """  #116 (line in Coconut source)
    return AsyncTask(proc)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(task)  #112 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #120 (line in Coconut source)

def remoteTask(nid: NodeId, proc: Closure[Process[_coconut_typevar_A_4]]) -> AsyncTask[_coconut_typevar_A_4]:  #120 (line in Coconut source)
    """
    remoteTask :: Static (SerializableDict a) -> NodeId -> Closure (Process a) -> AsyncTask a
    -- something to do on another one
    """  #124 (line in Coconut source)
    return AsyncTask(call(nid, proc))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(remoteTask)  #120 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #128 (line in Coconut source)

@_coconut_tco  #132 (line in Coconut source)
def async_(todo: AsyncTask[_coconut_typevar_A_5]) -> Process[Async[_coconut_typevar_A_5]]:  #128 (line in Coconut source)
    """
    async :: Serializable a => AsyncTask a -> Process (Async a)
    -- (async is a keyword here)
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(_async)(False, todo)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(async_)  #128 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def asyncLinked(todo: AsyncTask[_coconut_typevar_A_6]) -> Process[Async[_coconut_typevar_A_6]]:  #136 (line in Coconut source)
    """
    asyncLinked :: Serializable a => AsyncTask a -> Process (Async a)
    -- one that's stopped if this process ends
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(_async)(True, todo)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncLinked)  #136 (line in Coconut source)


@do  #144 (line in Coconut source)
@_coconut_lazy_annotated  #145 (line in Coconut source)
async def _async(linked: bool, todo: AsyncTask[T.Any]) -> Process[Async[T.Any]]:  #145 (line in Coconut source)
    root = await getSelfPid  #146 (line in Coconut source)
    result: TMVar[AsyncResult[T.Any]] = await liftIO(newEmptyTMVarIO)  #147 (line in Coconut source)
    start: TMVar[Unit] = await liftIO(newEmptyTMVarIO)  #148 (line in Coconut source)
    started: TMVar[ProcessId] = await liftIO(newEmptyTMVarIO)  #149 (line in Coconut source)
    guard = await spawnLocal(_guard(  #150 (line in Coconut source)
        Just(root) if linked else nothing,  #151 (line in Coconut source)
        liftIO(atomically(takeTMVar(start))).__bind__(lambda _: todo.asyncTask).__bind__(  #152 (line in Coconut source)
            lambda x: liftIO(atomically(putTMVar(result, AsyncDone(x))))),  #153 (line in Coconut source)
        started,  #155 (line in Coconut source)
        result))  #156 (line in Coconut source)
    worker = await liftIO(atomically(takeTMVar(started)))  #158 (line in Coconut source)
    await liftIO(atomically(putTMVar(start, ())))  #159 (line in Coconut source)
    return pure(Async(worker, guard, readTMVar(result)))  #160 (line in Coconut source)



@do  #163 (line in Coconut source)
@_coconut_lazy_annotated  #164 (line in Coconut source)
async def _guard(  #164 (line in Coconut source)
    root: Maybe[ProcessId],  #165 (line in Coconut source)
    work: Process[Unit],  #166 (line in Coconut source)
    started: TMVar[ProcessId],  #167 (line in Coconut source)
    result: TMVar[AsyncResult[T.Any]]  #168 (line in Coconut source)
    ) -> Process[Unit]:  #169 (line in Coconut source)
    """Start a worker, and see how it ends."""  #170 (line in Coconut source)
    if (isinstance)(root, Just):  #171 (line in Coconut source)
        await monitor(root.x)  #172 (line in Coconut source)
    worker = await spawnLocal(work)  #173 (line in Coconut source)
    theirs = await monitor(worker)  #174 (line in Coconut source)
    # (nothing ends before it's being watched)
    await liftIO(atomically(putTMVar(started, worker)))  #176 (line in Coconut source)
    ended = await receiveWait([  #177 (line in Coconut source)
        match(_CancelWait, lambda _: pure(nothing)),  #178 (line in Coconut source)
        match(ProcessMonitorNotification, lambda gone: pure(Just(gone)))])  #179 (line in Coconut source)
    outcome: AsyncResult[T.Any] = (  #181 (line in Coconut source)
        AsyncCancelled() if not (isinstance)(ended, Just)  #182 (line in Coconut source)
        else AsyncFailed(ended.x.reason) if ended.x.ref == theirs  #183 (line in Coconut source)
        else AsyncLinkFailed(ended.x.reason))  #184 (line in Coconut source)
    if not (_coconut.isinstance)(outcome, AsyncFailed):  #186 (line in Coconut source)
        await kill(  #187 (line in Coconut source)
            worker, "cancel" if (_coconut.isinstance)(outcome, AsyncCancelled) else "linkFailed")  #188 (line in Coconut source)
        await receiveWait([matchIf(  #190 (line in Coconut source)
            ProcessMonitorNotification, lambda gone: gone.ref == theirs, lambda _: pure(())),])  #191 (line in Coconut source)
    # (if it's done, there's something already)
    return liftIO(atomically(tryPutTMVar(result, outcome))).__fmap__(const(()))  #194 (line in Coconut source)



@_coconut_tco  #197 (line in Coconut source)
def monitorAsync(work: Async[T.Any]) -> Process[MonitorRef]:  #197 (line in Coconut source)
    """
    monitorAsync :: Async a -> Process MonitorRef
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(monitor)(work.asyncWorker)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(monitorAsync)  #197 (line in Coconut source)


def asyncWorker(work: Async[T.Any]) -> ProcessId:  #204 (line in Coconut source)
    """
    asyncWorker :: Async a -> ProcessId
    """  #207 (line in Coconut source)
    return work.asyncWorker  #208 (line in Coconut source)


# Asking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asyncWorker)  #204 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #214 (line in Coconut source)

def waitSTM(work: Async[_coconut_typevar_A_7]) -> STM[AsyncResult[_coconut_typevar_A_7]]:  #214 (line in Coconut source)
    """
    waitSTM :: Async a -> STM (AsyncResult a)
    """  #217 (line in Coconut source)
    return work.asyncWait  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitSTM)  #214 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def pollSTM(work: Async[_coconut_typevar_A_8]) -> STM[Maybe[AsyncResult[_coconut_typevar_A_8]]]:  #221 (line in Coconut source)
    """
    pollSTM :: Async a -> STM (Maybe (AsyncResult a))
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(work.asyncWait.__fmap__(Just).__alt__)(STM.__pure__(nothing))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pollSTM)  #221 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def poll(work: Async[_coconut_typevar_A_9]) -> Process[AsyncResult[_coconut_typevar_A_9]]:  #228 (line in Coconut source)
    """
    poll :: Serializable a => Async a -> Process (AsyncResult a)
    -- AsyncPending if it isn't done
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(check(work).__fmap__)(lambda found: found.x if (isinstance)(found, Just) else AsyncPending())  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(poll)  #228 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def check(work: Async[_coconut_typevar_A_10]) -> Process[Maybe[AsyncResult[_coconut_typevar_A_10]]]:  #236 (line in Coconut source)
    """
    check :: Serializable a => Async a -> Process (Maybe (AsyncResult a))
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(_atomically)(pollSTM(work))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #236 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def _atomically(stm: STM[_coconut_typevar_A_11]) -> Process[_coconut_typevar_A_11]:  #243 (line in Coconut source)
    return _coconut_tail_call_of(Process.resolve)(liftIO(atomically(stm)))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atomically)  #243 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def wait(work: Async[_coconut_typevar_A_12]) -> Process[AsyncResult[_coconut_typevar_A_12]]:  #246 (line in Coconut source)
    """
    wait :: Async a -> Process (AsyncResult a)
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(_atomically)(work.asyncWait)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #246 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def waitTimeout(us: int, work: Async[_coconut_typevar_A_13]) -> Process[Maybe[AsyncResult[_coconut_typevar_A_13]]]:  #253 (line in Coconut source)
    """
    waitTimeout :: Serializable a => Int -> Async a -> Process (Maybe (AsyncResult a))
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(receiveTimeout)(us, [matchSTM(work.asyncWait, pure),])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitTimeout)  #253 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def waitCheckTimeout(us: int, work: Async[_coconut_typevar_A_14]) -> Process[AsyncResult[_coconut_typevar_A_14]]:  #260 (line in Coconut source)
    """
    waitCheckTimeout :: Serializable a => Int -> Async a -> Process (AsyncResult a)
    -- AsyncPending if that's not enough
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(waitTimeout(us, work).__fmap__)(  #265 (line in Coconut source)
        lambda found: found.x if (isinstance)(found, Just) else AsyncPending())  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCheckTimeout)  #260 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def waitCancelTimeout(us: int, work: Async[_coconut_typevar_A_15]) -> Process[AsyncResult[_coconut_typevar_A_15]]:  #270 (line in Coconut source)
    """
    waitCancelTimeout :: Serializable a => Int -> Async a -> Process (AsyncResult a)
    -- cancels it if that's not enough
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(waitTimeout(us, work).__bind__)(  #275 (line in Coconut source)
        lambda found: pure(found.x) if (isinstance)(found, Just) else cancelWait(work))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCancelTimeout)  #270 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #280 (line in Coconut source)

def waitAnySTM(works: _coconut.typing.Sequence[Async[_coconut_typevar_A_16]]) -> STM[(_coconut.typing.Tuple[Async[_coconut_typevar_A_16], AsyncResult[_coconut_typevar_A_16]])]:  #280 (line in Coconut source)
    """
    waitAnySTM :: [Async a] -> STM (Async a, AsyncResult a)
    -- (in IO, in Haskell)
    """  #284 (line in Coconut source)
    return reduce(  #285 (line in Coconut source)
        (lambda x, y: x.__alt__(y)),  #286 (line in Coconut source)
        [work.asyncWait.__fmap__(_coconut_partial(_with, work)) for work in works],  #287 (line in Coconut source)
        T.cast(STM[T.Any], retry))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnySTM)  #280 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #292 (line in Coconut source)

def _with(x: _coconut_typevar_A_17, y: _coconut_typevar_B_2) -> (_coconut.typing.Tuple[_coconut_typevar_A_17, _coconut_typevar_B_2]):  #292 (line in Coconut source)
    return (x, y)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #292 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def waitAny(works: _coconut.typing.Sequence[Async[_coconut_typevar_A_18]]) -> Process[(_coconut.typing.Tuple[Async[_coconut_typevar_A_18], AsyncResult[_coconut_typevar_A_18]])]:  #295 (line in Coconut source)
    """
    waitAny :: Serializable a => [Async a] -> Process (Async a, AsyncResult a)
    -- the first that's done
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(_atomically)(waitAnySTM(works))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAny)  #295 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def waitAnyTimeout(us: int, works: _coconut.typing.Sequence[Async[_coconut_typevar_A_19]]) -> Process[Maybe[AsyncResult[_coconut_typevar_A_19]]]:  #303 (line in Coconut source)
    """
    waitAnyTimeout :: Serializable a => Int -> [Async a] -> Process (Maybe (AsyncResult a))
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(receiveTimeout)(us, [matchSTM(waitAnySTM(works), lambda found: pure(found[1])),])  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyTimeout)  #303 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #310 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def waitAnyCancel(works: _coconut.typing.Sequence[Async[_coconut_typevar_A_20]]) -> Process[(_coconut.typing.Tuple[Async[_coconut_typevar_A_20], AsyncResult[_coconut_typevar_A_20]])]:  #310 (line in Coconut source)
    """
    waitAnyCancel :: Serializable a => [Async a] -> Process (Async a, AsyncResult a)
    -- and cancels the others
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of((finally_))(waitAny(works), mapM_(cancel, works))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCancel)  #310 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #318 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def waitEither(  #318 (line in Coconut source)
    left: Async[_coconut_typevar_A_21],  #319 (line in Coconut source)
    right: Async[_coconut_typevar_B_3]  #320 (line in Coconut source)
    ) -> Process[Either[AsyncResult[_coconut_typevar_A_21], AsyncResult[_coconut_typevar_B_3]]]:  #321 (line in Coconut source)
    """
    waitEither :: Async a -> Async b -> Process (Either (AsyncResult a) (AsyncResult b))
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(_atomically)(left.asyncWait.__fmap__(Left).__alt__(right.asyncWait.__fmap__(Right)))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither)  #318 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def waitEither_(left: Async[T.Any], right: Async[T.Any]) -> Process[Unit]:  #328 (line in Coconut source)
    """
    waitEither_ :: Async a -> Async b -> Process ()
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(waitEither(left, right).__fmap__)(const(()))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither_)  #328 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #335 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def waitBoth(  #335 (line in Coconut source)
    left: Async[_coconut_typevar_A_22],  #336 (line in Coconut source)
    right: Async[_coconut_typevar_B_4]  #337 (line in Coconut source)
    ) -> Process[(_coconut.typing.Tuple[AsyncResult[_coconut_typevar_A_22], AsyncResult[_coconut_typevar_B_4]])]:  #338 (line in Coconut source)
    """
    waitBoth :: Async a -> Async b -> Process (AsyncResult a, AsyncResult b)
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(_atomically)(left.asyncWait.__bind__(  #342 (line in Coconut source)
        lambda x: right.asyncWait.__fmap__(_coconut_partial(_with, x))))  #343 (line in Coconut source)


# Stopping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBoth)  #335 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def cancel(work: Async[T.Any]) -> Process[Unit]:  #350 (line in Coconut source)
    """
    cancel :: Async a -> Process ()
    -- asks for it to be stopped, without waiting for that
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(send)(work.asyncMonitor, _CancelWait())  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancel)  #350 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #358 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def cancelWait(work: Async[_coconut_typevar_A_23]) -> Process[AsyncResult[_coconut_typevar_A_23]]:  #358 (line in Coconut source)
    """
    cancelWait :: Serializable a => Async a -> Process (AsyncResult a)
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(cancel(work).__bind__)(lambda _: wait(work))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelWait)  #358 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def cancelWith(reason: T.Any, work: Async[T.Any]) -> Process[Unit]:  #365 (line in Coconut source)
    """
    cancelWith :: Serializable b => b -> Async a -> Process ()
    -- asks it to exit, for some reason
    """  #369 (line in Coconut source)
    return _coconut_tail_call_of(exit)(work.asyncWorker, reason)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelWith)  #365 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def cancelKill(reason: str, work: Async[T.Any]) -> Process[Unit]:  #373 (line in Coconut source)
    """
    cancelKill :: String -> Async a -> Process ()
    """  #376 (line in Coconut source)
    return _coconut_tail_call_of(kill)(work.asyncWorker, reason)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelKill)  #373 (line in Coconut source)


__all__ = [  #380 (line in Coconut source)
    "AsyncRef",  #381 (line in Coconut source)
    "AsyncResult",  #382 (line in Coconut source)
    "AsyncDone",  #383 (line in Coconut source)
    "AsyncFailed",  #384 (line in Coconut source)
    "AsyncLinkFailed",  #385 (line in Coconut source)
    "AsyncCancelled",  #386 (line in Coconut source)
    "AsyncPending",  #387 (line in Coconut source)
    "Async",  #388 (line in Coconut source)
    "AsyncTask",  #389 (line in Coconut source)
    "task",  #390 (line in Coconut source)
    "remoteTask",  #391 (line in Coconut source)
    "async_",  #392 (line in Coconut source)
    "asyncLinked",  #393 (line in Coconut source)
    "monitorAsync",  #394 (line in Coconut source)
    "asyncWorker",  #395 (line in Coconut source)
    "waitSTM",  #396 (line in Coconut source)
    "pollSTM",  #397 (line in Coconut source)
    "poll",  #398 (line in Coconut source)
    "check",  #399 (line in Coconut source)
    "wait",  #400 (line in Coconut source)
    "waitTimeout",  #401 (line in Coconut source)
    "waitCheckTimeout",  #402 (line in Coconut source)
    "waitCancelTimeout",  #403 (line in Coconut source)
    "waitAnySTM",  #404 (line in Coconut source)
    "waitAny",  #405 (line in Coconut source)
    "waitAnyTimeout",  #406 (line in Coconut source)
    "waitAnyCancel",  #407 (line in Coconut source)
    "waitEither",  #408 (line in Coconut source)
    "waitEither_",  #409 (line in Coconut source)
    "waitBoth",  #410 (line in Coconut source)
    "cancel",  #411 (line in Coconut source)
    "cancelWait",  #412 (line in Coconut source)
    "cancelWith",  #413 (line in Coconut source)
    "cancelKill"]  #414 (line in Coconut source)
