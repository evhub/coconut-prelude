#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x63703557

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../prelude-source/Control/Exception/Safe.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Exception.Safe (the safe-exceptions package): exceptions where the
functions that recover from them (catch, handle, try_, ...) leave alone the
asynchronous ones, which other threads threw (killThread, timeout, cancel, or
Ctrl-C), and the ones that clean up (bracket, finally_, ...) can't have their
cleanup interrupted.

    # never keeps a thread that's being cancelled from stopping
    catchAny(action, exc => putStrLn("oops: " + str(exc)))

As in Haskell, whether an exception is asynchronous goes by its type, so throwTo
wraps ones that aren't of an asynchronous type, and throwIO ones that are. If
both an action and its cleanup throw, it's the action's exception that
continues.

All of these work in any MonadCatch, such as a StateT over IO. As in
Control.Exception, a handler's type annotation says what it catches
(any Exception if there isn't one).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.classes import bind  #23 (line in Coconut source)
from prelude.base.classes import fmap  #23 (line in Coconut source)
from prelude.base.classes import liftIO  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.classes import seqM  #23 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.base.types import maybe  #24 (line in Coconut source)
from prelude.Control.DeepSeq import force  #25 (line in Coconut source)
from prelude.Control.Exception import SomeAsyncException  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Control.Exception import Handler  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Control.Exception import _handled_type  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Control.Exception import assert_  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Control.Exception import displayException  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Control.Exception import evaluate  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Control.Exception import throw as _throw  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Control.Exception import throwTo as _throwTo  # NOQA (re-exported)  #26 (line in Coconut source)
from prelude.Control.Monad.Catch import ExitCase  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import ExitCaseException  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import ExitCaseSuccess  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import MonadCatch  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import MonadMask  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import MonadThrow  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import _catch_type  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import _first_handler  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import catch as catchAsync  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import catchAll  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import catches as catchesAsync  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import catchIOError  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import generalBracket  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import handle as handleAsync  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import handleIOError  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import mask  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import mask_  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM as _throwM  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import try_ as tryAsync  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import uninterruptibleMask  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.Control.Monad.Catch import uninterruptibleMask_  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  # NOQA (re-exported)  #36 (line in Coconut source)
from prelude.GHC.Stack import CallStack  #59 (line in Coconut source)
from prelude.GHC.Stack import callStack  #59 (line in Coconut source)
from prelude.GHC.Stack import prettyCallStack  #59 (line in Coconut source)


# Synchronous and asynchronous exceptions:


class SyncExceptionWrapper(Exception):  #65 (line in Coconut source)
    """
    data SyncExceptionWrapper = forall e. Exception e => SyncExceptionWrapper e
    -- an asynchronous exception that was thrown synchronously
    """  #69 (line in Coconut source)

    def __init__(self, exception: BaseException) -> None:  #71 (line in Coconut source)
        super().__init__(exception)  #72 (line in Coconut source)
        self.exception = exception  #73 (line in Coconut source)


    def __str__(self) -> str:  #75 (line in Coconut source)
        return str(self.exception)  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __displayException__(self) -> str:  #77 (line in Coconut source)
        return _coconut_tail_call_of(displayException)(self.exception)  #77 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #77 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #77 (line in Coconut source)

class AsyncExceptionWrapper(SomeAsyncException):  #80 (line in Coconut source)
    """
    data AsyncExceptionWrapper = forall e. Exception e => AsyncExceptionWrapper e
    -- a synchronous exception that was thrown to another thread
    """  #84 (line in Coconut source)

    def __init__(self, exception: BaseException) -> None:  #86 (line in Coconut source)
        super().__init__(exception)  #87 (line in Coconut source)
        self.exception = exception  #88 (line in Coconut source)


    def __str__(self) -> str:  #90 (line in Coconut source)
        return str(self.exception)  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __displayException__(self) -> str:  #92 (line in Coconut source)
        return _coconut_tail_call_of(displayException)(self.exception)  #92 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #92 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #92 (line in Coconut source)

def isAsyncException(exc: BaseException) -> bool:  #95 (line in Coconut source)
    """
    isAsyncException :: Exception e => e -> Bool
    -- whether an exception is of a type that's thrown to other threads
    """  #99 (line in Coconut source)
    return (isinstance)(exc, (SomeAsyncException, KeyboardInterrupt))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAsyncException)  #95 (line in Coconut source)


