#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa9ac03ab

# Compiled with Coconut version 3.3.1-post_dev12
# This file was compiled from ../../../prelude-source/Control/Concurrent/Async.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Concurrent.Async (from the async package): running IO actions
concurrently and waiting for their results.

An Async is a thread running an action, with an STM transaction that
waits for its result, as in the async package; cancel throws
AsyncCancelled to the thread (see Control.Exception's throwTo), so race
cancels the loser, concurrently cancels the other action if one fails, and
withAsync cancels its action when the inner action finishes.

mapConcurrently and its relatives are built on Coconut's thread_map,
which runs a function over an iterable in a thread pool: results come back
in order, and an exception in any action is re-raised when the results are
collected (but, unlike the async package's, the other actions run to
completion rather than being cancelled).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev12', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #19 (line in Coconut source)

from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.base.types import either  #21 (line in Coconut source)
from prelude.base.classes import rebuild  #22 (line in Coconut source)
from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.classes import seqM  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.foldable import toList  #23 (line in Coconut source)
from prelude.base.io import IO  #24 (line in Coconut source)
from prelude.base.io import unIO  #24 (line in Coconut source)
from prelude.base.newtype import Wrapper  #25 (line in Coconut source)
from prelude.Control.Exception import AsyncException  #26 (line in Coconut source)
from prelude.Control.Exception import mask  #26 (line in Coconut source)
from prelude.Control.Exception import uninterruptibleMask_  #26 (line in Coconut source)
from prelude.Control.Exception import try_  #26 (line in Coconut source)
from prelude.Control.Exception import throwTo  #26 (line in Coconut source)
from prelude.Control.Exception import bracket  #26 (line in Coconut source)
from prelude.Control.Exception import onException  #26 (line in Coconut source)
from prelude.Control.Concurrent import ThreadId  #35 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #35 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #35 (line in Coconut source)
from prelude.Control.Concurrent.STM import STM  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM import orElse  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM import throwSTM  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM import newEmptyTMVarIO  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM import putTMVar  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTMVar  #36 (line in Coconut source)


class AsyncCancelled(AsyncException):  #48 (line in Coconut source)
    """The exception cancel throws to an Async's thread."""  #49 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #51 (line in Coconut source)
        return (isinstance)(other, AsyncCancelled)  #51 (line in Coconut source)


    def __hash__(self) -> int:  #53 (line in Coconut source)
        return hash(AsyncCancelled)  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)

class Async(_coconut.typing.NamedTuple("Async", [("asyncThreadId", 'ThreadId'), ("asyncWait", 'STM')])):  #56 (line in Coconut source)
    """
    data Async a = Async { asyncThreadId :: ThreadId, asyncWait :: STM (Either SomeException a) }
    -- a Functor, as in the async package (fmap applies to the result)
    """  #60 (line in Coconut source)

    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('asyncThreadId', 'asyncWait')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (asyncThreadId, asyncWait,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

    @_coconut_tco  #62 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Async:  #62 (line in Coconut source)
        return _coconut_tail_call_of(Async)(self.asyncThreadId, fmap(_coconut_partial(fmap, func), self.asyncWait))  #62 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  # type: ignore  #64 (line in Coconut source)
        return (isinstance)(other, Async) and self.asyncThreadId == other.asyncThreadId  # type: ignore  #64 (line in Coconut source)


    def __hash__(self) -> int:  #66 (line in Coconut source)
        return hash(self.asyncThreadId)  #66 (line in Coconut source)


    def __repr__(self) -> str:  #68 (line in Coconut source)
        return "<Async " + repr(self.asyncThreadId) + ">"  #68 (line in Coconut source)



@_coconut_tco  #71 (line in Coconut source)
def _async_using(fork: _coconut.typing.Callable[[IO], IO], action: T.Any) -> IO:  #71 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda var: (bind)(mask(lambda restore: fork((bind)(try_(restore(action), BaseException), (lambda result: atomically(putTMVar(var, result)))))), (lambda tid: pure(Async(tid, readTMVar(var)))))))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_async_using)  #71 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def async_(action: T.Any) -> IO:  #80 (line in Coconut source)
    """
    async :: IO a -> IO (Async a)
    -- starts action in a new thread
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(_async_using)(forkIO, action)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(async_)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def withAsync(action: T.Any, inner: _coconut.typing.Callable[[Async], T.Any]) -> IO:  #88 (line in Coconut source)
    """
    withAsync :: IO a -> (Async a -> IO b) -> IO b
    -- runs inner with action running in another thread, and cancels
    --  action when inner finishes (or raises)
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(async_(action), uninterruptibleCancel, inner)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAsync)  #88 (line in Coconut source)


