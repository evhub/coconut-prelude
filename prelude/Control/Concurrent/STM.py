#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbc5d6eb1

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../../prelude-source/Control/Concurrent/STM.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.STM: software transactional memory (the stm package).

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
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)
import threading as _threading  #20 (line in Coconut source)

from prelude.base.classes import asTypeOf  #22 (line in Coconut source)
from prelude.base.classes import seqM  #22 (line in Coconut source)
from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.trampoline import Bind  #24 (line in Coconut source)
from prelude.base.trampoline import drive  #24 (line in Coconut source)
from prelude.base.io import IO  #25 (line in Coconut source)


class _Retry(Exception):  #28 (line in Coconut source)
    """Raised (and caught by atomically or orElse) when a transaction retries."""  #29 (line in Coconut source)


#: the log of a running transaction: the new value of every TVar it wrote
if TYPE_CHECKING:  #33 (line in Coconut source)
    _Log: _coconut.typing.TypeAlias = 'T.Mapping[T.Any, T.Any]'  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _Log = _coconut_type_alias('_Log', 'T.Mapping[T.Any, T.Any]', _coconut.globals())  #33 (line in Coconut source)



class STM(_coconut.collections.namedtuple("STM", ('stm_func',))):  #36 (line in Coconut source)
    """
    newtype STM a
    -- STM(func) is the primitive transaction that calls func(log) and
    --  returns (result, new_log); build transactions from readTVar,
    --  writeTVar, retry, and the Monad/Alternative instances
    --  (empty is retry, and <|> is orElse)
    """  #43 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('stm_func',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stm_func,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    @staticmethod  #44 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def __pure__(x: T.Any) -> STM:  #45 (line in Coconut source)
        return _coconut_tail_call(STM, lambda log: (x, log))  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> STM:  #47 (line in Coconut source)
        return _coconut_tail_call(self.__bind__, lambda x: STM(lambda log: (func(x), log)))  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __bind__(self, func: T.Any) -> STM:  #50 (line in Coconut source)
        return _coconut_tail_call(STM, Bind(self, func))  #51 (line in Coconut source)


    @staticmethod  #53 (line in Coconut source)
    def __empty__() -> STM:  #54 (line in Coconut source)
        return retry  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __alt__(self, other: STM) -> STM:  #56 (line in Coconut source)
        return _coconut_tail_call(orElse, self, other)  #56 (line in Coconut source)


    def __repr__(self) -> str:  #58 (line in Coconut source)
        return "<STM>"  #58 (line in Coconut source)



@_coconut_tco  #61 (line in Coconut source)
def asSTM(stm: T.Any) -> STM:  #61 (line in Coconut source)
    """
    asSTM :: STM a -> STM a
    -- resolves placeholders like pure(x) to STM
    """  #65 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), stm, retry)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSTM)  #61 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def _step(func: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #69 (line in Coconut source)
    return _coconut_tail_call(func, log)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #69 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _run(stm: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #73 (line in Coconut source)
    return _coconut_tail_call(drive, asSTM(stm), _step, log, asSTM)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #73 (line in Coconut source)


class TVar():  #77 (line in Coconut source)
    """
    data TVar a
    -- a transactional variable; TVars compare and hash by identity
    """  #81 (line in Coconut source)
    __slots__ = ("_value",)  #82 (line in Coconut source)

    def __init__(self, value: T.Any) -> None:  #84 (line in Coconut source)
        self._value = value  # NOQA (initialization)  #85 (line in Coconut source)


    def __repr__(self) -> str:  #87 (line in Coconut source)
        return "<TVar>"  #87 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #87 (line in Coconut source)

_lock = _threading.Condition(_threading.RLock())  #90 (line in Coconut source)


def _commit(log: _Log) -> None:  #93 (line in Coconut source)
    for tvar, value in log.items():  #94 (line in Coconut source)
        tvar._value = value  # NOQA (committing a transaction is the point)  #95 (line in Coconut source)
    if log:  #96 (line in Coconut source)
        _lock.notify_all()  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commit)  #93 (line in Coconut source)


