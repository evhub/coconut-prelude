#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x374c622f

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Control/Monad/STM.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.STM: software transactional memory (the stm package; see
Control.Concurrent.STM for TVars, TMVars, TChans, and the queues).

An STM action reads and writes TVars; atomically(stm) runs it as a single
atomic IO action. retry blocks the transaction until another one commits a
change to something that it read, and orElse(a, b) runs b if a retries. Transactions are run one at a time
under a global lock, which makes them trivially atomic and isolated (Python
threads don't run Python code in parallel anyway), and like IO, State, and
the transformers, STM runs long chains of binds in constant stack space.

    @do
    def transfer(src, dst, n):
        balance = yield readTVar(src)
        yield check(balance >= n)
        yield modifyTVar(src, (.-n))
        yield modifyTVar(dst, (.+n))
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)
import threading as _threading  #21 (line in Coconut source)

from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.classes import Monadic  #24 (line in Coconut source)
from prelude.base.classes import asActionOf  #24 (line in Coconut source)
from prelude.base.classes import seqM  #24 (line in Coconut source)
from prelude.base.classes import bind  #24 (line in Coconut source)
from prelude.base.trampoline import Bind  #25 (line in Coconut source)
from prelude.base.trampoline import drive  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.Control.Exception import NestedAtomically  #27 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnSTM  #27 (line in Coconut source)
from prelude.Control.Exception import _handled_type  #27 (line in Coconut source)
from prelude.base.masking import MaskingState  #32 (line in Coconut source)
from prelude.base.masking import _masked  #32 (line in Coconut source)
from prelude.base.masking import _masking_state  #32 (line in Coconut source)
from prelude.base.masking import _wait_on  #32 (line in Coconut source)
from prelude.base.masking import _with_mask  #32 (line in Coconut source)


class _Retry(Exception):  #41 (line in Coconut source)
    """Raised (and caught by atomically or orElse) when a transaction retries."""  #42 (line in Coconut source)