def waitCatchSTM(a: Async) -> STM:  #97 (line in Coconut source)
    """
    waitCatchSTM :: Async a -> STM (Either SomeException a)
    """  #100 (line in Coconut source)
    return a.asyncWait  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatchSTM)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def waitSTM(a: Async) -> STM:  #104 (line in Coconut source)
    """
    waitSTM :: Async a -> STM a
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of((bind))(a.asyncWait, _coconut_partial(either, throwSTM, STM.__pure__))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitSTM)  #104 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def pollSTM(a: Async) -> STM:  #111 (line in Coconut source)
    """
    pollSTM :: Async a -> STM (Maybe (Either SomeException a))
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(fmap(Just, a.asyncWait), STM.__pure__(nothing))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pollSTM)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def wait(a: Async) -> IO:  #118 (line in Coconut source)
    """
    wait :: Async a -> IO a
    -- waits for a's result, re-raising the exception that ended it, if any
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitSTM(a))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #118 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def waitCatch(a: Async) -> IO:  #126 (line in Coconut source)
    """
    waitCatch :: Async a -> IO (Either SomeException a)
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitCatchSTM(a))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitCatch)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def poll(a: Async) -> IO:  #133 (line in Coconut source)
    """
    poll :: Async a -> IO (Maybe (Either SomeException a))
    -- Nothing if a hasn't finished
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(pollSTM(a))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(poll)  #133 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def cancelWith(a: Async, exc: BaseException) -> IO:  #141 (line in Coconut source)
    """
    cancelWith :: Exception e => Async a -> e -> IO ()
    -- throws exc to a's thread and waits for it to finish
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(throwTo(a.asyncThreadId, exc), waitCatch(a)), pure(()))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancelWith)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def cancel(a: Async) -> IO:  #149 (line in Coconut source)
    """
    cancel :: Async a -> IO ()
    -- throws AsyncCancelled to a's thread and waits for it to finish
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(cancelWith)(a, AsyncCancelled())  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cancel)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def uninterruptibleCancel(a: Async) -> IO:  #157 (line in Coconut source)
    """
    uninterruptibleCancel :: Async a -> IO ()
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask_)(cancel(a))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleCancel)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def waitEitherSTM(a: Async, b: Async) -> STM:  #164 (line in Coconut source)
    """
    waitEitherSTM :: Async a -> Async b -> STM (Either a b)
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(orElse)(fmap(Left, waitSTM(a)), fmap(Right, waitSTM(b)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherSTM)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def waitEither(a: Async, b: Async) -> IO:  #171 (line in Coconut source)
    """
    waitEither :: Async a -> Async b -> IO (Either a b)
    -- the result of whichever finishes first
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitEitherSTM(a, b))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither)  #171 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def waitEitherCatch(a: Async, b: Async) -> IO:  #179 (line in Coconut source)
    """
    waitEitherCatch :: Async a -> Async b -> IO (Either (Either SomeException a) (Either SomeException b))
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(orElse(fmap(Left, waitCatchSTM(a)), fmap(Right, waitCatchSTM(b))))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEitherCatch)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def waitEither_(a: Async, b: Async) -> IO:  #186 (line in Coconut source)
    """
    waitEither_ :: Async a -> Async b -> IO ()
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(waitEither(a, b), pure(()))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitEither_)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def waitBothSTM(a: Async, b: Async) -> STM:  #193 (line in Coconut source)
    """
    waitBothSTM :: Async a -> Async b -> STM (a, b)
    -- re-raises the first exception from either, without waiting for the
    --  other
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of((bind))(orElse(waitSTM(a), (seqM)(waitSTM(b), retry)), (lambda x: (bind)(waitSTM(b), (lambda y: STM.__pure__((x, y))))))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBothSTM)  #193 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def waitBoth(a: Async, b: Async) -> IO:  #202 (line in Coconut source)
    """
    waitBoth :: Async a -> Async b -> IO (a, b)
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitBothSTM(a, b))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitBoth)  #202 (line in Coconut source)