def _atomically(stm: T.Any) -> T.Any:  #100 (line in Coconut source)
    with _lock:  #101 (line in Coconut source)
        while True:  #102 (line in Coconut source)
            try:  #103 (line in Coconut source)
                result, log = _run(stm, {})  #104 (line in Coconut source)
            except _Retry:  #105 (line in Coconut source)
                _lock.wait()  #106 (line in Coconut source)
            else:  #107 (line in Coconut source)
                _commit(log)  #108 (line in Coconut source)
                return result  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atomically)  #100 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def atomically(stm: T.Any) -> IO:  #112 (line in Coconut source)
    """
    atomically :: STM a -> IO a
    -- runs stm atomically, blocking (and starting over) whenever it retries
    """  #116 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _atomically(stm))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomically)  #112 (line in Coconut source)


def _raise_retry(log: _Log) -> T.NoReturn:  #120 (line in Coconut source)
    raise _Retry()  #121 (line in Coconut source)


#: retry :: STM a
#: -- abandons the transaction, and runs it again once another transaction
#: --  has committed
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_retry)  #120 (line in Coconut source)


retry: STM = STM(_raise_retry)  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _or_else(first: T.Any, second: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #130 (line in Coconut source)
    try:  #131 (line in Coconut source)
        return _run(first, log)  #132 (line in Coconut source)
    except _Retry:  #133 (line in Coconut source)
        return _coconut_tail_call(_run, second, log)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_else)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def orElse(first: T.Any, second: T.Any) -> STM:  #137 (line in Coconut source)
    """
    orElse :: STM a -> STM a -> STM a
    -- runs first; if it retries, discards its writes and runs second
    """  #141 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: _or_else(first, second, log))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orElse)  #137 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def check(b: bool) -> STM:  #145 (line in Coconut source)
    """
    check :: Bool -> STM ()
    -- retries unless b
    """  #149 (line in Coconut source)
    if b:  #150 (line in Coconut source)
        return _coconut_tail_call(STM, lambda log: ((), log))  #150 (line in Coconut source)
    return retry  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #145 (line in Coconut source)


def _throw(err: BaseException) -> T.NoReturn:  #153 (line in Coconut source)
    raise err  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw)  #153 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def throwSTM(err: BaseException) -> STM:  #157 (line in Coconut source)
    """
    throwSTM :: Exception e => e -> STM a
    -- raises err, discarding the transaction's writes
    """  #161 (line in Coconut source)
    return _coconut_tail_call(STM, lambda _: _throw(err))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwSTM)  #157 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _catch(stm: T.Any, handler: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #165 (line in Coconut source)
    try:  #166 (line in Coconut source)
        return _run(stm, log)  #167 (line in Coconut source)
    except _Retry:  #168 (line in Coconut source)
        raise  #169 (line in Coconut source)
    except Exception as err:  #170 (line in Coconut source)
        return _coconut_tail_call(_run, handler(err), log)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch)  #165 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def catchSTM(stm: T.Any, handler: T.Any) -> STM:  #174 (line in Coconut source)
    """
    catchSTM :: Exception e => STM a -> (e -> STM a) -> STM a
    -- if stm raises, discards its writes and runs handler(err)
    """  #178 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: _catch(stm, handler, log))  #179 (line in Coconut source)


# TVars:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchSTM)  #174 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def newTVar(value: T.Any) -> STM:  #185 (line in Coconut source)
    """
    newTVar :: a -> STM (TVar a)
    """  #188 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: (TVar(value), log))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTVar)  #185 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def newTVarIO(value: T.Any) -> IO:  #192 (line in Coconut source)
    """
    newTVarIO :: a -> IO (TVar a)
    """  #195 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: TVar(value))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTVarIO)  #192 (line in Coconut source)