def isSyncException(exc: BaseException) -> bool:  #103 (line in Coconut source)
    """
    isSyncException :: Exception e => e -> Bool
    """  #106 (line in Coconut source)
    return not isAsyncException(exc)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSyncException)  #103 (line in Coconut source)


def toSyncException(exc: BaseException) -> BaseException:  #110 (line in Coconut source)
    """
    toSyncException :: Exception e => e -> SomeException
    -- wraps an asynchronous exception in a SyncExceptionWrapper
    """  #114 (line in Coconut source)
    return exc if isSyncException(exc) else SyncExceptionWrapper(exc)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSyncException)  #110 (line in Coconut source)


def toAsyncException(exc: BaseException) -> BaseException:  #118 (line in Coconut source)
    """
    toAsyncException :: Exception e => e -> SomeException
    -- wraps a synchronous exception in an AsyncExceptionWrapper
    """  #122 (line in Coconut source)
    return exc if isAsyncException(exc) else AsyncExceptionWrapper(exc)  #123 (line in Coconut source)


# Throwing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAsyncException)  #118 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def throwM(exc: BaseException) -> T.Any:  #129 (line in Coconut source)
    """
    throwM :: (MonadThrow m, Exception e) => e -> m a
    -- throws an exception synchronously
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(_throwM)(toSyncException(exc))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwM)  #129 (line in Coconut source)


throwIO = throwM  #137 (line in Coconut source)
throw = throwM  #138 (line in Coconut source)


class StringException(Exception):  #141 (line in Coconut source)
    """
    data StringException = StringException String CallStack
    -- what throwString throws
    """  #145 (line in Coconut source)

    def __init__(self, message: str, stack: CallStack) -> None:  #147 (line in Coconut source)
        super().__init__(message)  #148 (line in Coconut source)
        self.message = message  #149 (line in Coconut source)
        self.stack = stack  #150 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #152 (line in Coconut source)
        return ((isinstance)(other, StringException) and self.message == other.message)  #153 (line in Coconut source)


    def __hash__(self) -> int:  #156 (line in Coconut source)
        return hash(self.message)  #156 (line in Coconut source)


    def __str__(self) -> str:  #158 (line in Coconut source)
        return (f"throwString called with:\n\n{self.message}\n{prettyCallStack(self.stack)}")  #159 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #158 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #158 (line in Coconut source)

def stringException(msg: str) -> StringException:  #163 (line in Coconut source)
    """
    stringException :: HasCallStack => String -> StringException
    """  #166 (line in Coconut source)
    return StringException(msg, callStack())  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringException)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def throwString(msg: str) -> T.Any:  #170 (line in Coconut source)
    """
    throwString :: (MonadThrow m, HasCallStack) => String -> m a
    -- a convenience for when there's no better exception to throw
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(throwM)(StringException(msg, callStack()))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwString)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def throwTo(thread: T.Any, exc: BaseException) -> T.Any:  #178 (line in Coconut source)
    """
    throwTo :: (Exception e, MonadIO m) => ThreadId -> e -> m ()
    -- throws an exception to another thread, asynchronously
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_throwTo(thread, toAsyncException(exc)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwTo)  #178 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def impureThrow(exc: BaseException) -> T.Any:  #186 (line in Coconut source)
    """
    impureThrow :: Exception e => e -> a
    -- raises an exception right away
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_throw)(toSyncException(exc))  #191 (line in Coconut source)


