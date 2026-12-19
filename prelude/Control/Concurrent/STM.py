#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbb8146ee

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
        return _coconut_tail_call(STM, lambda log: (x, log))  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> STM:  #48 (line in Coconut source)
        return _coconut_tail_call(self.__bind__, lambda x: STM(lambda log: (func(x), log)))  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __bind__(self, func: T.Any) -> STM:  #51 (line in Coconut source)
        return _coconut_tail_call(STM, Bind(self, func))  #52 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __empty__() -> STM:  #55 (line in Coconut source)
        return retry  #55 (line in Coconut source)


    @_coconut_tco  #57 (line in Coconut source)
    def __alt__(self, other: STM) -> STM:  #57 (line in Coconut source)
        return _coconut_tail_call(orElse, self, other)  #57 (line in Coconut source)


    def __repr__(self) -> str:  #59 (line in Coconut source)
        return "<STM>"  #59 (line in Coconut source)



@_coconut_tco  #62 (line in Coconut source)
def asSTM(stm: T.Any) -> STM:  #62 (line in Coconut source)
    """
    asSTM :: STM a -> STM a
    -- resolves placeholders like pure(x) to STM
    """  #66 (line in Coconut source)
    return _coconut_tail_call((asTypeOf), stm, retry)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asSTM)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def _step(func: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #70 (line in Coconut source)
    return _coconut_tail_call(func, log)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #70 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def _run(stm: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #74 (line in Coconut source)
    return _coconut_tail_call(drive, asSTM(stm), _step, log, asSTM)  #75 (line in Coconut source)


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
    for tvar, value in log.items():  #97 (line in Coconut source)
        tvar._value = value  # NOQA (committing a transaction is the point)  #98 (line in Coconut source)
    if log:  #99 (line in Coconut source)
        _commits[0] += 1  # NOQA (counting commits, for retry to wait on)  #100 (line in Coconut source)
        _lock.notify_all()  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commit)  #96 (line in Coconut source)


def _atomically(stm: T.Any) -> T.Any:  #104 (line in Coconut source)
    with _lock:  #105 (line in Coconut source)
        while True:  #106 (line in Coconut source)
            seen = _commits[0]  #107 (line in Coconut source)
            try:  #108 (line in Coconut source)
                result, log = _run(stm, {})  #109 (line in Coconut source)
            except _Retry:  #110 (line in Coconut source)
                _wait_until(_lock, lambda: _commits[0] != seen)  #111 (line in Coconut source)
            else:  #112 (line in Coconut source)
                _commit(log)  #113 (line in Coconut source)
                return result  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atomically)  #104 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def atomically(stm: T.Any) -> IO:  #117 (line in Coconut source)
    """
    atomically :: STM a -> IO a
    -- runs stm atomically, blocking (and starting over) whenever it retries
    """  #121 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: _atomically(stm))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomically)  #117 (line in Coconut source)


def _raise_retry(log: _Log) -> T.NoReturn:  #125 (line in Coconut source)
    raise _Retry()  #126 (line in Coconut source)


#: retry :: STM a
#: -- abandons the transaction, and runs it again once another transaction
#: --  has committed
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise_retry)  #125 (line in Coconut source)


retry: STM = STM(_raise_retry)  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _or_else(first: T.Any, second: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #135 (line in Coconut source)
    try:  #136 (line in Coconut source)
        return _run(first, log)  #137 (line in Coconut source)
    except _Retry:  #138 (line in Coconut source)
        return _coconut_tail_call(_run, second, log)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or_else)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def orElse(first: T.Any, second: T.Any) -> STM:  #142 (line in Coconut source)
    """
    orElse :: STM a -> STM a -> STM a
    -- runs first; if it retries, discards its writes and runs second
    """  #146 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: _or_else(first, second, log))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orElse)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def check(b: bool) -> STM:  #150 (line in Coconut source)
    """
    check :: Bool -> STM ()
    -- retries unless b
    """  #154 (line in Coconut source)
    if b:  #155 (line in Coconut source)
        return _coconut_tail_call(STM, lambda log: ((), log))  #155 (line in Coconut source)
    return retry  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(check)  #150 (line in Coconut source)


