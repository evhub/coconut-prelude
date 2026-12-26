#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x32a97b57

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/UnliftIO/Exception.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
UnliftIO.Exception (the unliftio package): exceptions, in any monad, where
the functions that recover from them leave alone the asynchronous ones. It's
Control.Exception.Safe, and some more.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.Control.DeepSeq import force  #12 (line in Coconut source)
from prelude.Control.Exception import asyncExceptionFromException  # NOQA (re-exported)  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import asyncExceptionToException  # NOQA (re-exported)  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import _handled_type  # NOQA (re-exported)  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import evaluate as _evaluate  # NOQA (re-exported)  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception import fromException as _fromException  # NOQA (re-exported)  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Control.Exception.Safe import _catch_sync  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import AsyncExceptionWrapper  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import Handler  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import MonadCatch  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import MonadMask  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import MonadThrow  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import SomeAsyncException  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import StringException  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import SyncExceptionWrapper  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import assert_  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import bracket  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import bracketOnError  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import bracketOnError_  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import bracket_  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import catch  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import catchAny  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import catchAnyDeep  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import catchAsync as catchSyncOrAsync  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import catchDeep  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import catchIO  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import catchJust  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import catches  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import catchesDeep  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import displayException  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import finally_  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import handle  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import handleAny  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import handleAnyDeep  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import handleAsync as handleSyncOrAsync  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import handleDeep  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import handleIO  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import handleJust  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import impureThrow  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import isAsyncException  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import isSyncException  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import mask  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import mask_  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import onException  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import stringException  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import throwIO  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import throwString  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import throwTo  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import toAsyncException  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import toSyncException  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import tryAny  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import tryAnyDeep  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import tryAsync as trySyncOrAsync  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import tryDeep  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import tryIO  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import tryJust  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import try_  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import uninterruptibleMask  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import uninterruptibleMask_  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Control.Exception.Safe import withException  # NOQA (re-exported)  #20 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def evaluate(thunk: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #78 (line in Coconut source)
    """
    evaluate :: MonadIO m => a -> m a
    -- calls a function of no arguments (since Coconut isn't lazy), whose
    --  exceptions are then the action's
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_evaluate(thunk))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluate)  #78 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def evaluateDeep(thunk: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #87 (line in Coconut source)
    """
    evaluateDeep :: (MonadIO m, NFData a) => a -> m a
    -- evaluate, for all of the value, however deep
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(evaluate)(lambda: force(thunk()))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluateDeep)  #87 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def fromEither(result: Either[T.Any, T.Any]) -> T.Any:  #95 (line in Coconut source)
    """
    fromEither :: (Exception e, MonadIO m) => Either e a -> m a
    -- throws the exception in a Left
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(either)(throwIO, pure, result)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEither)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def fromEitherM(m: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    fromEitherM :: (Exception e, MonadIO m) => m (Either e a) -> m a
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, fromEither)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEitherM)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def fromEitherIO(io: T.Any) -> T.Any:  #110 (line in Coconut source)
    """
    fromEitherIO :: (Exception e, MonadIO m) => IO (Either e a) -> m a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(fromEitherM)(liftIO(io))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEitherIO)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def mapExceptionM(func: _coconut.typing.Callable[[T.Any], BaseException], m: T.Any) -> T.Any:  #117 (line in Coconut source)
    """
    mapExceptionM :: (Exception e1, Exception e2, MonadUnliftIO m) => (e1 -> e2) -> m a -> m a
    -- changes the exceptions of the type that func's parameter is annotated
    --  with
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(_catch_sync)(_handled_type(func), m, _coconut_base_compose(func, (throwIO, 0, False)))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapExceptionM)  #117 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def pureTry(thunk: _coconut.typing.Callable[[], T.Any]) -> Either[BaseException, T.Any]:  #126 (line in Coconut source)
    """
    pureTry :: a -> Either SomeException a
    -- calls thunk, and gives a Left with its exception if it raises one
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(tryAny(_evaluate(thunk)))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pureTry)  #126 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def pureTryDeep(thunk: _coconut.typing.Callable[[], T.Any]) -> Either[BaseException, T.Any]:  #134 (line in Coconut source)
    """
    pureTryDeep :: NFData a => a -> Either SomeException a
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(pureTry)(lambda: force(thunk()))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pureTryDeep)  #134 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", bound='BaseException', infer_variance=True)  #141 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def fromExceptionUnwrap(  #141 (line in Coconut source)
    exc_type: T.Type[_coconut_typevar_E_0],  #142 (line in Coconut source)
    exc: BaseException  #143 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_E_0]:  #144 (line in Coconut source)
    """
    fromExceptionUnwrap :: Exception e => SomeException -> Maybe e
    -- fromException, which also looks inside of a SyncExceptionWrapper or an
    --  AsyncExceptionWrapper
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(_fromException)(  #150 (line in Coconut source)
        exc_type,  #151 (line in Coconut source)
        exc.exception if (isinstance)(exc, (  #152 (line in Coconut source)
            SyncExceptionWrapper, AsyncExceptionWrapper))  #153 (line in Coconut source)
        else exc)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromExceptionUnwrap)  #141 (line in Coconut source)