# Catching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impureThrow)  #186 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _catch_sync(exc_type: T.Any, m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #197 (line in Coconut source)
    return _coconut_tail_call_of(_catch_type)(  #198 (line in Coconut source)
        exc_type, m, lambda exc: handler(exc) if isSyncException(exc) else _throwM(exc))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_sync)  #197 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _deeply(m: T.Any) -> T.Any:  #203 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: liftIO(evaluate(lambda: force(x)))))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deeply)  #203 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def catch(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #206 (line in Coconut source)
    """
    catch :: (MonadCatch m, Exception e) => m a -> (e -> m a) -> m a
    -- catches only synchronous exceptions
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(_catch_sync)(_handled_type(handler), m, handler)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #206 (line in Coconut source)


catchIO = catchIOError  #214 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def catchAny(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #217 (line in Coconut source)
    """
    catchAny :: MonadCatch m => m a -> (SomeException -> m a) -> m a
    -- catches every synchronous exception
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(_catch_sync)(BaseException, m, handler)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchAny)  #217 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def catchDeep(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #225 (line in Coconut source)
    """
    catchDeep :: (MonadCatch m, MonadIO m, Exception e, NFData a) => m a -> (e -> m a) -> m a
    -- also catches exceptions from evaluating all of the result
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(catch)(_deeply(m), handler)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchDeep)  #225 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def catchAnyDeep(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #233 (line in Coconut source)
    """
    catchAnyDeep :: (MonadCatch m, MonadIO m, NFData a) => m a -> (SomeException -> m a) -> m a
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(catchAny)(_deeply(m), handler)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchAnyDeep)  #233 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def catchJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #240 (line in Coconut source)
    """
    catchJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> m a -> (b -> m a) -> m a
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(_catch_sync)(_handled_type(pred), m, lambda exc: maybe(_throwM(exc), handler, pred(exc)))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #247 (line in Coconut source)
    """
    handle :: (MonadCatch m, Exception e) => (e -> m a) -> m a -> m a
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(catch)(m, handler)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #247 (line in Coconut source)


handleIO = handleIOError  #254 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def handleAny(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #257 (line in Coconut source)
    """
    handleAny :: MonadCatch m => (SomeException -> m a) -> m a -> m a
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(catchAny)(m, handler)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleAny)  #257 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def handleDeep(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #264 (line in Coconut source)
    """
    handleDeep :: (MonadCatch m, Exception e, MonadIO m, NFData a) => (e -> m a) -> m a -> m a
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(catchDeep)(m, handler)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleDeep)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def handleAnyDeep(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #271 (line in Coconut source)
    """
    handleAnyDeep :: (MonadCatch m, MonadIO m, NFData a) => (SomeException -> m a) -> m a -> m a
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(catchAnyDeep)(m, handler)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleAnyDeep)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def handleJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #278 (line in Coconut source)
    """
    handleJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> (b -> m a) -> m a -> m a
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, m, handler)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def try_(m: T.Any, exc_type: T.Any=Exception) -> T.Any:  #285 (line in Coconut source)
    """
    try :: (MonadCatch m, Exception e) => m a -> m (Either e a)
    -- catches synchronous exceptions of type exc_type (by default, any
    --  Exception)
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(_catch_sync)(exc_type, fmap(Right, m), _coconut_base_compose(Left, (pure, 0, False)))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #285 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def tryIO(m: T.Any) -> T.Any:  #294 (line in Coconut source)
    """
    tryIO :: MonadCatch m => m a -> m (Either IOException a)
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(try_)(m, OSError)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryIO)  #294 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def tryAny(m: T.Any) -> T.Any:  #301 (line in Coconut source)
    """
    tryAny :: MonadCatch m => m a -> m (Either SomeException a)
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(try_)(m, BaseException)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryAny)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def tryDeep(m: T.Any, exc_type: T.Any=Exception) -> T.Any:  #308 (line in Coconut source)
    """
    tryDeep :: (MonadCatch m, MonadIO m, Exception e, NFData a) => m a -> m (Either e a)
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(try_)(_deeply(m), exc_type)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryDeep)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def tryAnyDeep(m: T.Any) -> T.Any:  #315 (line in Coconut source)
    """
    tryAnyDeep :: (MonadCatch m, MonadIO m, NFData a) => m a -> m (Either SomeException a)
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(tryAny)(_deeply(m))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryAnyDeep)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], m: T.Any) -> T.Any:  #322 (line in Coconut source)
    """
    tryJust :: (MonadCatch m, Exception e) => (e -> Maybe b) -> m a -> m (Either b a)
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, fmap(Right, m), _coconut_base_compose(Left, (pure, 0, False)))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #322 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def catches(m: T.Any, handlers: _coconut.typing.Iterable[Handler[T.Any]]) -> T.Any:  #329 (line in Coconut source)
    """
    catches :: (MonadCatch m, MonadThrow m) => m a -> [Handler m a] -> m a
    -- handles a synchronous exception with the first handler that catches
    --  its type
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(catchAny)(m, _coconut_partial(_first_handler, tuple(handlers)))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #329 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def catchesDeep(m: T.Any, handlers: _coconut.typing.Iterable[Handler[T.Any]]) -> T.Any:  #338 (line in Coconut source)
    """
    catchesDeep :: (MonadCatch m, MonadThrow m, MonadIO m, NFData a) => m a -> [Handler m a] -> m a
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(catches)(_deeply(m), handlers)  #342 (line in Coconut source)


