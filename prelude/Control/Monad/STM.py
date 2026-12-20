#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2226c382

# Compiled with Coconut version 3.3.1-post_dev19
# This file was compiled from ../../../prelude-source/Control/Monad/STM.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.STM: software transactional memory (the stm package; see
Control.Concurrent.STM for TVars, TMVars, TChans, and the queues).

An STM action reads and writes TVars; atomically(stm) runs it as a single
atomic IO action. retry blocks the transaction until another one commits,
and orElse(a, b) runs b if a retries. Transactions are run one at a time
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
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev19', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
import threading as _threading  #21 (line in Coconut source)

from prelude.base.classes import asTypeOf  #23 (line in Coconut source)
from prelude.base.classes import seqM  #23 (line in Coconut source)
from prelude.base.classes import bind  #23 (line in Coconut source)
from prelude.base.trampoline import Bind  #24 (line in Coconut source)
from prelude.base.trampoline import drive  #24 (line in Coconut source)
from prelude.base.io import IO  #25 (line in Coconut source)
from prelude.Control.Exception import _wait_until  #26 (line in Coconut source)


class _Retry(Exception):  #29 (line in Coconut source)
    """Raised (and caught by atomically or orElse) when a transaction retries."""  #30 (line in Coconut source)


#: the log of a running transaction: the new value of every TVar it wrote
if TYPE_CHECKING:  #34 (line in Coconut source)
    _Log: _coconut.typing.TypeAlias = 'T.Mapping[T.Any, T.Any]'  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _Log = _coconut_type_alias('_Log', 'T.Mapping[T.Any, T.Any]', _coconut.globals())  #34 (line in Coconut source)



class STM(_coconut.collections.namedtuple("STM", ('stm_func',))):  #37 (line in Coconut source)
    """
    newtype STM a
    -- STM(func) is the primitive transaction that calls func(log) and
    --  returns (result, new_log); build transactions from readTVar,
    --  writeTVar, retry, and the Monad/Alternative instances
    --  (empty is retry, and <|> is orElse)
    """  #44 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('stm_func',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stm_func,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    @staticmethod  #45 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def __pure__(x: T.Any) -> STM:  #46 (line in Coconut source)
        return _coconut_tail_call_of(STM)(lambda log: (x, log))  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> STM:  #48 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: STM(lambda log: (func(x), log)))  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __bind__(self, func: T.Any) -> STM:  #51 (line in Coconut source)
        return _coconut_tail_call_of(STM)(Bind(self, func))  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __empty__() -> STM:  #55 (line in Coconut source)
        return retry  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __alt__(self, other: STM) -> STM:  #57 (line in Coconut source)
        return _coconut_tail_call_of(orElse)(self, other)  #57 (line in Coconut source)


    def __repr__(self) -> str:  #59 (line in Coconut source)
        return "<STM>"  #59 (line in Coconut source)



@_coconut_tco  #62 (line in Coconut source)
def asSTM(stm: T.Any) -> STM:  #62 (line in Coconut source)
    """
    asSTM :: STM a -> STM a
    -- resolves placeholders like pure(x) to STM
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(stm, retry)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSTM)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _step(func: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #70 (line in Coconut source)
    return _coconut_tail_call_of(func)(log)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #70 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _run(stm: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #74 (line in Coconut source)
    return _coconut_tail_call_of(drive)(asSTM(stm), _step, log, asSTM)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #74 (line in Coconut source)


class TVar():  #78 (line in Coconut source)
    """
    data TVar a
    -- a transactional variable; TVars compare and hash by identity
    """  #82 (line in Coconut source)
    __slots__ = ("_value",)  #83 (line in Coconut source)

    def __init__(self, value: T.Any) -> None:  #85 (line in Coconut source)
        self._value = value  # NOQA (initialization)  #86 (line in Coconut source)


    def __repr__(self) -> str:  #88 (line in Coconut source)
        return "<TVar>"  #88 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #88 (line in Coconut source)

_lock = _threading.Condition(_threading.RLock())  #91 (line in Coconut source)
#: how many transactions that wrote something have committed
_commits = [0,]  #93 (line in Coconut source)


def _commit(log: _Log) -> None:  #96 (line in Coconut source)
    consume((setattr(tvar, "_value", value) for tvar, value in log.items()))  # NOQA (committing a transaction is the point)  #97 (line in Coconut source)
    if log:  #98 (line in Coconut source)
        _commits[0] += 1  # NOQA (counting commits, for retry to wait on)  #99 (line in Coconut source)
        _lock.notify_all()  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commit)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _attempt(stm: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    Runs stm and commits it, or, if it retries, waits for another
    transaction to commit and starts over (a tail call, so it doesn't grow
    the stack); _lock must be held.
    """  #108 (line in Coconut source)
    seen = _commits[0]  #109 (line in Coconut source)
    outcome = safe_call(_run, stm, {})  #110 (line in Coconut source)
    if (isinstance)(outcome.error, _Retry):  #111 (line in Coconut source)
        _wait_until(_lock, lambda: _commits[0] != seen)  #112 (line in Coconut source)
        return _coconut_tail_call_of(_attempt)(stm)  #113 (line in Coconut source)
    result, log = outcome.unwrap()  # raises any other error  #114 (line in Coconut source)
    _commit(log)  #115 (line in Coconut source)
    return result  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #103 (line in Coconut source)