def _read(tvar: TVar, log: _Log) -> T.Any:  #199 (line in Coconut source)
    return log[tvar] if tvar in log else tvar._value  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #199 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def readTVar(tvar: TVar) -> STM:  #203 (line in Coconut source)
    """
    readTVar :: TVar a -> STM a
    """  #206 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: (_read(tvar, log), log))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTVar)  #203 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def readTVarIO(tvar: TVar) -> IO:  #210 (line in Coconut source)
    """
    readTVarIO :: TVar a -> IO a
    -- reads tvar without a transaction
    """  #214 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: tvar._value)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTVarIO)  #210 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def writeTVar(tvar: TVar, value: T.Any) -> STM:  #218 (line in Coconut source)
    """
    writeTVar :: TVar a -> a -> STM ()
    """  #221 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: ((), {**log, tvar: value}))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTVar)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def modifyTVar(tvar: TVar, func: _coconut.typing.Callable[[T.Any], T.Any]) -> STM:  #225 (line in Coconut source)
    """
    modifyTVar :: TVar a -> (a -> a) -> STM ()
    """  #228 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: ((), {**log, tvar: func(_read(tvar, log))}))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyTVar)  #225 (line in Coconut source)


modifyTVar_ = modifyTVar  #232 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def stateTVar(tvar: TVar, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> STM:  #235 (line in Coconut source)
    """
    stateTVar :: TVar s -> (s -> (a, s)) -> STM a
    """  #238 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #239 (line in Coconut source)
        if TYPE_CHECKING:  #239 (line in Coconut source)
            s = _coconut.typing.cast(_coconut.typing.Any, None)  #239 (line in Coconut source)
        else:  #239 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #239 (line in Coconut source)
            except _coconut.NameError: pass  #239 (line in Coconut source)
        @_coconut_tco  #239 (line in Coconut source)
        @_coconut_mark_as_match  #239 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)
            _coconut_match_check_0 = False  #239 (line in Coconut source)
            _coconut_match_temp_0 = False  #239 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #239 (line in Coconut source)
            _coconut_match_set_name_new_s = _coconut_sentinel  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                a = _coconut_sentinel  #239 (line in Coconut source)
                new_s = _coconut_sentinel  #239 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #239 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #239 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #239 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #239 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #239 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #239 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #239 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1[0]  #239 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_1[1]  #239 (line in Coconut source)
                    if not _coconut_match_kwargs:  #239 (line in Coconut source)
                        _coconut_match_check_0 = True  #239 (line in Coconut source)
            if _coconut_match_check_0:  #239 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #239 (line in Coconut source)
                    a = _coconut_match_set_name_a  #239 (line in Coconut source)
                if _coconut_match_set_name_new_s is not _coconut_sentinel:  #239 (line in Coconut source)
                    new_s = _coconut_match_set_name_new_s  #239 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #239 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'readTVar(tvar) `bind` (s => func(s) |> (def ((a, new_s)) => writeTVar(tvar, new_s) `seqM` STM.__pure__(a)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #239 (line in Coconut source)
            if _coconut_match_check_0 is False:  #239 (line in Coconut source)
                raise _coconut_FunctionMatchError('readTVar(tvar) `bind` (s => func(s) |> (def ((a, new_s)) => writeTVar(tvar, new_s) `seqM` STM.__pure__(a)))', _coconut_match_args)  #239 (line in Coconut source)
            return _coconut_tail_call((seqM), writeTVar(tvar, new_s), STM.__pure__(a))  #239 (line in Coconut source)

        return _coconut_lambda_0  #239 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(tvar), (lambda s: ((_coconut_lambda_builder_0(_coconut.locals(), None if TYPE_CHECKING else (lambda: (lambda: s, )))))(func(s))))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateTVar)  #235 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def swapTVar(tvar: TVar, value: T.Any) -> STM:  #242 (line in Coconut source)
    """
    swapTVar :: TVar a -> a -> STM a
    -- writes value, returning the old value
    """  #246 (line in Coconut source)
    return _coconut_tail_call(stateTVar, tvar, lambda old: (old, value))  #247 (line in Coconut source)


# TMVars (built from TVars of Maybes, as in the stm package):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapTVar)  #242 (line in Coconut source)