# Cleaning up:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchesDeep)  #338 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def _quietly(m: T.Any) -> T.Any:  #348 (line in Coconut source)
    """Runs a cleanup, ignoring its exceptions, since there already is one."""  #349 (line in Coconut source)
    return _coconut_tail_call_of(catchAll)(uninterruptibleMask_(m), lambda _: pure(()))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quietly)  #348 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def bracketWithError(  #353 (line in Coconut source)
    before: T.Any,  #354 (line in Coconut source)
    after: _coconut.typing.Callable[[Maybe[BaseException], T.Any], T.Any],  #355 (line in Coconut source)
    use: _coconut.typing.Callable[[T.Any], T.Any]  #356 (line in Coconut source)
    ) -> T.Any:  #357 (line in Coconut source)
    """
    bracketWithError :: MonadMask m => m a -> (Maybe SomeException -> a -> m b) -> (a -> m c) -> m c
    -- a bracket whose cleanup also gets the exception, if there was one
    """  #361 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), generalBracket(before, _coconut_partial(_release, after), use))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketWithError)  #353 (line in Coconut source)


if TYPE_CHECKING:  #365 (line in Coconut source)
    @_coconut_tco  #365 (line in Coconut source)
    def _release(after: _coconut.typing.Callable[[Maybe[BaseException], T.Any], T.Any], x: T.Any, exited: ExitCase) -> T.Any:  #365 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ExitCaseException, 'ExitCaseException', 1)  # type: _coconut_matched_fields  #371 (line in Coconut source)
        if _coconut.isinstance(exited, ExitCaseException):  #371 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(ExitCaseException)(exited))[0]  #371 (line in Coconut source)
            return _quietly(after(Just(exc), x))  #371 (line in Coconut source)
        return uninterruptibleMask_(after(nothing, x))  #372 (line in Coconut source)