def _atomically(stm: T.Any) -> T.Any:  #119 (line in Coconut source)
    with _lock:  #120 (line in Coconut source)
        return _attempt(stm)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atomically)  #119 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def atomically(stm: T.Any) -> IO:  #124 (line in Coconut source)
    """
    atomically :: STM a -> IO a
    -- runs stm atomically, blocking (and starting over) whenever it retries
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _atomically(stm))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomically)  #124 (line in Coconut source)


def _raise_retry(log: _Log) -> T.NoReturn:  #132 (line in Coconut source)
    raise _Retry()  #133 (line in Coconut source)


#: retry :: STM a
#: -- abandons the transaction, and runs it again once another transaction
#: --  has committed
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_retry)  #132 (line in Coconut source)


retry: STM = STM(_raise_retry)  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _or_else(first: T.Any, second: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #142 (line in Coconut source)
    try:  #143 (line in Coconut source)
        return _run(first, log)  #144 (line in Coconut source)
    except _Retry:  #145 (line in Coconut source)
        return _coconut_tail_call_of(_run)(second, log)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_else)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def orElse(first: T.Any, second: T.Any) -> STM:  #149 (line in Coconut source)
    """
    orElse :: STM a -> STM a -> STM a
    -- runs first; if it retries, discards its writes and runs second
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: _or_else(first, second, log))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orElse)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def check(b: bool) -> STM:  #157 (line in Coconut source)
    """
    check :: Bool -> STM ()
    -- retries unless b
    """  #161 (line in Coconut source)
    if b:  #162 (line in Coconut source)
        return _coconut_tail_call_of(STM)(lambda log: ((), log))  #162 (line in Coconut source)
    return retry  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #157 (line in Coconut source)


def _throw(err: BaseException) -> T.NoReturn:  #165 (line in Coconut source)
    raise err  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw)  #165 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def throwSTM(err: BaseException) -> STM:  #169 (line in Coconut source)
    """
    throwSTM :: Exception e => e -> STM a
    -- raises err, discarding the transaction's writes
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda _: _throw(err))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwSTM)  #169 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _catch(stm: T.Any, handler: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #177 (line in Coconut source)
    try:  #178 (line in Coconut source)
        return _run(stm, log)  #179 (line in Coconut source)
    except _Retry:  #180 (line in Coconut source)
        raise  #181 (line in Coconut source)
    except Exception as err:  #182 (line in Coconut source)
        return _coconut_tail_call_of(_run)(handler(err), log)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch)  #177 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def catchSTM(stm: T.Any, handler: T.Any) -> STM:  #186 (line in Coconut source)
    """
    catchSTM :: Exception e => STM a -> (e -> STM a) -> STM a
    -- if stm raises, discards its writes and runs handler(err)
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: _catch(stm, handler, log))  #191 (line in Coconut source)


# TVars:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchSTM)  #186 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def newTVar(value: T.Any) -> STM:  #197 (line in Coconut source)
    """
    newTVar :: a -> STM (TVar a)
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: (TVar(value), log))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTVar)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def newTVarIO(value: T.Any) -> IO:  #204 (line in Coconut source)
    """
    newTVarIO :: a -> IO (TVar a)
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: TVar(value))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTVarIO)  #204 (line in Coconut source)


