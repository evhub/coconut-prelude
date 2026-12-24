#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9a648cea

# Compiled with Coconut version 3.4.0-post_dev37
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)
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
from prelude.base.masking import MaskingState  #28 (line in Coconut source)
from prelude.base.masking import _masked  #28 (line in Coconut source)
from prelude.base.masking import _masking_state  #28 (line in Coconut source)
from prelude.base.masking import _wait_on  #28 (line in Coconut source)
from prelude.base.masking import _with_mask  #28 (line in Coconut source)


class _Retry(Exception):  #31 (line in Coconut source)
    """Raised (and caught by atomically or orElse) when a transaction retries."""  #32 (line in Coconut source)


#: the log of a running transaction: the new value of every TVar it wrote
if TYPE_CHECKING:  #36 (line in Coconut source)
    _Log = _coconut.TypeAliasType("_Log", 'T.Mapping[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _Log = _coconut_type_alias('_Log', 'T.Mapping[T.Any, T.Any]', _coconut.globals())  #36 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_STM(_coconut.typing.Tuple['_coconut.typing.Union[(_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Log])]), Bind]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('stm_func',)  #39 (line in Coconut source)
        def __new__(cls, stm_func: '_coconut.typing.Union[(_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Log])]), Bind]'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def stm_func(self) -> '_coconut.typing.Union[(_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Log])]), Bind]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_STM(_coconut.typing.NamedTuple("STM", [("stm_func", '_coconut.typing.Union[(_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Log])]), Bind]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class STM(_coconut_data_fields_STM[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
    """
    newtype STM a
    -- STM(func) is the primitive transaction that calls func(log) and
    --  returns (result, new_log); build transactions from readTVar,
    --  writeTVar, retry, and the Monad/Alternative instances
    --  (empty is retry, and <|> is orElse)
    """  #46 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('stm_func',)  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        stm_func: _coconut.typing.Union[(_coconut.typing.Callable[[_Log], (_coconut.typing.Tuple[_coconut_typevar_A_0, _Log])]), Bind]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stm_func,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    @staticmethod  #47 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> STM[_coconut_typevar_B_0]:  #48 (line in Coconut source)
        return STM(lambda log: (x, log))  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> STM[_coconut_typevar_B_1]:  #50 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: STM(lambda log: (func(x), log)))  #51 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], STM[_coconut_typevar_B_2]]) -> STM[_coconut_typevar_B_2]:  #53 (line in Coconut source)
        return STM(Bind(self, func))  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    def __empty__() -> STM[T.Any]:  #57 (line in Coconut source)
        return retry  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __alt__(self, other: STM[_coconut_typevar_B_3]) -> STM[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(orElse)(self, other)  #59 (line in Coconut source)


    def __repr__(self) -> str:  #61 (line in Coconut source)
        return "<STM>"  #61 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stm_func',))  #61 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #64 (line in Coconut source)
def asSTM(stm: STM[_coconut_typevar_A_1]) -> STM[_coconut_typevar_A_1]:  #64 (line in Coconut source)
    """
    asSTM :: STM a -> STM a
    -- resolves placeholders like pure(x) to STM
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(stm, retry)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSTM)  #64 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def _step(func: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #72 (line in Coconut source)
    return _coconut_tail_call_of(func)(log)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #72 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def _run(stm: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #76 (line in Coconut source)
    return _coconut_tail_call_of(drive)(asSTM(stm), _step, log, asSTM)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #76 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #80 (line in Coconut source)
class TVar(_coconut.typing.Generic[_coconut_typevar_A_2]):  #80 (line in Coconut source)
    """
    data TVar a
    -- a transactional variable; TVars compare and hash by identity
    """  #84 (line in Coconut source)
    __slots__ = ("_value", "_version", "_waiters", "__weakref__")  #85 (line in Coconut source)

    def __init__(self, value: _coconut_typevar_A_2) -> None:  #87 (line in Coconut source)
        self._value = value  # NOQA (initialization)  #88 (line in Coconut source)
# how many times it's been written, and the transactions that are waiting for it to be again
        self._version = 0  # NOQA (initialization)  #90 (line in Coconut source)
        self._waiters: T.Tuple[_threading.Condition, ...] = ()  # NOQA (initialization)  #91 (line in Coconut source)


    def __repr__(self) -> str:  #93 (line in Coconut source)
        return "<TVar>"  #93 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #93 (line in Coconut source)

class _FairLock():  #96 (line in Coconut source)
    """
    A lock that a thread can't keep to itself by acquiring it again as soon
    as it has released it (which Python's locks allow, since a thread that
    was waiting takes a while to wake up): the next thread to get the lock
    holds _next while it waits, so everyone else has to queue behind it.
    """  #102 (line in Coconut source)
    __slots__ = ("_held", "_next")  #103 (line in Coconut source)

    def __init__(self) -> None:  #105 (line in Coconut source)
        self._held = _threading.Lock()  # NOQA (initialization)  #106 (line in Coconut source)
        self._next = _threading.Lock()  # NOQA (initialization)  #107 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def acquire(self, blocking: bool=True) -> bool:  #109 (line in Coconut source)
        if not blocking:  #110 (line in Coconut source)
            return _coconut_tail_call_of(self._held.acquire)(False)  #111 (line in Coconut source)
        with self._next:  #112 (line in Coconut source)
            return self._held.acquire()  #113 (line in Coconut source)


    def release(self) -> None:  #115 (line in Coconut source)
        self._held.release()  #116 (line in Coconut source)


    @_coconut_tco  #118 (line in Coconut source)
    def locked(self) -> bool:  #118 (line in Coconut source)
        return _coconut_tail_call_of(self._held.locked)()  #118 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def __enter__(self) -> bool:  #120 (line in Coconut source)
        return _coconut_tail_call_of(self.acquire)()  #120 (line in Coconut source)


    def __exit__(self, *_: T.Any) -> None:  #122 (line in Coconut source)
        self.release()  #123 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #123 (line in Coconut source)

_lock = _FairLock()  #126 (line in Coconut source)
#: the thread that's running a transaction (rather than waiting to retry one), if any
_running: T.List[_coconut.typing.Optional[int]] = [None,]  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)
#: what the transaction that's running has read, even in the parts of it that retried, as {tvar: its version}
_reads: T.List[T.Dict[TVar, int]] = [{},]  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)


def _run_transaction(stm: T.Any, state: MaskingState) -> (_coconut.typing.Tuple[T.Any, _Log]):  #133 (line in Coconut source)
    """Runs stm with an empty log and the given masking state; _lock must be held."""  #134 (line in Coconut source)
    _reads[0] = {}  # NOQA (for retry to know what to wait for)  #135 (line in Coconut source)
    _running[0] = _threading.get_ident()  # NOQA (to detect nested transactions)  #136 (line in Coconut source)
    try:  #137 (line in Coconut source)
        return _with_mask(state, lambda: _run(stm, {}))  #138 (line in Coconut source)
    finally:  #139 (line in Coconut source)
        _running[0] = None  # NOQA (to detect nested transactions)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_transaction)  #133 (line in Coconut source)


def _write(tvar: TVar, value: T.Any) -> None:  #143 (line in Coconut source)
    tvar._value = value  # NOQA (committing a transaction is the point)  #144 (line in Coconut source)
    tvar._version += 1  # NOQA (committing a transaction is the point)  #145 (line in Coconut source)
    consume((waiter.notify_all() for waiter in tvar._waiters))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #143 (line in Coconut source)


def _wait_for_change(reads: T.Dict[TVar, int]) -> None:  #149 (line in Coconut source)
    """
    Waits for a commit that writes any of the TVars in reads, since until
    then, a transaction that read them and retried would only do so again.
    """  #153 (line in Coconut source)
    waiter = _threading.Condition(T.cast(T.Any, _lock))  #154 (line in Coconut source)
    consume((setattr(tvar, "_waiters", (*tvar._waiters, waiter)) for tvar in reads))  #155 (line in Coconut source)
    try:  #156 (line in Coconut source)
        _wait_on(  #157 (line in Coconut source)
            waiter,  #158 (line in Coconut source)
            lambda: any((tvar._version != version for tvar, version in reads.items())),  #159 (line in Coconut source)
            BlockedIndefinitelyOnSTM)  #160 (line in Coconut source)
    finally:  #162 (line in Coconut source)
        consume((setattr(tvar, "_waiters", tuple((w for w in tvar._waiters if w is not waiter))) for tvar in reads))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_change)  #149 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _attempt(stm: T.Any, state: MaskingState) -> T.Any:  #166 (line in Coconut source)
    """
    Runs stm and commits it, or, if it retries, waits for something that it
    read to change and starts over (a tail call, so it doesn't grow the
    stack); _lock must be held, masked, though stm runs with the given
    masking state, so that a transaction that takes forever can be killed.
    """  #172 (line in Coconut source)
    while True:  #166 (line in Coconut source)
        outcome = safe_call(_run_transaction, stm, state)  #173 (line in Coconut source)
        if (isinstance)(outcome.error, _Retry):  #174 (line in Coconut source)
            _wait_for_change(_reads[0])  #175 (line in Coconut source)
            try:  #176 (line in Coconut source)
                _coconut_tre_check_0 = _attempt is _coconut_recursive_func_0  #176 (line in Coconut source)
            except _coconut.NameError:  #176 (line in Coconut source)
                _coconut_tre_check_0 = False  #176 (line in Coconut source)
            if _coconut_tre_check_0:  #176 (line in Coconut source)
                continue  #176 (line in Coconut source)
            else:  #176 (line in Coconut source)
                return _coconut_tail_call_of(_attempt)(stm, state)  #176 (line in Coconut source)

        result, log = outcome.unwrap()  # raises any other error  #177 (line in Coconut source)
        consume((_write(tvar, value) for tvar, value in log.items()))  #178 (line in Coconut source)
        return result  #179 (line in Coconut source)
        return None  #166 (line in Coconut source)


_coconut_recursive_func_0 = _attempt  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #166 (line in Coconut source)


def _atomically(stm: T.Any, state: MaskingState) -> T.Any:  #182 (line in Coconut source)
    if _running[0] == _threading.get_ident():  #183 (line in Coconut source)
        raise NestedAtomically()  #184 (line in Coconut source)
    with _lock:  #185 (line in Coconut source)
        return _attempt(stm, state)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atomically)  #182 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def atomically(stm: STM[_coconut_typevar_A_3]) -> IO[_coconut_typevar_A_3]:  #189 (line in Coconut source)
    """
    atomically :: STM a -> IO a
    -- runs stm atomically, blocking (and starting over) whenever it
    --  retries, or raising BlockedIndefinitelyOnSTM if no thread is left
    --  that could change what it read
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: ((lambda state: _masked(lambda: _atomically(stm, state))))(_masking_state()))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomically)  #189 (line in Coconut source)


def _raise_retry(log: _Log) -> T.NoReturn:  #199 (line in Coconut source)
    raise _Retry()  #200 (line in Coconut source)


#: retry :: STM a
#: -- abandons the transaction, and runs it again once another transaction
#: --  has written something that it read
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_retry)  #199 (line in Coconut source)