class TMVar(_coconut.typing.NamedTuple("TMVar", [("tvar", 'TVar')])):  #253 (line in Coconut source)
    """
    data TMVar a
    -- a TVar that's either empty or full: the STM version of an MVar
    """  #257 (line in Coconut source)
    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('tvar',)  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tvar,) = _coconut.data_field_getters(1)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)

    def __repr__(self) -> str:  #258 (line in Coconut source)
        return "<TMVar>"  #258 (line in Coconut source)



def newTMVar(value: T.Any) -> STM:  #261 (line in Coconut source)
    """
    newTMVar :: a -> STM (TMVar a)
    """  #264 (line in Coconut source)
    return (fmap)(TMVar, newTVar(Just(value)))  #265 (line in Coconut source)


#: newEmptyTMVar :: STM (TMVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTMVar)  #261 (line in Coconut source)


newEmptyTMVar: STM = (fmap)(TMVar, newTVar(nothing))  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #269 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def newTMVarIO(value: T.Any) -> IO:  #272 (line in Coconut source)
    """
    newTMVarIO :: a -> IO (TMVar a)
    """  #275 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: TMVar(TVar(Just(value))))  #276 (line in Coconut source)


#: newEmptyTMVarIO :: IO (TMVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTMVarIO)  #272 (line in Coconut source)


newEmptyTMVarIO: IO = IO(lambda: TMVar(TVar(nothing)))  #280 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #280 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def tryTakeTMVar(m: TMVar) -> STM:  #283 (line in Coconut source)
    """
    tryTakeTMVar :: TMVar a -> STM (Maybe a)
    """  #286 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(m.tvar), (lambda x: (seqM)(writeTVar(m.tvar, nothing), STM.__pure__(x))))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryTakeTMVar)  #283 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def takeTMVar(m: TMVar) -> STM:  #290 (line in Coconut source)
    """
    takeTMVar :: TMVar a -> STM a
    -- empties m, retrying while it's empty
    """  #294 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(m.tvar), (lambda x: (seqM)(writeTVar(m.tvar, nothing), STM.__pure__(x.x)) if (isinstance)(x, Just) else retry))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeTMVar)  #290 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def readTMVar(m: TMVar) -> STM:  #300 (line in Coconut source)
    """
    readTMVar :: TMVar a -> STM a
    -- retries while m is empty
    """  #304 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(m.tvar), (lambda x: STM.__pure__(x.x) if (isinstance)(x, Just) else retry))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTMVar)  #300 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def tryReadTMVar(m: TMVar) -> STM:  #308 (line in Coconut source)
    """
    tryReadTMVar :: TMVar a -> STM (Maybe a)
    """  #311 (line in Coconut source)
    return _coconut_tail_call(readTVar, m.tvar)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTMVar)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def tryPutTMVar(m: TMVar, value: T.Any) -> STM:  #315 (line in Coconut source)
    """
    tryPutTMVar :: TMVar a -> a -> STM Bool
    """  #318 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(m.tvar), (lambda x: STM.__pure__(False) if (isinstance)(x, Just) else (seqM)(writeTVar(m.tvar, Just(value)), STM.__pure__(True))))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPutTMVar)  #315 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def putTMVar(m: TMVar, value: T.Any) -> STM:  #324 (line in Coconut source)
    """
    putTMVar :: TMVar a -> a -> STM ()
    -- fills m, retrying while it's full
    """  #328 (line in Coconut source)
    return _coconut_tail_call((bind), tryPutTMVar(m, value), check)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putTMVar)  #324 (line in Coconut source)


def isEmptyTMVar(m: TMVar) -> STM:  #332 (line in Coconut source)
    """
    isEmptyTMVar :: TMVar a -> STM Bool
    """  #335 (line in Coconut source)
    return (fmap)(lambda x: not ((isinstance)(x, Just)), readTVar(m.tvar))  #336 (line in Coconut source)


# TQueues (a TVar holding an immutable tuple):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTMVar)  #332 (line in Coconut source)