def waitAnySTM(asyncs: _coconut.typing.Iterable[Async]) -> STM:  #209 (line in Coconut source)
    """
    waitAnySTM :: [Async a] -> STM (Async a, a)
    """  #212 (line in Coconut source)
    return reduce(orElse, [fmap(lambda x: (a, x), waitSTM(a)) for a in asyncs], retry)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnySTM)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def waitAny(asyncs: _coconut.typing.Iterable[Async]) -> IO:  #216 (line in Coconut source)
    """
    waitAny :: [Async a] -> IO (Async a, a)
    -- the first of asyncs to finish, and its result
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitAnySTM(asyncs))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAny)  #216 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def waitAnyCatch(asyncs: _coconut.typing.Iterable[Async]) -> IO:  #224 (line in Coconut source)
    """
    waitAnyCatch :: [Async a] -> IO (Async a, Either SomeException a)
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(reduce(orElse, [fmap(lambda x: (a, x), waitCatchSTM(a)) for a in asyncs], retry))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCatch)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def waitAnyCancel(asyncs: _coconut.typing.Iterable[Async]) -> IO:  #231 (line in Coconut source)
    """
    waitAnyCancel :: [Async a] -> IO (Async a, a)
    -- waitAny, then cancels all of asyncs
    """  #235 (line in Coconut source)
    xs = tuple(asyncs)  #236 (line in Coconut source)
    return _coconut_tail_call_of((bind))(onException(waitAny(xs), _cancel_all(xs)), (lambda result: (seqM)(_cancel_all(xs), pure(result))))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitAnyCancel)  #231 (line in Coconut source)


def _cancel_all(asyncs: T.Tuple[Async, ...]) -> IO:  #240 (line in Coconut source)
    return reduce(seqM, [cancel(a) for a in asyncs], pure(()))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cancel_all)  #240 (line in Coconut source)


class ExceptionInLinkedThread(Exception):  #244 (line in Coconut source)
    """
    data ExceptionInLinkedThread = forall a . ExceptionInLinkedThread (Async a) SomeException
    -- what link throws to the linking thread (a class rather than a data
    --  type, since a data type, being a tuple, can't also be an Exception)
    """  #249 (line in Coconut source)

    def __init__(self, linked: Async, exc: BaseException) -> None:  #251 (line in Coconut source)
        super().__init__(linked, exc)  #252 (line in Coconut source)


    @property  #254 (line in Coconut source)
    def linked(self) -> Async:  #255 (line in Coconut source)
        return self.args[0]  #255 (line in Coconut source)


    @property  #257 (line in Coconut source)
    def exc(self) -> BaseException:  #258 (line in Coconut source)
        return self.args[1]  #258 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #258 (line in Coconut source)