retry: STM[T.Any] = STM(_raise_retry)  #206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #206 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _or_else(first: T.Any, second: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #209 (line in Coconut source)
    try:  #210 (line in Coconut source)
        return _run(first, log)  #211 (line in Coconut source)
    except _Retry:  #212 (line in Coconut source)
        return _coconut_tail_call_of(_run)(second, log)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_else)  #209 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #216 (line in Coconut source)

def orElse(first: STM[_coconut_typevar_A_4], second: STM[_coconut_typevar_A_4]) -> STM[_coconut_typevar_A_4]:  #216 (line in Coconut source)
    """
    orElse :: STM a -> STM a -> STM a
    -- runs first; if it retries, discards its writes and runs second
    """  #220 (line in Coconut source)
    return STM(lambda log: _or_else(first, second, log))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orElse)  #216 (line in Coconut source)


def check(b: bool) -> STM[Unit]:  #224 (line in Coconut source)
    """
    check :: Bool -> STM ()
    -- retries unless b
    """  #228 (line in Coconut source)
    return STM(lambda log: ((), log)) if b else retry  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #224 (line in Coconut source)


def _throw(err: BaseException) -> T.NoReturn:  #232 (line in Coconut source)
    raise err  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw)  #232 (line in Coconut source)


def throwSTM(err: BaseException) -> STM[T.Any]:  #236 (line in Coconut source)
    """
    throwSTM :: Exception e => e -> STM a
    -- raises err, discarding the transaction's writes
    """  #240 (line in Coconut source)
    return STM(lambda _: _throw(err))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwSTM)  #236 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _catch(exc_type: T.Any, stm: T.Any, handler: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #244 (line in Coconut source)
    try:  #245 (line in Coconut source)
        return _run(stm, log)  #246 (line in Coconut source)
    except _Retry:  #247 (line in Coconut source)
        raise  #248 (line in Coconut source)
    except exc_type as err:  #249 (line in Coconut source)
        return _coconut_tail_call_of(_run)(handler(err), log)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch)  #244 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #253 (line in Coconut source)