#: the log of a running transaction: the new value of every TVar it wrote
if TYPE_CHECKING:  #46 (line in Coconut source)
    _Log = _coconut.TypeAliasType("_Log", 'T.Mapping[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _Log = _coconut_type_alias('_Log', 'T.Mapping[T.Any, T.Any]', _coconut.globals())  #46 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #69 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_STM(_coconut.typing.Tuple['_coconut.typing.Union[(_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Log])]), Bind]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __match_args__ = ('stm_func',)  #49 (line in Coconut source)
        def __new__(cls, stm_func: '_coconut.typing.Union[(_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Log])]), Bind]'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def stm_func(self) -> '_coconut.typing.Union[(_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Log])]), Bind]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_STM(_coconut.NamedTuple("STM", [("stm_func", '_coconut.typing.Union[(_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Log])]), Bind]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class STM(_coconut_data_fields_STM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #49 (line in Coconut source)
    """
    newtype STM a
    -- STM(func) is the primitive transaction that calls func(log) and
    --  returns (result, new_log); build transactions from readTVar,
    --  writeTVar, retry, and the Monad/Alternative instances
    --  (empty is retry, and <|> is orElse)
    """  #56 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('stm_func',)  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        stm_func: _coconut.typing.Union[(_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Log])]), Bind]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stm_func,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)

    @staticmethod  #57 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> STM[_coconut_typevar_B_0]:  #58 (line in Coconut source)
        return STM(lambda log: (x, log))  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> STM[_coconut_typevar_B_1]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: STM(lambda log: (func(x), log)))  #61 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], STM[_coconut_typevar_B_2]]) -> STM[_coconut_typevar_B_2]:  #63 (line in Coconut source)
        return STM(Bind(self, func))  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __empty__() -> STM[T.Any]:  #67 (line in Coconut source)
        return retry  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __alt__(self, other: STM[_coconut_typevar_B_3]) -> STM[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(orElse)(self, other)  #69 (line in Coconut source)


    def __repr__(self) -> str:  #71 (line in Coconut source)
        return "<STM>"  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stm_func',))  #71 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def asSTM(stm: STM[_coconut_typevar_A_1]) -> STM[_coconut_typevar_A_1]:  #74 (line in Coconut source)
    """
    asSTM :: STM a -> STM a
    -- resolves placeholders like pure(x) to STM
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(stm, retry)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSTM)  #74 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _step(func: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #82 (line in Coconut source)
    return _coconut_tail_call_of(func)(log)  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #82 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _run(stm: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #86 (line in Coconut source)
    return _coconut_tail_call_of(drive)(asSTM(stm), _step, log, asSTM)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #86 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #90 (line in Coconut source)
class TVar(_coconut.typing.Generic[_coconut_typevar_A_2]):  #90 (line in Coconut source)
    """
    data TVar a
    -- a transactional variable; TVars compare and hash by identity
    """  #94 (line in Coconut source)
    __slots__ = ("_value", "_version", "_waiters", "__weakref__")  #95 (line in Coconut source)

    def __init__(self, value: _coconut_typevar_A_2) -> None:  #97 (line in Coconut source)
        self._value = value  # NOQA (initialization)  #98 (line in Coconut source)
        # how many times it's been written, and the transactions that are waiting for it to be again
        self._version = 0  # NOQA (initialization)  #100 (line in Coconut source)
        self._waiters: T.Tuple[_threading.Condition, ...] = ()  # NOQA (initialization)  #101 (line in Coconut source)


    def __repr__(self) -> str:  #103 (line in Coconut source)
        return "<TVar>"  #103 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

class _FairLock():  #106 (line in Coconut source)
    """
    A lock that a thread can't keep to itself by acquiring it again as soon
    as it has released it (which Python's locks allow, since a thread that
    was waiting takes a while to wake up): the next thread to get the lock
    holds _next while it waits, so everyone else has to queue behind it.
    """  #112 (line in Coconut source)
    __slots__ = ("_held", "_next")  #113 (line in Coconut source)

    def __init__(self) -> None:  #115 (line in Coconut source)
        self._held = _threading.Lock()  # NOQA (initialization)  #116 (line in Coconut source)
        self._next = _threading.Lock()  # NOQA (initialization)  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def acquire(self, blocking: bool=True) -> bool:  #119 (line in Coconut source)
        if not blocking:  #120 (line in Coconut source)
            return _coconut_tail_call_of(self._held.acquire)(False)  #121 (line in Coconut source)
        with self._next:  #122 (line in Coconut source)
            return self._held.acquire()  #123 (line in Coconut source)


    def release(self) -> None:  #125 (line in Coconut source)
        self._held.release()  #126 (line in Coconut source)


    @_coconut_tco  #128 (line in Coconut source)
    def locked(self) -> bool:  #128 (line in Coconut source)
        return _coconut_tail_call_of(self._held.locked)()  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def __enter__(self) -> bool:  #130 (line in Coconut source)
        return _coconut_tail_call_of(self.acquire)()  #130 (line in Coconut source)


    def __exit__(self, *_: T.Any) -> None:  #132 (line in Coconut source)
        self.release()  #133 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #133 (line in Coconut source)

_lock = _FairLock()  #136 (line in Coconut source)
#: the thread that's running a transaction (rather than waiting to retry one), if any
_running: T.List[_coconut.typing.Optional[int]] = [None,]  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)
#: what the transaction that's running has read, even in the parts of it that retried, as {tvar: its version}
_reads: T.List[T.Dict[TVar, int]] = [{},]  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


def _run_transaction(stm: T.Any, state: MaskingState) -> (_coconut.typing.Tuple[T.Any, _Log]):  #143 (line in Coconut source)
    """Runs stm with an empty log and the given masking state; _lock must be held."""  #144 (line in Coconut source)
    _reads[0] = {}  # NOQA (for retry to know what to wait for)  #145 (line in Coconut source)
    _running[0] = _threading.get_ident()  # NOQA (to detect nested transactions)  #146 (line in Coconut source)
    try:  #147 (line in Coconut source)
        return _with_mask(state, lambda: _run(stm, {}))  #148 (line in Coconut source)
    finally:  #149 (line in Coconut source)
        _running[0] = None  # NOQA (to detect nested transactions)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_transaction)  #143 (line in Coconut source)


def _write(tvar: TVar, value: T.Any) -> None:  #153 (line in Coconut source)
    tvar._value = value  # NOQA (committing a transaction is the point)  #154 (line in Coconut source)
    tvar._version += 1  # NOQA (committing a transaction is the point)  #155 (line in Coconut source)
    consume((waiter.notify_all() for waiter in tvar._waiters))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #153 (line in Coconut source)


def _wait_for_change(reads: T.Dict[TVar, int]) -> None:  #159 (line in Coconut source)
    """
    Waits for a commit that writes any of the TVars in reads, since until
    then, a transaction that read them and retried would only do so again.
    """  #163 (line in Coconut source)
    waiter = _threading.Condition(T.cast(T.Any, _lock))  #164 (line in Coconut source)
    consume((setattr(tvar, "_waiters", (*tvar._waiters, waiter)) for tvar in reads))  #165 (line in Coconut source)
    try:  #166 (line in Coconut source)
        _wait_on(  #167 (line in Coconut source)
            waiter,  #168 (line in Coconut source)
            lambda: any((tvar._version != version for tvar, version in reads.items())),  #169 (line in Coconut source)
            BlockedIndefinitelyOnSTM)  #170 (line in Coconut source)
    finally:  #172 (line in Coconut source)
        consume(  #173 (line in Coconut source)
            (setattr(tvar, "_waiters", tuple((w for w in tvar._waiters if w is not waiter)))  #174 (line in Coconut source)
            for tvar in reads))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_change)  #159 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _attempt(stm: T.Any, state: MaskingState) -> T.Any:  #179 (line in Coconut source)
    """
    Runs stm and commits it, or, if it retries, waits for something that it
    read to change and starts over (a tail call, so it doesn't grow the
    stack); _lock must be held, masked, though stm runs with the given
    masking state, so that a transaction that takes forever can be killed.
    """  #185 (line in Coconut source)
    while True:  #179 (line in Coconut source)
        outcome = safe_call(_run_transaction, stm, state)  #186 (line in Coconut source)
        if (_coconut.isinstance)(outcome.error, _Retry):  #187 (line in Coconut source)
            _wait_for_change(_reads[0])  #188 (line in Coconut source)
            try:  #189 (line in Coconut source)
                _coconut_tre_check_0 = _attempt is _coconut_recursive_func_0  #189 (line in Coconut source)
            except _coconut.NameError:  #189 (line in Coconut source)
                _coconut_tre_check_0 = False  #189 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #189 (line in Coconut source)
                continue  #189 (line in Coconut source)
            else:  #189 (line in Coconut source)
                return _coconut_tail_call_of(_attempt)(stm, state)  #189 (line in Coconut source)

        result, log = outcome.unwrap()  # raises any other error  #190 (line in Coconut source)
        consume((_write(tvar, value) for tvar, value in log.items()))  #191 (line in Coconut source)
        return result  #192 (line in Coconut source)
        return None  #179 (line in Coconut source)


_coconut_recursive_func_0 = _attempt  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #179 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def _atomically(stm: T.Any) -> T.Any:  #195 (line in Coconut source)
    state = _masking_state()  #196 (line in Coconut source)
    return _coconut_tail_call_of(_masked)(lambda: _commit(stm, state))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atomically)  #195 (line in Coconut source)


def _commit(stm: T.Any, state: MaskingState) -> T.Any:  #200 (line in Coconut source)
    if _running[0] == _threading.get_ident():  #201 (line in Coconut source)
        raise NestedAtomically()  #202 (line in Coconut source)
    with _lock:  #203 (line in Coconut source)
        return _attempt(stm, state)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commit)  #200 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def atomically(stm: STM[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #207 (line in Coconut source)
    """
    atomically :: STM a -> IO a
    -- runs stm atomically, blocking (and starting over) whenever it
    --  retries, or raising BlockedIndefinitelyOnSTM if no thread is left
    --  that could change what it read
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_atomically, stm))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomically)  #207 (line in Coconut source)