@_coconut_tco  #261 (line in Coconut source)
def link(a: Async) -> IO:  #261 (line in Coconut source)
    """
    link :: Async a -> IO ()
    -- re-raises any exception that ends a (except AsyncCancelled) in this
    --  thread, wrapped in ExceptionInLinkedThread
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(myThreadId, (lambda me: forkIO((bind)(waitCatch(a), (lambda result: (throwTo(me, ExceptionInLinkedThread(a, result.x)) if (isinstance)(result, Left) and not ((isinstance)(result.x, AsyncCancelled)) else pure(()))))))), pure(()))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #261 (line in Coconut source)


def _run_all(actions: _coconut.typing.Iterable[T.Any]) -> T.Tuple[T.Any, ...]:  #274 (line in Coconut source)
    return (tuple)(thread_map(unIO, actions))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_all)  #274 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _map_concurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #278 (line in Coconut source)
    if (isinstance)(xs, _Mapping):  #279 (line in Coconut source)
        return _coconut_frozendict({k: v for k, v in zip(xs.keys(), _run_all((map)(func, xs.values())))})  #280 (line in Coconut source)
    results = _run_all((map)(func, toList(xs)))  #281 (line in Coconut source)
    if (hasattr)(xs, "__traverse__"):  #282 (line in Coconut source)
# rebuild a general Traversable by traversing it with a supply of results
        from prelude.Control.Monad.State import evalState  #284 (line in Coconut source)
        from prelude.Control.Monad.State import state  #284 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #285 (line in Coconut source)
            if TYPE_CHECKING:  #285 (line in Coconut source)
                _ = _coconut.typing.cast(_coconut.typing.Any, None)  #285 (line in Coconut source)
            else:  #285 (line in Coconut source)
                try: _ = _coconut_lambda_locals_0['_'] if '_' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #285 (line in Coconut source)
                except _coconut.NameError: pass  #285 (line in Coconut source)
            @_coconut_mark_as_match  #285 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #285 (line in Coconut source)
                _coconut_match_check_0 = False  #285 (line in Coconut source)
                _coconut_match_temp_0 = False  #285 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_match_set_name_rs = _coconut_sentinel  #285 (line in Coconut source)
                if TYPE_CHECKING:  #285 (line in Coconut source)
                    r = _coconut_sentinel  #285 (line in Coconut source)
                    rs = _coconut_sentinel  #285 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #285 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #285 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #285 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #285 (line in Coconut source)
                if _coconut_match_args_len == 1:  #285 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable):  #285 (line in Coconut source)
                        _coconut_match_temp_0 = not (_coconut.isinstance(_coconut_match_args[0], (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)  #285 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.list(_coconut_match_args[0])  #285 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_1) >= 1:  #285 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_1[0]  #285 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[1:]  #285 (line in Coconut source)
                            _coconut_match_set_name_rs = _coconut_match_temp_2  #285 (line in Coconut source)
                            if not _coconut_match_kwargs:  #285 (line in Coconut source)
                                _coconut_match_check_0 = True  #285 (line in Coconut source)
                if _coconut_match_check_0:  #285 (line in Coconut source)
                    if _coconut_match_set_name_r is not _coconut_sentinel:  #285 (line in Coconut source)
                        r = _coconut_match_set_name_r  #285 (line in Coconut source)
                    if _coconut_match_set_name_rs is not _coconut_sentinel:  #285 (line in Coconut source)
                        rs = _coconut_match_set_name_rs  #285 (line in Coconut source)
                if _coconut_match_check_0 and (_coconut_match_temp_0):  #285 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return evalState(xs.__traverse__(_ => state(def ((r, *rs)) => (r, rs))), results)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #285 (line in Coconut source)
                if _coconut_match_check_0 is False:  #285 (line in Coconut source)
                    raise _coconut_FunctionMatchError('return evalState(xs.__traverse__(_ => state(def ((r, *rs)) => (r, rs))), results)', _coconut_match_args)  #285 (line in Coconut source)
                return (r, rs)  #285 (line in Coconut source)

            return _coconut_lambda_0  #285 (line in Coconut source)
        return _coconut_tail_call_of(evalState)(xs.__traverse__(lambda _: state(_coconut_lambda_builder_0(_coconut.locals(), None if TYPE_CHECKING else (lambda: (lambda: _, ))))), results)  #285 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(xs, results)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_concurrently)  #278 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def mapConcurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> IO:  #289 (line in Coconut source)
    """
    mapConcurrently :: Traversable t => (a -> IO b) -> t a -> IO (t b)
    -- runs func(x) for every x at once, and collects the results in the
    --  shape of xs
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _map_concurrently(func, xs))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConcurrently)  #289 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def mapConcurrently_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> IO:  #298 (line in Coconut source)
    """
    mapConcurrently_ :: Foldable f => (a -> IO b) -> f a -> IO ()
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_all((map)(func, toList(xs))) and ())  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConcurrently_)  #298 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def forConcurrently(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #305 (line in Coconut source)
    """
    forConcurrently :: Traversable t => t a -> (a -> IO b) -> IO (t b)
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently)(func, xs)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently)  #305 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def forConcurrently_(xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> IO:  #312 (line in Coconut source)
    """
    forConcurrently_ :: Foldable f => f a -> (a -> IO b) -> IO ()
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(mapConcurrently_)(func, xs)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forConcurrently_)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def replicateConcurrently(n: int, action: T.Any) -> IO:  #319 (line in Coconut source)
    """
    replicateConcurrently :: Int -> IO a -> IO [a]
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (list)(_run_all((action,) * max(n, 0))))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently)  #319 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def replicateConcurrently_(n: int, action: T.Any) -> IO:  #326 (line in Coconut source)
    """
    replicateConcurrently_ :: Int -> IO a -> IO ()
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _run_all((action,) * max(n, 0)) and ())  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateConcurrently_)  #326 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def concurrently(a: T.Any, b: T.Any) -> IO:  #333 (line in Coconut source)
    """
    concurrently :: IO a -> IO b -> IO (a, b)
    -- runs a and b at once; if either raises, the other is cancelled and
    --  the exception re-raised
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(a, lambda aa: withAsync(b, lambda bb: waitBoth(aa, bb)))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently)  #333 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def concurrently_(a: T.Any, b: T.Any) -> IO:  #342 (line in Coconut source)
    """
    concurrently_ :: IO a -> IO b -> IO ()
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(concurrently(a, b), pure(()))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concurrently_)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def race(a: T.Any, b: T.Any) -> IO:  #349 (line in Coconut source)
    """
    race :: IO a -> IO b -> IO (Either a b)
    -- runs a and b at once, and returns Left(result of a) or
    --  Right(result of b), whichever finishes first, cancelling the other
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(withAsync)(a, lambda aa: withAsync(b, lambda bb: waitEither(aa, bb)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race)  #349 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def race_(a: T.Any, b: T.Any) -> IO:  #358 (line in Coconut source)
    """
    race_ :: IO a -> IO b -> IO ()
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(race(a, b), pure(()))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(race_)  #358 (line in Coconut source)


class Concurrently(_coconut.collections.namedtuple("Concurrently", ('runConcurrently',)), Wrapper):  #365 (line in Coconut source)
    """
    newtype Concurrently a = Concurrently {runConcurrently :: IO a}
    -- an Applicative whose (<*>) runs both sides concurrently, and an
    --  Alternative whose (<|>) races them, so that e.g.
    --  traverse(Concurrently ..> ..., xs) runs everything at once
    """  #371 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ('runConcurrently',)  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #365 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrently,) = _coconut.data_field_getters(1)  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)

    @_coconut_tco  #372 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> Concurrently:  #372 (line in Coconut source)
        return _coconut_tail_call_of(Concurrently)(fmap(func, self.runConcurrently))  #372 (line in Coconut source)


    @staticmethod  #374 (line in Coconut source)
    @_coconut_tco  #375 (line in Coconut source)
    def __pure__(x: T.Any) -> Concurrently:  #375 (line in Coconut source)
        return _coconut_tail_call_of(Concurrently)(IO(lambda: x))  #375 (line in Coconut source)


    @_coconut_tco  #377 (line in Coconut source)
    def __ap__(self, other: Concurrently) -> Concurrently:  #377 (line in Coconut source)
        if TYPE_CHECKING:  #378 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #378 (line in Coconut source)
        else:  #378 (line in Coconut source)
            @_coconut_tco  #378 (line in Coconut source)
            @_coconut_mark_as_match  #378 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)
                _coconut_match_check_1 = False  #378 (line in Coconut source)
                _coconut_match_temp_3 = False  #378 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #378 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #378 (line in Coconut source)
                if TYPE_CHECKING:  #378 (line in Coconut source)
                    f = _coconut_sentinel  #378 (line in Coconut source)
                    x = _coconut_sentinel  #378 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #378 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #378 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #378 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
                if _coconut_match_args_len == 1:  #378 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #378 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #378 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)  #378 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_4[0]  #378 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[1]  #378 (line in Coconut source)
                        if not _coconut_match_kwargs:  #378 (line in Coconut source)
                            _coconut_match_check_1 = True  #378 (line in Coconut source)
                if _coconut_match_check_1:  #378 (line in Coconut source)
                    if _coconut_match_set_name_f is not _coconut_sentinel:  #378 (line in Coconut source)
                        f = _coconut_match_set_name_f  #378 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #378 (line in Coconut source)
                        x = _coconut_match_set_name_x  #378 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_3):  #378 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #378 (line in Coconut source)
                if _coconut_match_check_1 is False:  #378 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))', _coconut_match_args)  #378 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #378 (line in Coconut source)

        return _coconut_tail_call_of(Concurrently)((fmap)(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1), concurrently(self.runConcurrently, other.runConcurrently)))  #378 (line in Coconut source)


    @_coconut_tco  #380 (line in Coconut source)
    def __alt__(self, other: Concurrently) -> Concurrently:  #380 (line in Coconut source)
        return _coconut_tail_call_of(Concurrently)((fmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), race(self.runConcurrently, other.runConcurrently)))  #381 (line in Coconut source)


    @_coconut_tco  #383 (line in Coconut source)
    def __mappend__(self, other: Concurrently) -> Concurrently:  #383 (line in Coconut source)
        from prelude.base.classes import mappend  #384 (line in Coconut source)
        if TYPE_CHECKING:  #385 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #385 (line in Coconut source)
        else:  #385 (line in Coconut source)
            @_coconut_tco  #385 (line in Coconut source)
            @_coconut_mark_as_match  #385 (line in Coconut source)
            def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #385 (line in Coconut source)
                _coconut_match_check_2 = False  #385 (line in Coconut source)
                _coconut_match_temp_5 = False  #385 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #385 (line in Coconut source)
                if TYPE_CHECKING:  #385 (line in Coconut source)
                    x = _coconut_sentinel  #385 (line in Coconut source)
                    y = _coconut_sentinel  #385 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #385 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #385 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #385 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #385 (line in Coconut source)
                if _coconut_match_args_len == 1:  #385 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #385 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2):  #385 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)  #385 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #385 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_6[1]  #385 (line in Coconut source)
                        if not _coconut_match_kwargs:  #385 (line in Coconut source)
                            _coconut_match_check_2 = True  #385 (line in Coconut source)
                if _coconut_match_check_2:  #385 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #385 (line in Coconut source)
                        x = _coconut_match_set_name_x  #385 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #385 (line in Coconut source)
                        y = _coconut_match_set_name_y  #385 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_5):  #385 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((x, y)) => mappend(x, y)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #385 (line in Coconut source)
                if _coconut_match_check_2 is False:  #385 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((x, y)) => mappend(x, y)))', _coconut_match_args)  #385 (line in Coconut source)
                return _coconut_tail_call_of(mappend)(x, y)  #385 (line in Coconut source)

        return _coconut_tail_call_of(Concurrently)((fmap)(((lambda _coconut_lambda_arg_0: ([(mappend(x, y)) for [x, y] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2), concurrently(self.runConcurrently, other.runConcurrently)))  #385 (line in Coconut source)



runConcurrently = ((lambda _coconut_obj: _coconut_obj.runConcurrently) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrently"))  #388 (line in Coconut source)
asyncThreadId = ((lambda _coconut_obj: _coconut_obj.asyncThreadId) if TYPE_CHECKING else _coconut.operator.attrgetter("asyncThreadId"))  #389 (line in Coconut source)


__all__ = ["Async", "AsyncCancelled", "async_", "withAsync", "asyncThreadId", "wait", "waitCatch", "poll", "cancel", "cancelWith", "uninterruptibleCancel", "waitSTM", "waitCatchSTM", "pollSTM", "waitEither", "waitEitherCatch", "waitEither_", "waitEitherSTM", "waitBoth", "waitBothSTM", "waitAny", "waitAnyCatch", "waitAnyCancel", "waitAnySTM", "link", "ExceptionInLinkedThread", "mapConcurrently", "mapConcurrently_", "forConcurrently", "forConcurrently_", "replicateConcurrently", "replicateConcurrently_", "concurrently", "concurrently_", "race", "race_", "Concurrently", "runConcurrently"]  #392 (line in Coconut source)