def catchSTM(stm: STM[_coconut_typevar_A_5], handler: _coconut.typing.Callable[[T.Any], STM[_coconut_typevar_A_5]]) -> STM[_coconut_typevar_A_5]:  #253 (line in Coconut source)
    """
    catchSTM :: Exception e => STM a -> (e -> STM a) -> STM a
    -- if stm raises, discards its writes and runs handler(err); like catch,
    --  this catches the type that handler's parameter is annotated with
    """  #258 (line in Coconut source)
    return STM(_coconut_partial(_catch, _handled_type(handler), stm, handler))  #259 (line in Coconut source)


# TVars:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchSTM)  #253 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #265 (line in Coconut source)

def newTVar(value: _coconut_typevar_A_6) -> STM[TVar[_coconut_typevar_A_6]]:  #265 (line in Coconut source)
    """
    newTVar :: a -> STM (TVar a)
    """  #268 (line in Coconut source)
    return STM(lambda log: (TVar(value), log))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTVar)  #265 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #272 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def newTVarIO(value: _coconut_typevar_A_7) -> IO[TVar[_coconut_typevar_A_7]]:  #272 (line in Coconut source)
    """
    newTVarIO :: a -> IO (TVar a)
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: TVar(value))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTVarIO)  #272 (line in Coconut source)


def _read(tvar: TVar, log: _Log) -> T.Any:  #279 (line in Coconut source)
    if tvar in log:  #280 (line in Coconut source)
        return log[tvar]  #281 (line in Coconut source)
    _reads[0][tvar] = tvar._version  # NOQA (for retry to know what to wait for)  #282 (line in Coconut source)
    return tvar._value  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #279 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #286 (line in Coconut source)

def readTVar(tvar: TVar[_coconut_typevar_A_8]) -> STM[_coconut_typevar_A_8]:  #286 (line in Coconut source)
    """
    readTVar :: TVar a -> STM a
    """  #289 (line in Coconut source)
    return STM(lambda log: (_read(tvar, log), log))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTVar)  #286 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #293 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def readTVarIO(tvar: TVar[_coconut_typevar_A_9]) -> IO[_coconut_typevar_A_9]:  #293 (line in Coconut source)
    """
    readTVarIO :: TVar a -> IO a
    -- reads tvar without a transaction
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: tvar._value)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTVarIO)  #293 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #301 (line in Coconut source)