else:  #365 (line in Coconut source)
    @_coconut_tco  #365 (line in Coconut source)
    @_coconut_match_params('3 after, x, exited', {"after": '_coconut.typing.Callable[[Maybe[BaseException], T.Any], T.Any]', "x": 'T.Any', "exited": 'ExitCase', "return": 'T.Any'})  #365 (line in Coconut source)
    def _release(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #365 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #365 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #365 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #365 (line in Coconut source)
        if not _coconut_match_check_0:  #371 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("after" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs):  #371 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_args[0]  #371 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #371 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #371 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ExitCaseException):  #371 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ExitCaseException, 'ExitCaseException', 1)  # type: _coconut_matched_fields  #371 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #371 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_1[0]  #371 (line in Coconut source)
                        if not _coconut_match_kwargs:  #371 (line in Coconut source)
                            _coconut_match_check_0 = True  #371 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #371 (line in Coconut source)
                        _coconut_match_check_0 = None  #371 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ExitCaseException, 'ExitCaseException', 1, ())  #371 (line in Coconut source)
            if _coconut_match_check_0:  #371 (line in Coconut source)
                after = _coconut_match_set_name_after  #371 (line in Coconut source)
                x = _coconut_match_set_name_x  #371 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #371 (line in Coconut source)

                return _coconut_tail_call_of(_quietly)(after(Just(exc), x))  #371 (line in Coconut source)

        if not _coconut_match_check_0:  #372 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("after" not in _coconut_match_kwargs) and ("x" not in _coconut_match_kwargs):  #372 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_args[0]  #372 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[1]  #372 (line in Coconut source)
                if not _coconut_match_kwargs:  #372 (line in Coconut source)
                    _coconut_match_check_0 = True  #372 (line in Coconut source)
            if _coconut_match_check_0:  #372 (line in Coconut source)
                after = _coconut_match_set_name_after  #372 (line in Coconut source)
                x = _coconut_match_set_name_x  #372 (line in Coconut source)

                return _coconut_tail_call_of(uninterruptibleMask_)(after(nothing, x))  #372 (line in Coconut source)



        if not _coconut_match_check_0:  #365 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _release', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #365 (line in Coconut source)




@_coconut_tco  #375 (line in Coconut source)
def bracket(before: T.Any, after: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #375 (line in Coconut source)
    """
    bracket :: MonadMask m => m a -> (a -> m b) -> (a -> m c) -> m c
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(bracketWithError)(before, lambda _, x: after(x), use)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #375 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def bracket_(before: T.Any, after: T.Any, m: T.Any) -> T.Any:  #382 (line in Coconut source)
    """
    bracket_ :: MonadMask m => m a -> m b -> m c -> m c
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: m)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #382 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def finally_(m: T.Any, after: T.Any) -> T.Any:  #389 (line in Coconut source)
    """
    finally :: MonadMask m => m a -> m b -> m a
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(bracket_)(pure(()), after, m)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #389 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def withException(m: T.Any, after: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #396 (line in Coconut source)
    """
    withException :: (MonadMask m, Exception e) => m a -> (e -> m b) -> m a
    -- runs a cleanup that gets the exception, if there's one of its type,
    --  synchronous or not, which then continues
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: _catch_type(  #402 (line in Coconut source)
        _handled_type(after), restore(m), lambda exc: (seqM)(_quietly(after(exc)), _throwM(exc))))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withException)  #396 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def onException(m: T.Any, after: T.Any) -> T.Any:  #407 (line in Coconut source)
    """
    onException :: MonadMask m => m a -> m b -> m a
    -- runs a cleanup if there's an exception, synchronous or not
    """  #411 (line in Coconut source)
    def _coconut_lambda_0(_: BaseException):  #412 (line in Coconut source)
        return after  #412 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"BaseException": lambda: BaseException})  #412 (line in Coconut source)



    return _coconut_tail_call_of(withException)(m, _coconut_lambda_0)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #407 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def bracketOnError(before: T.Any, after: _coconut.typing.Callable[[T.Any], T.Any], use: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #415 (line in Coconut source)
    """
    bracketOnError :: MonadMask m => m a -> (a -> m b) -> (a -> m c) -> m c
    -- a bracket that only cleans up if the use fails
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((0)), generalBracket(before, _coconut_partial(_release_on_error, after), use))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #415 (line in Coconut source)


if TYPE_CHECKING:  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def _release_on_error(after: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any, exited: ExitCase) -> T.Any:  #423 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, ExitCaseSuccess, 'ExitCaseSuccess', 1)  # type: _coconut_matched_fields  #425 (line in Coconut source)
        if _coconut.isinstance(exited, ExitCaseSuccess):  #425 (line in Coconut source)
            return pure(())  #425 (line in Coconut source)
        return _release(lambda _, y: after(y), x, exited)  #426 (line in Coconut source)


else:  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    @_coconut_match_params('0 after, x, exited', {"after": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "exited": 'ExitCase', "return": 'T.Any'})  #423 (line in Coconut source)
    def _release_on_error(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #423 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #423 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #423 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #423 (line in Coconut source)
        if not _coconut_match_check_1:  #425 (line in Coconut source)
            if _coconut_match_args_len == 3:  #425 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #425 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ExitCaseSuccess):  #425 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ExitCaseSuccess, 'ExitCaseSuccess', 1)  # type: _coconut_matched_fields  #425 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #425 (line in Coconut source)
                        if not _coconut_match_kwargs:  #425 (line in Coconut source)
                            _coconut_match_check_1 = True  #425 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #425 (line in Coconut source)
                        _coconut_match_check_1 = None  #425 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_2, ExitCaseSuccess, 'ExitCaseSuccess', 1, ())  #425 (line in Coconut source)
            if _coconut_match_check_1:  #425 (line in Coconut source)

                return _coconut_tail_call_of(pure)(())  #425 (line in Coconut source)

        if not _coconut_match_check_1:  #426 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("after" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("exited" in _coconut_match_kwargs)):  #426 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("after")  #426 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #426 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("exited")  #426 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_4  #426 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #426 (line in Coconut source)
                _coconut_match_set_name_exited = _coconut_match_temp_6  #426 (line in Coconut source)
                if not _coconut_match_kwargs:  #426 (line in Coconut source)
                    _coconut_match_check_1 = True  #426 (line in Coconut source)
            if _coconut_match_check_1:  #426 (line in Coconut source)
                after = _coconut_match_set_name_after  #426 (line in Coconut source)
                x = _coconut_match_set_name_x  #426 (line in Coconut source)
                exited = _coconut_match_set_name_exited  #426 (line in Coconut source)

                return _coconut_tail_call_of(_release)(lambda _, y: after(y), x, exited)  #426 (line in Coconut source)



        if not _coconut_match_check_1:  #423 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _release_on_error', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #423 (line in Coconut source)




@_coconut_tco  #429 (line in Coconut source)
def bracketOnError_(before: T.Any, after: T.Any, m: T.Any) -> T.Any:  #429 (line in Coconut source)
    """
    bracketOnError_ :: MonadMask m => m a -> m b -> m c -> m c
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(bracketOnError)(before, lambda _: after, lambda _: m)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError_)  #429 (line in Coconut source)