def _raise_retry(log: _Log) -> T.NoReturn:  #217 (line in Coconut source)
    raise _Retry()  #218 (line in Coconut source)


#: retry :: STM a
#: -- abandons the transaction, and runs it again once another transaction
#: --  has written something that it read
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_retry)  #217 (line in Coconut source)


retry: STM[T.Any] = STM(_raise_retry)  #224 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _or_else(first: T.Any, second: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #227 (line in Coconut source)
    try:  #228 (line in Coconut source)
        return _run(first, log)  #229 (line in Coconut source)
    except _Retry:  #230 (line in Coconut source)
        return _coconut_tail_call_of(_run)(second, log)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_else)  #227 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #234 (line in Coconut source)

def orElse(first: STM[_coconut_typevar_A_4], second: STM[_coconut_typevar_A_4]) -> STM[_coconut_typevar_A_4]:  #234 (line in Coconut source)
    """
    orElse :: STM a -> STM a -> STM a
    -- runs first; if it retries, discards its writes and runs second
    """  #238 (line in Coconut source)
    return STM(lambda log: _or_else(first, second, log))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orElse)  #234 (line in Coconut source)


def check(b: bool) -> STM[Unit]:  #242 (line in Coconut source)
    """
    check :: Bool -> STM ()
    -- retries unless b
    """  #246 (line in Coconut source)
    return STM(lambda log: ((), log)) if b else retry  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #242 (line in Coconut source)