__all__ = [  #158 (line in Coconut source)
    "AsyncExceptionWrapper",  #159 (line in Coconut source)
    "Handler",  #160 (line in Coconut source)
    "MonadCatch",  #161 (line in Coconut source)
    "MonadMask",  #162 (line in Coconut source)
    "MonadThrow",  #163 (line in Coconut source)
    "SomeAsyncException",  #164 (line in Coconut source)
    "StringException",  #165 (line in Coconut source)
    "SyncExceptionWrapper",  #166 (line in Coconut source)
    "assert_",  #167 (line in Coconut source)
    "bracket",  #168 (line in Coconut source)
    "bracketOnError",  #169 (line in Coconut source)
    "bracketOnError_",  #170 (line in Coconut source)
    "bracket_",  #171 (line in Coconut source)
    "catch",  #172 (line in Coconut source)
    "catchAny",  #173 (line in Coconut source)
    "catchAnyDeep",  #174 (line in Coconut source)
    "catchSyncOrAsync",  #175 (line in Coconut source)
    "catchDeep",  #176 (line in Coconut source)
    "catchIO",  #177 (line in Coconut source)
    "catchJust",  #178 (line in Coconut source)
    "catches",  #179 (line in Coconut source)
    "catchesDeep",  #180 (line in Coconut source)
    "displayException",  #181 (line in Coconut source)
    "finally_",  #182 (line in Coconut source)
    "handle",  #183 (line in Coconut source)
    "handleAny",  #184 (line in Coconut source)
    "handleAnyDeep",  #185 (line in Coconut source)
    "handleSyncOrAsync",  #186 (line in Coconut source)
    "handleDeep",  #187 (line in Coconut source)
    "handleIO",  #188 (line in Coconut source)
    "handleJust",  #189 (line in Coconut source)
    "impureThrow",  #190 (line in Coconut source)
    "isAsyncException",  #191 (line in Coconut source)
    "isSyncException",  #192 (line in Coconut source)
    "mask",  #193 (line in Coconut source)
    "mask_",  #194 (line in Coconut source)
    "onException",  #195 (line in Coconut source)
    "stringException",  #196 (line in Coconut source)
    "throwIO",  #197 (line in Coconut source)
    "throwString",  #198 (line in Coconut source)
    "throwTo",  #199 (line in Coconut source)
    "toAsyncException",  #200 (line in Coconut source)
    "toSyncException",  #201 (line in Coconut source)
    "tryAny",  #202 (line in Coconut source)
    "tryAnyDeep",  #203 (line in Coconut source)
    "trySyncOrAsync",  #204 (line in Coconut source)
    "tryDeep",  #205 (line in Coconut source)
    "tryIO",  #206 (line in Coconut source)
    "tryJust",  #207 (line in Coconut source)
    "try_",  #208 (line in Coconut source)
    "uninterruptibleMask",  #209 (line in Coconut source)
    "uninterruptibleMask_",  #210 (line in Coconut source)
    "withException",  #211 (line in Coconut source)
    "asyncExceptionFromException",  #212 (line in Coconut source)
    "asyncExceptionToException",  #213 (line in Coconut source)
    "evaluate",  #214 (line in Coconut source)
    "evaluateDeep",  #215 (line in Coconut source)
    "fromEither",  #216 (line in Coconut source)
    "fromEitherM",  #217 (line in Coconut source)
    "fromEitherIO",  #218 (line in Coconut source)
    "mapExceptionM",  #219 (line in Coconut source)
    "pureTry",  #220 (line in Coconut source)
    "pureTryDeep",  #221 (line in Coconut source)
    "fromExceptionUnwrap"]  #222 (line in Coconut source)