def _read(tvar: TVar, log: _Log) -> T.Any:  #211 (line in Coconut source)
    return log[tvar] if tvar in log else tvar._value  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #211 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def readTVar(tvar: TVar) -> STM:  #215 (line in Coconut source)
    """
    readTVar :: TVar a -> STM a
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: (_read(tvar, log), log))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTVar)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def readTVarIO(tvar: TVar) -> IO:  #222 (line in Coconut source)
    """
    readTVarIO :: TVar a -> IO a
    -- reads tvar without a transaction
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: tvar._value)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTVarIO)  #222 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def writeTVar(tvar: TVar, value: T.Any) -> STM:  #230 (line in Coconut source)
    """
    writeTVar :: TVar a -> a -> STM ()
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: ((), {**log, tvar: value}))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTVar)  #230 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def modifyTVar(tvar: TVar, func: _coconut.typing.Callable[[T.Any], T.Any]) -> STM:  #237 (line in Coconut source)
    """
    modifyTVar :: TVar a -> (a -> a) -> STM ()
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(STM)(lambda log: ((), {**log, tvar: func(_read(tvar, log))}))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyTVar)  #237 (line in Coconut source)


modifyTVar_ = modifyTVar  #244 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def stateTVar(tvar: TVar, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> STM:  #247 (line in Coconut source)
    """
    stateTVar :: TVar s -> (s -> (a, s)) -> STM a
    """  #250 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #251 (line in Coconut source)
        if TYPE_CHECKING:  #251 (line in Coconut source)
            s = _coconut.typing.cast(_coconut.typing.Any, None)  #251 (line in Coconut source)
        else:  #251 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #251 (line in Coconut source)
            except _coconut.NameError: pass  #251 (line in Coconut source)
        @_coconut_tco  #251 (line in Coconut source)
        @_coconut_mark_as_match  #251 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
            _coconut_match_check_0 = False  #251 (line in Coconut source)
            _coconut_match_temp_0 = False  #251 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #251 (line in Coconut source)
            _coconut_match_set_name_new_s = _coconut_sentinel  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                a = _coconut_sentinel  #251 (line in Coconut source)
                new_s = _coconut_sentinel  #251 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #251 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #251 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #251 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
            if _coconut_match_args_len == 1:  #251 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #251 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #251 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #251 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1[0]  #251 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_1[1]  #251 (line in Coconut source)
                    if not _coconut_match_kwargs:  #251 (line in Coconut source)
                        _coconut_match_check_0 = True  #251 (line in Coconut source)
            if _coconut_match_check_0:  #251 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #251 (line in Coconut source)
                    a = _coconut_match_set_name_a  #251 (line in Coconut source)
                if _coconut_match_set_name_new_s is not _coconut_sentinel:  #251 (line in Coconut source)
                    new_s = _coconut_match_set_name_new_s  #251 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #251 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'readTVar(tvar) `bind` (s => func(s) |> (def ((a, new_s)) => writeTVar(tvar, new_s) `seqM` STM.__pure__(a)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #251 (line in Coconut source)
            if _coconut_match_check_0 is False:  #251 (line in Coconut source)
                raise _coconut_FunctionMatchError('readTVar(tvar) `bind` (s => func(s) |> (def ((a, new_s)) => writeTVar(tvar, new_s) `seqM` STM.__pure__(a)))', _coconut_match_args)  #251 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(writeTVar(tvar, new_s), STM.__pure__(a))  #251 (line in Coconut source)

        return _coconut_lambda_0  #251 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(tvar), (lambda s: ((_coconut_lambda_builder_0(_coconut.locals(), None if TYPE_CHECKING else (lambda: (lambda: s, )))))(func(s))))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateTVar)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def swapTVar(tvar: TVar, value: T.Any) -> STM:  #254 (line in Coconut source)
    """
    swapTVar :: TVar a -> a -> STM a
    -- writes value, returning the old value
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(stateTVar)(tvar, lambda old: (old, value))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapTVar)  #254 (line in Coconut source)


__all__ = ["STM", "asSTM", "atomically", "retry", "orElse", "check", "throwSTM", "catchSTM"]  #262 (line in Coconut source)