def writeTVar(tvar: TVar[_coconut_typevar_A_10], value: _coconut_typevar_A_10) -> STM[Unit]:  #301 (line in Coconut source)
    """
    writeTVar :: TVar a -> a -> STM ()
    """  #304 (line in Coconut source)
    return STM(lambda log: ((), {**log, tvar: value}))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTVar)  #301 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #308 (line in Coconut source)

def modifyTVar(tvar: TVar[_coconut_typevar_A_11], func: _coconut.typing.Callable[[_coconut_typevar_A_11], _coconut_typevar_A_11]) -> STM[Unit]:  #308 (line in Coconut source)
    """
    modifyTVar :: TVar a -> (a -> a) -> STM ()
    """  #311 (line in Coconut source)
    return STM(lambda log: ((), {**log, tvar: func(_read(tvar, log))}))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyTVar)  #308 (line in Coconut source)


modifyTVar_ = modifyTVar  #315 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #318 (line in Coconut source)
_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def stateTVar(tvar: TVar[_coconut_typevar_S_0], func: _coconut.typing.Callable[[_coconut_typevar_S_0], (_coconut.typing.Tuple[_coconut_typevar_A_12, _coconut_typevar_S_0])]) -> STM[_coconut_typevar_A_12]:  #318 (line in Coconut source)
    """
    stateTVar :: TVar s -> (s -> (a, s)) -> STM a
    """  #321 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #322 (line in Coconut source)
        if TYPE_CHECKING:  #322 (line in Coconut source)
            s = _coconut.typing.cast(_coconut.typing.Any, None)  #322 (line in Coconut source)
        else:  #322 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #322 (line in Coconut source)
            except _coconut.NameError: pass  #322 (line in Coconut source)
        @_coconut_tco  #322 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #322 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #322 (line in Coconut source)
            _coconut_match_check_0 = False  #322 (line in Coconut source)
            if TYPE_CHECKING:  #322 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #322 (line in Coconut source)
                _coconut_match_set_name_new_s = _coconut_sentinel  #322 (line in Coconut source)
                a = _coconut_sentinel  #322 (line in Coconut source)
                new_s = _coconut_sentinel  #322 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #322 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #322 (line in Coconut source)
            if _coconut_match_args_len == 1:  #322 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #322 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #322 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_0[0]  #322 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_0[1]  #322 (line in Coconut source)
                    if not _coconut_match_kwargs:  #322 (line in Coconut source)
                        _coconut_match_check_0 = True  #322 (line in Coconut source)
            if _coconut_match_check_0:  #322 (line in Coconut source)
                a = _coconut_match_set_name_a  #322 (line in Coconut source)
                new_s = _coconut_match_set_name_new_s  #322 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #322 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'readTVar(tvar) `bind` (s => func(s) |> (def ((a, new_s)) => writeTVar(tvar, new_s) `seqM` STM.__pure__(a)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #322 (line in Coconut source)
            if _coconut_match_check_0 is False:  #322 (line in Coconut source)
                raise _coconut_FunctionMatchError('readTVar(tvar) `bind` (s => func(s) |> (def ((a, new_s)) => writeTVar(tvar, new_s) `seqM` STM.__pure__(a)))', _coconut_match_args, _coconut_match_kwargs)  #322 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(writeTVar(tvar, new_s), STM.__pure__(a))  #322 (line in Coconut source)

        return _coconut_lambda_0  #322 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(tvar), (lambda s: ((_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: s, )))))(func(s))))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateTVar)  #318 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #325 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def swapTVar(tvar: TVar[_coconut_typevar_A_13], value: _coconut_typevar_A_13) -> STM[_coconut_typevar_A_13]:  #325 (line in Coconut source)
    """
    swapTVar :: TVar a -> a -> STM a
    -- writes value, returning the old value
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(stateTVar)(tvar, lambda old: (old, value))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapTVar)  #325 (line in Coconut source)


__all__ = [  #333 (line in Coconut source)
    "STM",  #334 (line in Coconut source)
    "asSTM",  #335 (line in Coconut source)
    "atomically",  #336 (line in Coconut source)
    "retry",  #337 (line in Coconut source)
    "orElse",  #338 (line in Coconut source)
    "check",  #339 (line in Coconut source)
    "throwSTM",  #340 (line in Coconut source)
    "catchSTM"]  #341 (line in Coconut source)