def _throw(err: BaseException) -> T.NoReturn:  #158 (line in Coconut source)
    raise err  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw)  #158 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def throwSTM(err: BaseException) -> STM:  #162 (line in Coconut source)
    """
    throwSTM :: Exception e => e -> STM a
    -- raises err, discarding the transaction's writes
    """  #166 (line in Coconut source)
    return _coconut_tail_call(STM, lambda _: _throw(err))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwSTM)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _catch(stm: T.Any, handler: T.Any, log: _Log) -> (_coconut.typing.Tuple[T.Any, _Log]):  #170 (line in Coconut source)
    try:  #171 (line in Coconut source)
        return _run(stm, log)  #172 (line in Coconut source)
    except _Retry:  #173 (line in Coconut source)
        raise  #174 (line in Coconut source)
    except Exception as err:  #175 (line in Coconut source)
        return _coconut_tail_call(_run, handler(err), log)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch)  #170 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def catchSTM(stm: T.Any, handler: T.Any) -> STM:  #179 (line in Coconut source)
    """
    catchSTM :: Exception e => STM a -> (e -> STM a) -> STM a
    -- if stm raises, discards its writes and runs handler(err)
    """  #183 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: _catch(stm, handler, log))  #184 (line in Coconut source)


# TVars:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchSTM)  #179 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def newTVar(value: T.Any) -> STM:  #190 (line in Coconut source)
    """
    newTVar :: a -> STM (TVar a)
    """  #193 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: (TVar(value), log))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTVar)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def newTVarIO(value: T.Any) -> IO:  #197 (line in Coconut source)
    """
    newTVarIO :: a -> IO (TVar a)
    """  #200 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: TVar(value))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTVarIO)  #197 (line in Coconut source)


def _read(tvar: TVar, log: _Log) -> T.Any:  #204 (line in Coconut source)
    return log[tvar] if tvar in log else tvar._value  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #204 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def readTVar(tvar: TVar) -> STM:  #208 (line in Coconut source)
    """
    readTVar :: TVar a -> STM a
    """  #211 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: (_read(tvar, log), log))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTVar)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def readTVarIO(tvar: TVar) -> IO:  #215 (line in Coconut source)
    """
    readTVarIO :: TVar a -> IO a
    -- reads tvar without a transaction
    """  #219 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: tvar._value)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTVarIO)  #215 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def writeTVar(tvar: TVar, value: T.Any) -> STM:  #223 (line in Coconut source)
    """
    writeTVar :: TVar a -> a -> STM ()
    """  #226 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: ((), {**log, tvar: value}))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTVar)  #223 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def modifyTVar(tvar: TVar, func: _coconut.typing.Callable[[T.Any], T.Any]) -> STM:  #230 (line in Coconut source)
    """
    modifyTVar :: TVar a -> (a -> a) -> STM ()
    """  #233 (line in Coconut source)
    return _coconut_tail_call(STM, lambda log: ((), {**log, tvar: func(_read(tvar, log))}))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyTVar)  #230 (line in Coconut source)


modifyTVar_ = modifyTVar  #237 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def stateTVar(tvar: TVar, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> STM:  #240 (line in Coconut source)
    """
    stateTVar :: TVar s -> (s -> (a, s)) -> STM a
    """  #243 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            s = _coconut.typing.cast(_coconut.typing.Any, None)  #244 (line in Coconut source)
        else:  #244 (line in Coconut source)
            try: s = _coconut_lambda_locals_0['s'] if 's' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #244 (line in Coconut source)
            except _coconut.NameError: pass  #244 (line in Coconut source)
        @_coconut_tco  #244 (line in Coconut source)
        @_coconut_mark_as_match  #244 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
            _coconut_match_check_0 = False  #244 (line in Coconut source)
            _coconut_match_temp_0 = False  #244 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #244 (line in Coconut source)
            _coconut_match_set_name_new_s = _coconut_sentinel  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                a = _coconut_sentinel  #244 (line in Coconut source)
                new_s = _coconut_sentinel  #244 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #244 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #244 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #244 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #244 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #244 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #244 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #244 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_1[0]  #244 (line in Coconut source)
                    _coconut_match_set_name_new_s = _coconut_match_temp_1[1]  #244 (line in Coconut source)
                    if not _coconut_match_kwargs:  #244 (line in Coconut source)
                        _coconut_match_check_0 = True  #244 (line in Coconut source)
            if _coconut_match_check_0:  #244 (line in Coconut source)
                if _coconut_match_set_name_a is not _coconut_sentinel:  #244 (line in Coconut source)
                    a = _coconut_match_set_name_a  #244 (line in Coconut source)
                if _coconut_match_set_name_new_s is not _coconut_sentinel:  #244 (line in Coconut source)
                    new_s = _coconut_match_set_name_new_s  #244 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #244 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'readTVar(tvar) `bind` (s => func(s) |> (def ((a, new_s)) => writeTVar(tvar, new_s) `seqM` STM.__pure__(a)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #244 (line in Coconut source)
            if _coconut_match_check_0 is False:  #244 (line in Coconut source)
                raise _coconut_FunctionMatchError('readTVar(tvar) `bind` (s => func(s) |> (def ((a, new_s)) => writeTVar(tvar, new_s) `seqM` STM.__pure__(a)))', _coconut_match_args)  #244 (line in Coconut source)
            return _coconut_tail_call((seqM), writeTVar(tvar, new_s), STM.__pure__(a))  #244 (line in Coconut source)

        return _coconut_lambda_0  #244 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(tvar), (lambda s: ((_coconut_lambda_builder_0(_coconut.locals(), None if TYPE_CHECKING else (lambda: (lambda: s, )))))(func(s))))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stateTVar)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def swapTVar(tvar: TVar, value: T.Any) -> STM:  #247 (line in Coconut source)
    """
    swapTVar :: TVar a -> a -> STM a
    -- writes value, returning the old value
    """  #251 (line in Coconut source)
    return _coconut_tail_call(stateTVar, tvar, lambda old: (old, value))  #252 (line in Coconut source)