__all__ = [  #436 (line in Coconut source)
    "Handler",  #437 (line in Coconut source)
    "SomeAsyncException",  #438 (line in Coconut source)
    "assert_",  #439 (line in Coconut source)
    "displayException",  #440 (line in Coconut source)
    "MonadCatch",  #441 (line in Coconut source)
    "MonadMask",  #442 (line in Coconut source)
    "MonadThrow",  #443 (line in Coconut source)
    "catchAsync",  #444 (line in Coconut source)
    "catchesAsync",  #445 (line in Coconut source)
    "catchIOError",  #446 (line in Coconut source)
    "handleAsync",  #447 (line in Coconut source)
    "handleIOError",  #448 (line in Coconut source)
    "mask",  #449 (line in Coconut source)
    "mask_",  #450 (line in Coconut source)
    "tryAsync",  #451 (line in Coconut source)
    "uninterruptibleMask",  #452 (line in Coconut source)
    "uninterruptibleMask_",  #453 (line in Coconut source)
    "SyncExceptionWrapper",  #454 (line in Coconut source)
    "AsyncExceptionWrapper",  #455 (line in Coconut source)
    "isAsyncException",  #456 (line in Coconut source)
    "isSyncException",  #457 (line in Coconut source)
    "toSyncException",  #458 (line in Coconut source)
    "toAsyncException",  #459 (line in Coconut source)
    "throwM",  #460 (line in Coconut source)
    "throwIO",  #461 (line in Coconut source)
    "throw",  #462 (line in Coconut source)
    "StringException",  #463 (line in Coconut source)
    "stringException",  #464 (line in Coconut source)
    "throwString",  #465 (line in Coconut source)
    "throwTo",  #466 (line in Coconut source)
    "impureThrow",  #467 (line in Coconut source)
    "catch",  #468 (line in Coconut source)
    "catchIO",  #469 (line in Coconut source)
    "catchAny",  #470 (line in Coconut source)
    "catchDeep",  #471 (line in Coconut source)
    "catchAnyDeep",  #472 (line in Coconut source)
    "catchJust",  #473 (line in Coconut source)
    "handle",  #474 (line in Coconut source)
    "handleIO",  #475 (line in Coconut source)
    "handleAny",  #476 (line in Coconut source)
    "handleDeep",  #477 (line in Coconut source)
    "handleAnyDeep",  #478 (line in Coconut source)
    "handleJust",  #479 (line in Coconut source)
    "try_",  #480 (line in Coconut source)
    "tryIO",  #481 (line in Coconut source)
    "tryAny",  #482 (line in Coconut source)
    "tryDeep",  #483 (line in Coconut source)
    "tryAnyDeep",  #484 (line in Coconut source)
    "tryJust",  #485 (line in Coconut source)
    "catches",  #486 (line in Coconut source)
    "catchesDeep",  #487 (line in Coconut source)
    "bracketWithError",  #488 (line in Coconut source)
    "bracket",  #489 (line in Coconut source)
    "bracket_",  #490 (line in Coconut source)
    "finally_",  #491 (line in Coconut source)
    "withException",  #492 (line in Coconut source)
    "onException",  #493 (line in Coconut source)
    "bracketOnError",  #494 (line in Coconut source)
    "bracketOnError_"]  #495 (line in Coconut source)