class TQueue(_coconut.typing.NamedTuple("TQueue", [("tvar", 'TVar')])):  #342 (line in Coconut source)
    """
    data TQueue a
    -- an unbounded FIFO queue
    """  #346 (line in Coconut source)
    __slots__ = ()  #342 (line in Coconut source)
    _coconut_is_data = True  #342 (line in Coconut source)
    __match_args__ = ('tvar',)  #342 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #342 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #342 (line in Coconut source)
    def __eq__(self, other):  #342 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #342 (line in Coconut source)
    def __hash__(self):  #342 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #342 (line in Coconut source)
    if not TYPE_CHECKING:  #342 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #342 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #342 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #342 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tvar,) = _coconut.data_field_getters(1)  #342 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #342 (line in Coconut source)

    def __repr__(self) -> str:  #347 (line in Coconut source)
        return "<TQueue>"  #347 (line in Coconut source)


#: newTQueue :: STM (TQueue a)

newTQueue: STM = (fmap)(TQueue, newTVar(()))  #351 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #351 (line in Coconut source)

#: newTQueueIO :: IO (TQueue a)
newTQueueIO: IO = IO(lambda: TQueue(TVar(())))  #354 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #354 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def writeTQueue(q: TQueue, value: T.Any) -> STM:  #357 (line in Coconut source)
    """
    writeTQueue :: TQueue a -> a -> STM ()
    """  #360 (line in Coconut source)
    return _coconut_tail_call(modifyTVar, q.tvar, (_coconut_complex_partial(_coconut.operator.add, {1: (value,)}, 2, ())))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTQueue)  #357 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def tryReadTQueue(q: TQueue) -> STM:  #364 (line in Coconut source)
    """
    tryReadTQueue :: TQueue a -> STM (Maybe a)
    """  #367 (line in Coconut source)
    return _coconut_tail_call(stateTVar, q.tvar, lambda xs: (Just(xs[0]), xs[1:]) if xs else (nothing, xs))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTQueue)  #364 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def readTQueue(q: TQueue) -> STM:  #371 (line in Coconut source)
    """
    readTQueue :: TQueue a -> STM a
    -- retries while q is empty
    """  #375 (line in Coconut source)
    return _coconut_tail_call((bind), tryReadTQueue(q), (lambda x: STM.__pure__(x.x) if (isinstance)(x, Just) else retry))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTQueue)  #371 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def flushTQueue(q: TQueue) -> STM:  #379 (line in Coconut source)
    """
    flushTQueue :: TQueue a -> STM [a]
    -- removes and returns everything in q
    """  #383 (line in Coconut source)
    return _coconut_tail_call(stateTVar, q.tvar, lambda xs: (list(xs), ()))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushTQueue)  #379 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def peekTQueue(q: TQueue) -> STM:  #387 (line in Coconut source)
    """
    peekTQueue :: TQueue a -> STM a
    """  #390 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(q.tvar), (lambda xs: STM.__pure__(xs[0]) if xs else retry))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTQueue)  #387 (line in Coconut source)


def isEmptyTQueue(q: TQueue) -> STM:  #394 (line in Coconut source)
    """
    isEmptyTQueue :: TQueue a -> STM Bool
    """  #397 (line in Coconut source)
    return (fmap)(lambda xs: not xs, readTVar(q.tvar))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTQueue)  #394 (line in Coconut source)


__all__ = ["STM", "asSTM", "atomically", "retry", "orElse", "check", "throwSTM", "catchSTM", "TVar", "newTVar", "newTVarIO", "readTVar", "readTVarIO", "writeTVar", "modifyTVar", "modifyTVar_", "stateTVar", "swapTVar", "TMVar", "newTMVar", "newEmptyTMVar", "newTMVarIO", "newEmptyTMVarIO", "takeTMVar", "tryTakeTMVar", "readTMVar", "tryReadTMVar", "putTMVar", "tryPutTMVar", "isEmptyTMVar", "TQueue", "newTQueue", "newTQueueIO", "writeTQueue", "readTQueue", "tryReadTQueue", "flushTQueue", "peekTQueue", "isEmptyTQueue"]  #401 (line in Coconut source)