# TMVars (built from TVars of Maybes, as in the stm package):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapTVar)  #247 (line in Coconut source)


class TMVar(_coconut.typing.NamedTuple("TMVar", [("tvar", 'TVar')])):  #258 (line in Coconut source)
    """
    data TMVar a
    -- a TVar that's either empty or full: the STM version of an MVar
    """  #262 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ('tvar',)  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tvar,) = _coconut.data_field_getters(1)  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)

    def __repr__(self) -> str:  #263 (line in Coconut source)
        return "<TMVar>"  #263 (line in Coconut source)



def newTMVar(value: T.Any) -> STM:  #266 (line in Coconut source)
    """
    newTMVar :: a -> STM (TMVar a)
    """  #269 (line in Coconut source)
    return (fmap)(TMVar, newTVar(Just(value)))  #270 (line in Coconut source)


#: newEmptyTMVar :: STM (TMVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTMVar)  #266 (line in Coconut source)


newEmptyTMVar: STM = (fmap)(TMVar, newTVar(nothing))  #274 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #274 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def newTMVarIO(value: T.Any) -> IO:  #277 (line in Coconut source)
    """
    newTMVarIO :: a -> IO (TMVar a)
    """  #280 (line in Coconut source)
    return _coconut_tail_call(IO, lambda: TMVar(TVar(Just(value))))  #281 (line in Coconut source)


#: newEmptyTMVarIO :: IO (TMVar a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTMVarIO)  #277 (line in Coconut source)


newEmptyTMVarIO: IO = IO(lambda: TMVar(TVar(nothing)))  #285 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #285 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def tryTakeTMVar(m: TMVar) -> STM:  #288 (line in Coconut source)
    """
    tryTakeTMVar :: TMVar a -> STM (Maybe a)
    """  #291 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(m.tvar), (lambda x: (seqM)(writeTVar(m.tvar, nothing), STM.__pure__(x))))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryTakeTMVar)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def takeTMVar(m: TMVar) -> STM:  #295 (line in Coconut source)
    """
    takeTMVar :: TMVar a -> STM a
    -- empties m, retrying while it's empty
    """  #299 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(m.tvar), (lambda x: (seqM)(writeTVar(m.tvar, nothing), STM.__pure__(x.x)) if (isinstance)(x, Just) else retry))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeTMVar)  #295 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def readTMVar(m: TMVar) -> STM:  #305 (line in Coconut source)
    """
    readTMVar :: TMVar a -> STM a
    -- retries while m is empty
    """  #309 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(m.tvar), (lambda x: STM.__pure__(x.x) if (isinstance)(x, Just) else retry))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTMVar)  #305 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def tryReadTMVar(m: TMVar) -> STM:  #313 (line in Coconut source)
    """
    tryReadTMVar :: TMVar a -> STM (Maybe a)
    """  #316 (line in Coconut source)
    return _coconut_tail_call(readTVar, m.tvar)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTMVar)  #313 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def tryPutTMVar(m: TMVar, value: T.Any) -> STM:  #320 (line in Coconut source)
    """
    tryPutTMVar :: TMVar a -> a -> STM Bool
    """  #323 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(m.tvar), (lambda x: STM.__pure__(False) if (isinstance)(x, Just) else (seqM)(writeTVar(m.tvar, Just(value)), STM.__pure__(True))))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryPutTMVar)  #320 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def putTMVar(m: TMVar, value: T.Any) -> STM:  #329 (line in Coconut source)
    """
    putTMVar :: TMVar a -> a -> STM ()
    -- fills m, retrying while it's full
    """  #333 (line in Coconut source)
    return _coconut_tail_call((bind), tryPutTMVar(m, value), check)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putTMVar)  #329 (line in Coconut source)