def _throw(err: BaseException) -> T.NoReturn:  #250 (line in Coconut source)
    raise err  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw)  #250 (line in Coconut source)


def throwSTM(err: BaseException) -> STM[T.Any]:  #254 (line in Coconut source)
    """
    throwSTM :: Exception e => e -> STM a
    -- raises err, discarding the transaction's writes
    """  #258 (line in Coconut source)
    return STM(lambda _: _throw(err))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwSTM)  #254 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def _catch(exc_type: T.Any, stm: T.Any, handler: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #262 (line in Coconut source)
    try:  #263 (line in Coconut source)
        return _run(stm, log)  #264 (line in Coconut source)
    except _Retry:  #265 (line in Coconut source)
        raise  #266 (line in Coconut source)
    except exc_type as err:  #267 (line in Coconut source)
        return _coconut_tail_call_of(_run)(handler(err), log)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch)  #262 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #271 (line in Coconut source)

def catchSTM(stm: STM[_coconut_typevar_A_5], handler: _coconut.typing.Callable[[T.Any], STM[_coconut_typevar_A_5]]) -> STM[_coconut_typevar_A_5]:  #271 (line in Coconut source)
    """
    catchSTM :: Exception e => STM a -> (e -> STM a) -> STM a
    -- if stm raises, discards its writes and runs handler(err); like catch,
    --  this catches the type that handler's parameter is annotated with
    """  #276 (line in Coconut source)
    return STM(_coconut_partial(_catch, _handled_type(handler), stm, handler))  #277 (line in Coconut source)


# TVars:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchSTM)  #271 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #283 (line in Coconut source)

def newTVar(value: _coconut_typevar_A_6) -> STM[TVar[_coconut_typevar_A_6]]:  #283 (line in Coconut source)
    """
    newTVar :: a -> STM (TVar a)
    """  #286 (line in Coconut source)
    return STM(lambda log: (TVar(value), log))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTVar)  #283 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #290 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def newTVarIO(value: _coconut_typevar_A_7) -> IO[TVar[_coconut_typevar_A_7]]:  #290 (line in Coconut source)
    """
    newTVarIO :: a -> IO (TVar a)
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(TVar, value))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTVarIO)  #290 (line in Coconut source)


def _read(tvar: TVar, log: _Log) -> T.Any:  #297 (line in Coconut source)
    if tvar in log:  #298 (line in Coconut source)
        return log[tvar]  #299 (line in Coconut source)
    _reads[0][tvar] = tvar._version  # NOQA (for retry to know what to wait for)  #300 (line in Coconut source)
    return tvar._value  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #297 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #304 (line in Coconut source)

def readTVar(tvar: TVar[_coconut_typevar_A_8]) -> STM[_coconut_typevar_A_8]:  #304 (line in Coconut source)
    """
    readTVar :: TVar a -> STM a
    """  #307 (line in Coconut source)
    return STM(lambda log: (_read(tvar, log), log))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTVar)  #304 (line in Coconut source)


def _read_now(tvar: TVar) -> T.Any:  #311 (line in Coconut source)
    return tvar._value  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_now)  #311 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def readTVarIO(tvar: TVar[_coconut_typevar_A_9]) -> IO[_coconut_typevar_A_9]:  #314 (line in Coconut source)
    """
    readTVarIO :: TVar a -> IO a
    -- reads tvar without a transaction
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_read_now, tvar))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTVarIO)  #314 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #322 (line in Coconut source)