def isEmptyTMVar(m: TMVar) -> STM:  #337 (line in Coconut source)
    """
    isEmptyTMVar :: TMVar a -> STM Bool
    """  #340 (line in Coconut source)
    return (fmap)(lambda x: not ((isinstance)(x, Just)), readTVar(m.tvar))  #341 (line in Coconut source)


# TQueues (a TVar holding an immutable tuple):


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTMVar)  #337 (line in Coconut source)


class TQueue(_coconut.typing.NamedTuple("TQueue", [("tvar", 'TVar')])):  #347 (line in Coconut source)
    """
    data TQueue a
    -- an unbounded FIFO queue
    """  #351 (line in Coconut source)
    __slots__ = ()  #347 (line in Coconut source)
    _coconut_is_data = True  #347 (line in Coconut source)
    __match_args__ = ('tvar',)  #347 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #347 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #347 (line in Coconut source)
    def __eq__(self, other):  #347 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #347 (line in Coconut source)
    def __hash__(self):  #347 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #347 (line in Coconut source)
    if not TYPE_CHECKING:  #347 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #347 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #347 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #347 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tvar,) = _coconut.data_field_getters(1)  #347 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #347 (line in Coconut source)

    def __repr__(self) -> str:  #352 (line in Coconut source)
        return "<TQueue>"  #352 (line in Coconut source)


#: newTQueue :: STM (TQueue a)

newTQueue: STM = (fmap)(TQueue, newTVar(()))  #356 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #356 (line in Coconut source)

#: newTQueueIO :: IO (TQueue a)
newTQueueIO: IO = IO(lambda: TQueue(TVar(())))  #359 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #359 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def writeTQueue(q: TQueue, value: T.Any) -> STM:  #362 (line in Coconut source)
    """
    writeTQueue :: TQueue a -> a -> STM ()
    """  #365 (line in Coconut source)
    return _coconut_tail_call(modifyTVar, q.tvar, (_coconut_complex_partial(_coconut.operator.add, {1: (value,)}, 2, ())))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeTQueue)  #362 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def tryReadTQueue(q: TQueue) -> STM:  #369 (line in Coconut source)
    """
    tryReadTQueue :: TQueue a -> STM (Maybe a)
    """  #372 (line in Coconut source)
    return _coconut_tail_call(stateTVar, q.tvar, lambda xs: (Just(xs[0]), xs[1:]) if xs else (nothing, xs))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryReadTQueue)  #369 (line in Coconut source)


@_coconut_tco  #376 (line in Coconut source)
def readTQueue(q: TQueue) -> STM:  #376 (line in Coconut source)
    """
    readTQueue :: TQueue a -> STM a
    -- retries while q is empty
    """  #380 (line in Coconut source)
    return _coconut_tail_call((bind), tryReadTQueue(q), (lambda x: STM.__pure__(x.x) if (isinstance)(x, Just) else retry))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTQueue)  #376 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def flushTQueue(q: TQueue) -> STM:  #384 (line in Coconut source)
    """
    flushTQueue :: TQueue a -> STM [a]
    -- removes and returns everything in q
    """  #388 (line in Coconut source)
    return _coconut_tail_call(stateTVar, q.tvar, lambda xs: (list(xs), ()))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushTQueue)  #384 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def peekTQueue(q: TQueue) -> STM:  #392 (line in Coconut source)
    """
    peekTQueue :: TQueue a -> STM a
    """  #395 (line in Coconut source)
    return _coconut_tail_call((bind), readTVar(q.tvar), (lambda xs: STM.__pure__(xs[0]) if xs else retry))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(peekTQueue)  #392 (line in Coconut source)


def isEmptyTQueue(q: TQueue) -> STM:  #399 (line in Coconut source)
    """
    isEmptyTQueue :: TQueue a -> STM Bool
    """  #402 (line in Coconut source)
    return (fmap)(lambda xs: not xs, readTVar(q.tvar))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmptyTQueue)  #399 (line in Coconut source)


__all__ = ["STM", "asSTM", "atomically", "retry", "orElse", "check", "throwSTM", "catchSTM", "TVar", "newTVar", "newTVarIO", "readTVar", "readTVarIO", "writeTVar", "modifyTVar", "modifyTVar_", "stateTVar", "swapTVar", "TMVar", "newTMVar", "newEmptyTMVar", "newTMVarIO", "newEmptyTMVarIO", "takeTMVar", "tryTakeTMVar", "readTMVar", "tryReadTMVar", "putTMVar", "tryPutTMVar", "isEmptyTMVar", "TQueue", "newTQueue", "newTQueueIO", "writeTQueue", "readTQueue", "tryReadTQueue", "flushTQueue", "peekTQueue", "isEmptyTQueue"]  #406 (line in Coconut source)