def writeTVar(tvar: TVar[_coconut_typevar_A_10], value: _coconut_typevar_A_10) -> STM[Unit]:  #322 (line in Coconut source)
    """
    writeTVar :: TVar a -> a -> STM ()
    """  #325 (line in Coconut source)
    return STM(lambda log: ((), {**log, tvar: value}))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTVar)  #322 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #329 (line in Coconut source)

def modifyTVar(tvar: TVar[_coconut_typevar_A_11], func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_A_11]) -> STM[Unit]:  #329 (line in Coconut source)
    """
    modifyTVar :: TVar a -> (a -> a) -> STM ()
    """  #332 (line in Coconut source)
    return STM(lambda log: ((), {**log, tvar: func(_read(tvar, log))}))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyTVar)  #329 (line in Coconut source)


modifyTVar_ = modifyTVar  #336 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #339 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def stateTVar(tvar: TVar[_coconut_typevar_S_0], func: _coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut_typevar_S_0])]) -> STM[_coconut_typevar_A_12]:  #339 (line in Coconut source)
    """
    stateTVar :: TVar s -> (s -> (a, s)) -> STM a
    """  #342 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #343 (line in Coconut source)
        if TYPE_CHECKING:  #343 (line in Coconut source)
            s = _coconut.typing.cast(_coconut.typing.Any, None)  #344 (line in Coconut source)
        else:  #343 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #343 (line in Coconut source)
            except _coconut.NameError: pass  #343 (line in Coconut source)
        @_coconut_tco  #343 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #343 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #343 (line in Coconut source)
            if TYPE_CHECKING:  #343 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #343 (line in Coconut source)
                _coconut_match_set_name_new_s = _coconut.unmatched  #343 (line in Coconut source)
                a = _coconut.unmatched  #345 (line in Coconut source)
                new_s = _coconut.unmatched  #345 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #345 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #343 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #343 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, new_s))', _coconut_match_args, _coconut_match_kwargs)  #343 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #343 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #343 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, new_s))', _coconut_match_args, _coconut_match_kwargs)  #343 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #343 (line in Coconut source)
            _coconut_match_set_name_new_s = _coconut_match_temp_0[1]  #343 (line in Coconut source)
            if _coconut_match_kwargs:  #343 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, new_s))', _coconut_match_args, _coconut_match_kwargs)  #343 (line in Coconut source)
            a = _coconut_match_set_name_a  #343 (line in Coconut source)
            new_s = _coconut_match_set_name_new_s  #343 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #343 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, new_s))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #343 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(writeTVar(tvar, new_s), STM.__pure__(a))  #345 (line in Coconut source)

        return _coconut_lambda_0  #343 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(tvar),  #343 (line in Coconut source)
        (lambda s: ((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: s, )))))(func(s))))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateTVar)  #339 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def swapTVar(tvar: TVar[_coconut_typevar_A_13], value: _coconut_typevar_A_13) -> STM[_coconut_typevar_A_13]:  #350 (line in Coconut source)
    """
    swapTVar :: TVar a -> a -> STM a
    -- writes value, returning the old value
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(stateTVar)(tvar, lambda old: (old, value))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapTVar)  #350 (line in Coconut source)


__all__ = [  #358 (line in Coconut source)
    "STM",  #359 (line in Coconut source)
    "asSTM",  #360 (line in Coconut source)
    "atomically",  #361 (line in Coconut source)
    "retry",  #362 (line in Coconut source)
    "orElse",  #363 (line in Coconut source)
    "check",  #364 (line in Coconut source)
    "throwSTM",  #365 (line in Coconut source)
    "catchSTM"]  #366 (line in Coconut source)
