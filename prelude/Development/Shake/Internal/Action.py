#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x91f7ad2f

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Action.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Action: what an action can do besides needing
things: messages, exceptions, running parts at once, resources, and lint's
checks.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



import os as _os  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.foldable import mapM_  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import userError  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.types import either  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import error  #13 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #25 (line in Coconut source)
from prelude.Control.Exception import finally_  #26 (line in Coconut source)
from prelude.Control.Exception import mask  #26 (line in Coconut source)
from prelude.Control.Exception import throwIO  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #27 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import register  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import release  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runInternalState  #28 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import unprotect  #28 (line in Coconut source)
from prelude.Data.IORef import IORef  #34 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #34 (line in Coconut source)
from prelude.Data.IORef import newIORef  #34 (line in Coconut source)
from prelude.Data.IORef import readIORef  #34 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Env  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Local  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Trace  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import _in_order  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getEnv  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getLocal  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import mergeLocals  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import modifyLocal  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import newLocal  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import showKey  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import statusOf  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import timed  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import topKey  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import ShakeException  #51 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorStructured  #51 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #52 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import capture  #52 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import catchAction  #52 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import runAction  #52 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import throwAction  #52 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import tryAction  #52 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import withEnv  #52 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import within  #52 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Error  #62 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Info  #62 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Progress  #62 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #62 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #62 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbosity  #62 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Warn  #62 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolBatch  #71 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolDeprioritize  #71 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolException  #71 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolPriority  #71 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolResume  #71 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import addPool  #71 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import increasePool  #71 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import keepAlivePool  #71 (line in Coconut source)
from prelude.System.Directory import getCurrentDirectory  #81 (line in Coconut source)
from prelude.System.Time.Extra import sleep  #82 (line in Coconut source)


#: getShakeOptions :: Action ShakeOptions
getShakeOptions: Action[ShakeOptions] = (fmap)(((lambda _coconut_obj: _coconut_obj.shared.opts) if TYPE_CHECKING else _coconut.operator.attrgetter("shared.opts")), getEnv)  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


#: getProgress :: Action Progress
#: -- how far along the build is
getProgress: Action[Progress] = withEnv(lambda env: env.shared.progress)  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def runAfter(io: IO[T.Any]) -> Action[Unit]:  #94 (line in Coconut source)
    """
    runAfter :: IO () -> Action ()
    -- something to do once the build is finished and its database is closed
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(lambda env: atomicModifyIORef(env.shared.after, lambda after: ((io, *after), ())))  #99 (line in Coconut source)


# Messages:


#: getVerbosity :: Action Verbosity
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAfter)  #94 (line in Coconut source)


getVerbosity: Action[Verbosity] = (fmap)(((lambda _coconut_obj: _coconut_obj.verbosity) if TYPE_CHECKING else _coconut.operator.attrgetter("verbosity")), getEnv)  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def putWhen(level: Verbosity, msg: str) -> Action[Unit]:  #109 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(  #110 (line in Coconut source)
        lambda env: env.shared.output(level, msg) if env.verbosity >= level else pure(()))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWhen)  #109 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def putVerbose(msg: str) -> Action[Unit]:  #115 (line in Coconut source)
    """
    putVerbose :: String -> Action ()
    -- a message to show if the verbosity is at least Verbose (and similarly
    --  for the ones below)
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(putWhen)(Verbose(), msg)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putVerbose)  #115 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def putInfo(msg: str) -> Action[Unit]:  #124 (line in Coconut source)
    """
    putInfo :: String -> Action ()
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(putWhen)(Info(), msg)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInfo)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def putWarn(msg: str) -> Action[Unit]:  #131 (line in Coconut source)
    """
    putWarn :: String -> Action ()
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(putWhen)(Warn(), msg)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWarn)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def putError(msg: str) -> Action[Unit]:  #138 (line in Coconut source)
    """
    putError :: String -> Action ()
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(putWhen)(Error(), msg)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putError)  #138 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def withVerbosity(level: Verbosity, act: Action[_coconut_typevar_A_0]) -> Action[_coconut_typevar_A_0]:  #145 (line in Coconut source)
    """
    withVerbosity :: Verbosity -> Action a -> Action a
    -- what act needs is built with the verbosity of the options, though
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(within)(_coconut.operator.methodcaller("_replace", verbosity=level), act)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVerbosity)  #145 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def quietly(act: Action[_coconut_typevar_A_1]) -> Action[_coconut_typevar_A_1]:  #153 (line in Coconut source)
    """
    quietly :: Action a -> Action a
    -- only shows errors, and not traced commands
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(withVerbosity)(Error(), act)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quietly)  #153 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def blockApply(reason: str, act: Action[_coconut_typevar_A_2]) -> Action[_coconut_typevar_A_2]:  #161 (line in Coconut source)
    """act, which can't need anything, because of reason."""  #162 (line in Coconut source)
    return _coconut_tail_call_of(within)(_coconut.operator.methodcaller("_replace", blocked=Just(reason)), act)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blockApply)  #161 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def unsafeAllowApply(act: Action[_coconut_typevar_A_3]) -> Action[_coconut_typevar_A_3]:  #166 (line in Coconut source)
    """
    unsafeAllowApply :: Action a -> Action a
    -- lets act need things even where that's not allowed, such as in
    --  withResource, which can make the build wait forever
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(within)(_coconut.operator.methodcaller("_replace", blocked=nothing), act)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeAllowApply)  #166 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def traced(msg: str, io: IO[_coconut_typevar_A_4]) -> Action[_coconut_typevar_A_4]:  #175 (line in Coconut source)
    """
    traced :: String -> IO a -> Action a
    -- runs io, and says so, with what it's for: this is what's shown of a
    --  build by default. cmd traces its commands itself.
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(getEnv.__bind__)(lambda env: _traced(env, msg, maybe("", showKey, topKey(env)), io))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traced)  #175 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def _traced(env: Env, msg: str, key: str, io: IO[_coconut_typevar_A_5]) -> Action[_coconut_typevar_A_5]:  #184 (line in Coconut source)
    _coconut_where_opts_0 = env.shared.opts  #192 (line in Coconut source)


    if TYPE_CHECKING:  #195 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(modifyLocal(lambda local: local._replace(traces=(*local.traces, Trace(msg, start, end)))).__fmap__(lambda _: x)) for [x, start, end] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #195 (line in Coconut source)
    else:  #195 (line in Coconut source)
        @_coconut_tco  #195 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #195 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
            _coconut_match_check_0 = False  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #195 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #195 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #195 (line in Coconut source)
                x = _coconut_sentinel  #195 (line in Coconut source)
                start = _coconut_sentinel  #195 (line in Coconut source)
                end = _coconut_sentinel  #195 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
            if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #195 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 3):  #195 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #195 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_0[1]  #195 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_0[2]  #195 (line in Coconut source)
                    if not _coconut_match_kwargs:  #195 (line in Coconut source)
                        _coconut_match_check_0 = True  #195 (line in Coconut source)
            if _coconut_match_check_0:  #195 (line in Coconut source)
                x = _coconut_match_set_name_x  #195 (line in Coconut source)
                start = _coconut_match_set_name_start  #195 (line in Coconut source)
                end = _coconut_match_set_name_end  #195 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #195 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \')).__bind__(def ((x, start, end)) => modifyLocal(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)
            if _coconut_match_check_0 is False:  #195 (line in Coconut source)
                raise _coconut_FunctionMatchError(')).__bind__(def ((x, start, end)) => modifyLocal(', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)
            return _coconut_tail_call_of(modifyLocal(lambda local: local._replace(traces=(*local.traces, Trace(msg, start, end)))).__fmap__)(lambda _: x)  #195 (line in Coconut source)

    return _coconut_tail_call_of(putInfo(f"# {msg} (for {key})").__bind__(lambda _: withEnv(  #185 (line in Coconut source)
        lambda _: _timed_io(env.shared.time, (finally_)(_coconut_where_opts_0.shakeTrace(key, msg, True).__bind__(lambda _: io), _coconut_where_opts_0.shakeTrace(  #186 (line in Coconut source)
            key, msg, False))))).  #187 (line in Coconut source)
        __bind__)(((lambda _coconut_lambda_arg_0: ([(modifyLocal(  #189 (line in Coconut source)
        lambda local: local._replace(traces=(*local.traces, Trace(msg, start, end)))  #190 (line in Coconut source)
        ).__fmap__(lambda _: x)) for  #191 (line in Coconut source)
        [x, start, end] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_traced)  #184 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def _timed_io(time: _coconut.typing.Callable[[], float], io: IO[_coconut_typevar_A_6]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_6, float, float])]:  #195 (line in Coconut source)
    return _coconut_tail_call_of(IO(time).__bind__)(lambda start: io.__fmap__(lambda x: (x, start, time())))  #196 (line in Coconut source)


# Exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed_io)  #195 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def actionBracketEx(  #202 (line in Coconut source)
    on_success: bool,  #203 (line in Coconut source)
    alloc: IO[_coconut_typevar_A_7],  #204 (line in Coconut source)
    free: _coconut.typing.Callable[[_coconut_typevar_A_7], IO[T.Any]],  #205 (line in Coconut source)
    act: _coconut.typing.Callable[[_coconut_typevar_A_7], Action[_coconut_typevar_B_0]]  #206 (line in Coconut source)
    ) -> Action[_coconut_typevar_B_0]:  #207 (line in Coconut source)
# (if the whole build stops, free is run at its end)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #209 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
        _coconut_match_check_1 = False  #209 (line in Coconut source)
        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #209 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #209 (line in Coconut source)
            x = _coconut_sentinel  #209 (line in Coconut source)
            key = _coconut_sentinel  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if _coconut_match_args_len == 1:  #209 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #209 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #209 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #209 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_1[1]  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_1 = True  #209 (line in Coconut source)
        if _coconut_match_check_1:  #209 (line in Coconut source)
            x = _coconut_match_set_name_x  #209 (line in Coconut source)
            key = _coconut_match_set_name_key  #209 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #209 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'))) `bind` (def ((x, key)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
        if _coconut_match_check_1 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('))) `bind` (def ((x, key)) => (', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
        return _coconut_tail_call_of((bind))(catchAction(act(x), lambda exc: (seqM)(withEnv(const(release(key))), throwAction(exc))),  #212 (line in Coconut source)
            (lambda y: (fmap)(const(y), withEnv(const(release(key) if on_success else unprotect(key))))))  #213 (line in Coconut source)

    return _coconut_tail_call_of((bind))(withEnv(lambda env: mask(lambda _: (bind)(alloc,  #209 (line in Coconut source)
        (lambda x: (fmap)(lambda key: (x, key), runInternalState(register(free(x)), env.shared.cleanup)))))), (_coconut_lambda_1))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionBracketEx)  #202 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #217 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def actionBracket(  #217 (line in Coconut source)
    alloc: IO[_coconut_typevar_A_8],  #218 (line in Coconut source)
    free: _coconut.typing.Callable[[_coconut_typevar_A_8], IO[T.Any]],  #219 (line in Coconut source)
    act: _coconut.typing.Callable[[_coconut_typevar_A_8], Action[_coconut_typevar_B_1]]  #220 (line in Coconut source)
    ) -> Action[_coconut_typevar_B_1]:  #221 (line in Coconut source)
    """
    actionBracket :: IO a -> (a -> IO b) -> (a -> Action c) -> Action c
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(actionBracketEx)(True, alloc, free, act)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionBracket)  #217 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #228 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def actionFinally(act: Action[_coconut_typevar_A_9], io: IO[T.Any]) -> Action[_coconut_typevar_A_9]:  #228 (line in Coconut source)
    """
    actionFinally :: Action a -> IO b -> Action a
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(actionBracket)(pure(()), const(io), const(act))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionFinally)  #228 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #235 (line in Coconut source)
def actionOnException(act: Action[_coconut_typevar_A_10], io: IO[T.Any]) -> Action[_coconut_typevar_A_10]:  #235 (line in Coconut source)
    """
    actionOnException :: Action a -> IO b -> Action a
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(actionBracketEx)(False, pure(()), const(io), const(act))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionOnException)  #235 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #242 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def actionCatch(  #242 (line in Coconut source)
    act: Action[_coconut_typevar_A_11],  #243 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], Action[_coconut_typevar_A_11]],  #244 (line in Coconut source)
    exc_type: type[BaseException]=Exception  #245 (line in Coconut source)
    ) -> Action[_coconut_typevar_A_11]:  #246 (line in Coconut source)
    """
    actionCatch :: Exception e => Action a -> (e -> Action a) -> Action a
    -- catches exceptions of act itself, but not of what it needs, whose
    --  rules have failed for good
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(catchAction)(act, lambda exc: (  #252 (line in Coconut source)
        handler(exc)  #253 (line in Coconut source)
        if (isinstance)(exc, exc_type) and not (isinstance)(exc, ShakeException)  #254 (line in Coconut source)
        else throwAction(exc)))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionCatch)  #242 (line in Coconut source)


if TYPE_CHECKING:  #259 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #259 (line in Coconut source)
    @_coconut_tco  #259 (line in Coconut source)
    def actionRetry(n: int, act: Action[_coconut_typevar_A_12]) -> Action[_coconut_typevar_A_12]:  #259 (line in Coconut source)
        """
    actionRetry :: Int -> Action a -> Action a
    -- up to n tries
    """  #259 (line in Coconut source)

        if n <= 0:  #265 (line in Coconut source)
            return throwAction(  #265 (line in Coconut source)
                userError(f"actionRetry first argument must be positive, got {n}"))  #266 (line in Coconut source)
        if n == 1:  #268 (line in Coconut source)
            return act  #268 (line in Coconut source)
        return catchAction(act, lambda _: actionRetry(n - 1, act))  #269 (line in Coconut source)


# Waiting:


else:  #259 (line in Coconut source)
    @_coconut_tco  #259 (line in Coconut source)
    @_coconut_match_params('0 n, act', {"n": 'int'})  #263 (line in Coconut source)
    def actionRetry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #259 (line in Coconut source)
        """
    actionRetry :: Int -> Action a -> Action a
    -- up to n tries
    """  #259 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #259 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #259 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #259 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #259 (line in Coconut source)
        if not _coconut_match_check_2:  #265 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #265 (line in Coconut source)
                if not _coconut_match_kwargs:  #265 (line in Coconut source)
                    _coconut_match_check_2 = True  #265 (line in Coconut source)
            if _coconut_match_check_2:  #265 (line in Coconut source)
                n = _coconut_match_set_name_n  #265 (line in Coconut source)
                if n <= 0:  #265 (line in Coconut source)

                    return _coconut_tail_call_of(throwAction)(  #265 (line in Coconut source)
                        userError(f"actionRetry first argument must be positive, got {n}"))  #266 (line in Coconut source)
                else:  #265 (line in Coconut source)
                    _coconut_match_check_2 = False  #265 (line in Coconut source)

        if not _coconut_match_check_2:  #268 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #268 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("act" in _coconut_match_kwargs)):  #268 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #268 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("act")  #268 (line in Coconut source)
                    _coconut_match_set_name_act = _coconut_match_temp_2  #268 (line in Coconut source)
                    if not _coconut_match_kwargs:  #268 (line in Coconut source)
                        _coconut_match_check_2 = True  #268 (line in Coconut source)
            if _coconut_match_check_2:  #268 (line in Coconut source)
                act = _coconut_match_set_name_act  #268 (line in Coconut source)

                return act  #268 (line in Coconut source)

        if not _coconut_match_check_2:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("act" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #269 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("act")  #269 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_3  #269 (line in Coconut source)
                _coconut_match_set_name_act = _coconut_match_temp_4  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_2 = True  #269 (line in Coconut source)
            if _coconut_match_check_2:  #269 (line in Coconut source)
                n = _coconut_match_set_name_n  #269 (line in Coconut source)
                act = _coconut_match_set_name_act  #269 (line in Coconut source)

                return _coconut_tail_call_of(catchAction)(act, lambda _: actionRetry(n - 1, act))  #269 (line in Coconut source)






        if _coconut_match_check_2 is False:  #259 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def actionRetry[A]:', _coconut_match_args, _coconut_match_kwargs)  #259 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #275 (line in Coconut source)
if TYPE_CHECKING:  #275 (line in Coconut source)
    class _coconut_data_fields_Fence(_coconut.typing.Tuple['IORef[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_13]):  #275 (line in Coconut source)
        __match_args__ = ('state',)  #275 (line in Coconut source)
        def __new__(cls, state: 'IORef[T.Any]') -> 'Fence[_coconut.typing.Any]':  #275 (line in Coconut source)
            raise _coconut.NotImplementedError()  #275 (line in Coconut source)
        @_coconut.property  #275 (line in Coconut source)
        def state(self) -> 'IORef[T.Any]':  #275 (line in Coconut source)
            raise _coconut.NotImplementedError()  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    class _coconut_data_fields_Fence(_coconut.typing.NamedTuple("Fence", [("state", 'IORef[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_13]):  #275 (line in Coconut source)
        __slots__ = ()  #275 (line in Coconut source)
class Fence(_coconut_data_fields_Fence[_coconut_typevar_A_13], _coconut.typing.Generic[_coconut_typevar_A_13]):  #275 (line in Coconut source)
    """Something to wait for: what has to go on once there's a result, or the result."""  #276 (line in Coconut source)


    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ('state',)  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        state: IORef[T.Any]  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state,) = _coconut.data_field_getters(1)  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state',))  #275 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def newFence() -> IO[Fence[_coconut_typevar_A_14]]:  #279 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Fence, newIORef(((), nothing)))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFence)  #279 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def signalFence(fence: Fence[T.Any], result: Either[BaseException, T.Any]) -> IO[Unit]:  #282 (line in Coconut source)
    if TYPE_CHECKING:  #283 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((((), Just(result)), waiting)) for [waiting, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #283 (line in Coconut source)
    else:  #283 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #283 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)
            _coconut_match_check_3 = False  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #283 (line in Coconut source)
                waiting = _coconut_sentinel  #283 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
            if _coconut_match_args_len == 1:  #283 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #283 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #283 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_5[0]  #283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #283 (line in Coconut source)
                        _coconut_match_check_3 = True  #283 (line in Coconut source)
            if _coconut_match_check_3:  #283 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #283 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #283 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'atomicModifyIORef(fence.state, (def ((waiting, _)) => (((), Just(result)), waiting))) `bind` mapM_$(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #283 (line in Coconut source)
            if _coconut_match_check_3 is False:  #283 (line in Coconut source)
                raise _coconut_FunctionMatchError('atomicModifyIORef(fence.state, (def ((waiting, _)) => (((), Just(result)), waiting))) `bind` mapM_$(', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)
            return (((), Just(result)), waiting)  #283 (line in Coconut source)

    return _coconut_tail_call_of((bind))(atomicModifyIORef(fence.state, (((lambda _coconut_lambda_arg_0: ([((((), Just(result)), waiting)) for [waiting, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))), _coconut_lambda_partial(mapM_,  #283 (line in Coconut source)
        lambda go_on: go_on(result)))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signalFence)  #282 (line in Coconut source)


def _requeue(  #288 (line in Coconut source)
    env: Env,  #289 (line in Coconut source)
    resume: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]) -> (  #290 (line in Coconut source)
    _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]):  #291 (line in Coconut source)
    return lambda result: addPool(  #292 (line in Coconut source)
        PoolResume if result else PoolException, env.shared.pool, resume(result))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_requeue)  #288 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def waitFence(fence: Fence[_coconut_typevar_A_15]) -> Action[_coconut_typevar_A_15]:  #297 (line in Coconut source)
    """The fence's result, for which nothing else has to wait."""  #298 (line in Coconut source)
    return _coconut_tail_call_of(capture)(  #299 (line in Coconut source)
        lambda env, resume:  #300 (line in Coconut source)
        (bind)(  #302 (line in Coconut source)
        atomicModifyIORef(  #300 (line in Coconut source)
            fence.state, _coconut_partial(_joining, _requeue(env, resume))),  #301 (line in Coconut source)
        ident))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitFence)  #297 (line in Coconut source)


if TYPE_CHECKING:  #306 (line in Coconut source)
    def _joining(go_on: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]], state: T.Any) -> (_coconut.typing.Tuple[T.Any, IO[Unit]]):  #306 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #306 (line in Coconut source)
            if _coconut.isinstance(state, _coconut.tuple) and _coconut.len(state) == 2:  #306 (line in Coconut source)
                pass  #306 (line in Coconut source)
            else:  #306 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(state, state if not _coconut.isinstance(state, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #306 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.abc.Sequence) and not _coconut.isinstance(state, (_coconut.str, _coconut.bytes)) and _coconut.len(state) == 2 and _coconut.bool():  #308 (line in Coconut source)
            _coconut_case_item_0 = state[1]  # pyright: ignore[reportGeneralTypeIssues]  #308 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #308 (line in Coconut source)
            result = _coconut.fields_of(Just)(_coconut_case_item_0)[0]  #308 (line in Coconut source)
            _coconut_case_state_0 = state  #308 (line in Coconut source)
            return (_coconut_case_state_0, go_on(result))  #308 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.abc.Sequence) and not _coconut.isinstance(state, (_coconut.str, _coconut.bytes)) and _coconut.len(state) == 2:  #309 (line in Coconut source)
            none = _coconut_sentinel  #309 (line in Coconut source)
            waiting = state[0]  # pyright: ignore[reportGeneralTypeIssues]  #309 (line in Coconut source)
            return (((*waiting, go_on), none), pure(()))  #309 (line in Coconut source)


        raise _coconut.NotImplementedError  #306 (line in Coconut source)
else:  #306 (line in Coconut source)
    @_coconut_match_params('0 go_on, state', {"go_on": '_coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]', "state": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, IO[Unit]])'})  #306 (line in Coconut source)
    def _joining(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #306 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #306 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #306 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #306 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #306 (line in Coconut source)
        if not _coconut_match_check_4:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("go_on" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("go_on")  #308 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #308 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #308 (line in Coconut source)
                    _coconut_match_set_name_go_on = _coconut_match_temp_6  #308 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_7  #308 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7[1]  #308 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Just):  #308 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #308 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_9[0]  #308 (line in Coconut source)
                            if not _coconut_match_kwargs:  #308 (line in Coconut source)
                                _coconut_match_check_4 = True  #308 (line in Coconut source)
            if _coconut_match_check_4:  #308 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #308 (line in Coconut source)
                state = _coconut_match_set_name_state  #308 (line in Coconut source)
                result = _coconut_match_set_name_result  #308 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #308 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _joining:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)

                return (state, go_on(result))  #308 (line in Coconut source)

        if not _coconut_match_check_4:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("go_on" not in _coconut_match_kwargs):  #309 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_match_args[0]  #309 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #309 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #309 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_10[0]  #309 (line in Coconut source)
                    _coconut_match_set_name_none = _coconut_match_temp_10[1]  #309 (line in Coconut source)
                    if not _coconut_match_kwargs:  #309 (line in Coconut source)
                        _coconut_match_check_4 = True  #309 (line in Coconut source)
            if _coconut_match_check_4:  #309 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #309 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #309 (line in Coconut source)
                none = _coconut_match_set_name_none  #309 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #309 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _joining:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #309 (line in Coconut source)

                return (((*waiting, go_on), none), pure(()))  #309 (line in Coconut source)



        if _coconut_match_check_4 is False:  #306 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joining:', _coconut_match_args, _coconut_match_kwargs)  #306 (line in Coconut source)




@_coconut_tco  #312 (line in Coconut source)
def requeue(priority: PoolPriority) -> Action[Unit]:  #312 (line in Coconut source)
    """Lets other jobs on the pool go first, if they're more urgent."""  #313 (line in Coconut source)
    return _coconut_tail_call_of(timed)(  #314 (line in Coconut source)
        capture(lambda env, resume: addPool(priority, env.shared.pool, resume(Right(())))))  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requeue)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def reschedule(priority: float) -> Action[Unit]:  #319 (line in Coconut source)
    """
    reschedule :: Double -> Action ()
    -- lets everything else go first, except for what's rescheduled with a
    --  lower priority. For an action that takes long, but that nothing else
    --  waits for.
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(requeue)(PoolDeprioritize(-priority))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reschedule)  #319 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def unsafeExtraThread(act: Action[_coconut_typevar_A_16]) -> Action[_coconut_typevar_A_16]:  #329 (line in Coconut source)
    """
    unsafeExtraThread :: Action a -> Action a
    -- runs act, which doesn't count towards shakeThreads, for something that
    --  mostly waits
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withEnv(lambda env: increasePool(env.shared.pool)), (lambda stop: ((bind)(  #335 (line in Coconut source)
        tryAction(blockApply("Within unsafeExtraThread", act)),  #336 (line in Coconut source)
            (lambda result: (seqM)((seqM)(withEnv(const(stop)), requeue(PoolResume)), either(  #338 (line in Coconut source)
                throwAction, pure, result)))))))  #339 (line in Coconut source)


# Running many actions at once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeExtraThread)  #329 (line in Coconut source)


class _Parts(_coconut.typing.NamedTuple("_Parts", [("left", 'int'), ("results", 'T.Any'), ("failed", 'bool')])):  #348 (line in Coconut source)
    """How many haven't finished, and what the others gave."""  #349 (line in Coconut source)


    __slots__ = ()  #348 (line in Coconut source)
    _coconut_is_data = True  #348 (line in Coconut source)
    __match_args__ = ('left', 'results', 'failed')  #348 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #348 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #348 (line in Coconut source)
    def __eq__(self, other):  #348 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #348 (line in Coconut source)
    def __hash__(self):  #348 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #348 (line in Coconut source)
    if not TYPE_CHECKING:  #348 (line in Coconut source)
        left: int  #348 (line in Coconut source)
        results: T.Any  #348 (line in Coconut source)
        failed: bool  #348 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #348 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #348 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #348 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #348 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #348 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, results, failed,) = _coconut.data_field_getters(3)  #348 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #348 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'results', 'failed'))  #348 (line in Coconut source)

_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #352 (line in Coconut source)

@_coconut_tco  #352 (line in Coconut source)
def parallel(acts: _coconut.typing.Iterable[Action[_coconut_typevar_A_17]]) -> Action[T.List[_coconut_typevar_A_17]]:  #352 (line in Coconut source)
    """
    parallel :: [Action a] -> Action [a]
    -- runs actions at the same time, if there are enough threads. Needing many
    --  things at once with need or apply is better where it's possible.
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(_parallel)(list(acts))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #352 (line in Coconut source)


if TYPE_CHECKING:  #361 (line in Coconut source)
    @_coconut_tco  #361 (line in Coconut source)
    def _parallel(acts: T.List[Action[T.Any]]) -> Action[T.List[T.Any]]:  #361 (line in Coconut source)

        if _coconut.isinstance(acts, _coconut.abc.Sequence) and _coconut.len(acts) == 0:  #363 (line in Coconut source)
            return pure([])  #363 (line in Coconut source)
        if _coconut.isinstance(acts, _coconut.abc.Sequence) and _coconut.len(acts) == 1:  #364 (line in Coconut source)
            _coconut_case_act_0 = acts[0]  # pyright: ignore[reportGeneralTypeIssues]  #364 (line in Coconut source)
            return (fmap)(lambda x: [x,], _coconut_case_act_0)  #364 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                env = parts = resume = _coconut.typing.cast(_coconut.typing.Any, None)  #366 (line in Coconut source)
            else:  #365 (line in Coconut source)
                try: env = _coconut_lambda_locals_0['env'] if 'env' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #365 (line in Coconut source)
                except _coconut.NameError: pass  #365 (line in Coconut source)
                try: parts = _coconut_lambda_locals_0['parts'] if 'parts' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #365 (line in Coconut source)
                except _coconut.NameError: pass  #365 (line in Coconut source)
                try: resume = _coconut_lambda_locals_0['resume'] if 'resume' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #365 (line in Coconut source)
                except _coconut.NameError: pass  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #366 (line in Coconut source)
            else:  #365 (line in Coconut source)
                @_coconut_tco  #365 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #365 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #365 (line in Coconut source)
                    _coconut_match_check_5 = False  #365 (line in Coconut source)
                    if TYPE_CHECKING:  #365 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #365 (line in Coconut source)
                        _coconut_match_set_name_act = _coconut_sentinel  #365 (line in Coconut source)
                        i = _coconut_sentinel  #365 (line in Coconut source)
                        act = _coconut_sentinel  #365 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #366 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #365 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #365 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[0]  #365 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #365 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_11[0]  #365 (line in Coconut source)
                            _coconut_match_set_name_act = _coconut_match_temp_11[1]  #365 (line in Coconut source)
                            if not _coconut_match_kwargs:  #365 (line in Coconut source)
                                _coconut_match_check_5 = True  #365 (line in Coconut source)
                    if _coconut_match_check_5:  #365 (line in Coconut source)
                        i = _coconut_match_set_name_i  #365 (line in Coconut source)
                        act = _coconut_match_set_name_act  #365 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #365 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'parts => mapM_((def ((i, act)) => _start_part(env, parts, i, act, _requeue(env, resume))), enumerate(acts))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #365 (line in Coconut source)
                    if _coconut_match_check_5 is False:  #365 (line in Coconut source)
                        raise _coconut_FunctionMatchError('parts => mapM_((def ((i, act)) => _start_part(env, parts, i, act, _requeue(env, resume))), enumerate(acts))', _coconut_match_args, _coconut_match_kwargs)  #365 (line in Coconut source)
                    return _coconut_tail_call_of(_start_part)(env, parts, i, act, _requeue(env, resume))  #366 (line in Coconut source)

            return _coconut_lambda_3  #365 (line in Coconut source)
        return (bind)(timed(capture(lambda env, resume: (bind)(newIORef(_Parts(len(acts), frozendict(), False)),  #365 (line in Coconut source)
            (lambda parts: mapM_((((lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: env, lambda: parts, lambda: resume, ))))), enumerate(acts)))))),  #366 (line in Coconut source)
            (lambda results:  #367 (line in Coconut source)
            ((seqM)(  #369 (line in Coconut source)
            modifyLocal(lambda root: mergeLocals(root, [results[i][1] for i in range(len(acts))])),  #368 (line in Coconut source)
            pure([results[i][0] for i in range(len(acts))])))))  #369 (line in Coconut source)


else:  #361 (line in Coconut source)
    @_coconut_tco  #361 (line in Coconut source)
    @_coconut_match_params('0 acts', {"acts": 'T.List[Action[T.Any]]', "return": 'Action[T.List[T.Any]]'})  #362 (line in Coconut source)
    def _parallel(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #361 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #361 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #361 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #361 (line in Coconut source)
        if not _coconut_match_check_6:  #363 (line in Coconut source)
            if _coconut_match_args_len == 1:  #363 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #363 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 0):  #363 (line in Coconut source)
                    if not _coconut_match_kwargs:  #363 (line in Coconut source)
                        _coconut_match_check_6 = True  #363 (line in Coconut source)
            if _coconut_match_check_6:  #363 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #363 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parallel:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #363 (line in Coconut source)

                return _coconut_tail_call_of(pure)([])  #363 (line in Coconut source)

        if not _coconut_match_check_6:  #364 (line in Coconut source)
            if _coconut_match_args_len == 1:  #364 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #364 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 1):  #364 (line in Coconut source)
                    _coconut_match_set_name_act = _coconut_match_temp_13[0]  #364 (line in Coconut source)
                    if not _coconut_match_kwargs:  #364 (line in Coconut source)
                        _coconut_match_check_6 = True  #364 (line in Coconut source)
            if _coconut_match_check_6:  #364 (line in Coconut source)
                act = _coconut_match_set_name_act  #364 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #364 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parallel:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #364 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda x: [x,], act)  #364 (line in Coconut source)

        if not _coconut_match_check_6:  #365 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("acts" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acts")  #365 (line in Coconut source)
                _coconut_match_set_name_acts = _coconut_match_temp_14  #365 (line in Coconut source)
                if not _coconut_match_kwargs:  #365 (line in Coconut source)
                    _coconut_match_check_6 = True  #365 (line in Coconut source)
            if _coconut_match_check_6:  #365 (line in Coconut source)
                acts = _coconut_match_set_name_acts  #365 (line in Coconut source)

                def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #371 (line in Coconut source)
                    if TYPE_CHECKING:  #371 (line in Coconut source)
                        env = parts = resume = _coconut.typing.cast(_coconut.typing.Any, None)  #371 (line in Coconut source)
                    else:  #371 (line in Coconut source)
                        try: env = _coconut_lambda_locals_0['env'] if 'env' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #371 (line in Coconut source)
                        except _coconut.NameError: pass  #371 (line in Coconut source)
                        try: parts = _coconut_lambda_locals_0['parts'] if 'parts' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #371 (line in Coconut source)
                        except _coconut.NameError: pass  #371 (line in Coconut source)
                        try: resume = _coconut_lambda_locals_0['resume'] if 'resume' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #371 (line in Coconut source)
                        except _coconut.NameError: pass  #371 (line in Coconut source)
                    if TYPE_CHECKING:  #371 (line in Coconut source)
                        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #371 (line in Coconut source)
                    else:  #371 (line in Coconut source)
                        @_coconut_tco  #371 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #371 (line in Coconut source)
                        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #371 (line in Coconut source)
                            _coconut_match_check_5 = False  #371 (line in Coconut source)
                            if TYPE_CHECKING:  #371 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_sentinel  #371 (line in Coconut source)
                                _coconut_match_set_name_act = _coconut_sentinel  #371 (line in Coconut source)
                                i = _coconut_sentinel  #371 (line in Coconut source)
                                act = _coconut_sentinel  #371 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #371 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #371 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #371 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_args[0]  #371 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #371 (line in Coconut source)
                                    _coconut_match_set_name_i = _coconut_match_temp_11[0]  #371 (line in Coconut source)
                                    _coconut_match_set_name_act = _coconut_match_temp_11[1]  #371 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #371 (line in Coconut source)
                                        _coconut_match_check_5 = True  #371 (line in Coconut source)
                            if _coconut_match_check_5:  #371 (line in Coconut source)
                                i = _coconut_match_set_name_i  #371 (line in Coconut source)
                                act = _coconut_match_set_name_act  #371 (line in Coconut source)
                            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #371 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'parts => mapM_((def ((i, act)) => _start_part(env, parts, i, act, _requeue(env, resume))), enumerate(acts))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #371 (line in Coconut source)
                            if _coconut_match_check_5 is False:  #371 (line in Coconut source)
                                raise _coconut_FunctionMatchError('parts => mapM_((def ((i, act)) => _start_part(env, parts, i, act, _requeue(env, resume))), enumerate(acts))', _coconut_match_args, _coconut_match_kwargs)  #371 (line in Coconut source)
                            return _coconut_tail_call_of(_start_part)(env, parts, i, act, _requeue(env, resume))  #371 (line in Coconut source)

                    return _coconut_lambda_3  #371 (line in Coconut source)
                return _coconut_tail_call_of((bind))(  #367 (line in Coconut source)
                    timed(capture(lambda env, resume: (bind)(newIORef(_Parts(len(acts), frozendict(), False)),  #365 (line in Coconut source)
                    (lambda parts: mapM_((((lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: env, lambda: parts, lambda: resume, ))))), enumerate(acts)))))),  #366 (line in Coconut source)
                    (lambda results:  #367 (line in Coconut source)
                    ((seqM)(  #369 (line in Coconut source)
                    modifyLocal(lambda root: mergeLocals(root, [results[i][1] for i in range(len(acts))])),  #368 (line in Coconut source)
                    pure([results[i][0] for i in range(len(acts))])))))  #369 (line in Coconut source)



        if _coconut_match_check_6 is False:  #361 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parallel:', _coconut_match_args, _coconut_match_kwargs)  #361 (line in Coconut source)




@_coconut_tco  #373 (line in Coconut source)
def _start_part(  #373 (line in Coconut source)
    env: Env,  #374 (line in Coconut source)
    parts: IORef[_Parts],  #375 (line in Coconut source)
    i: int,  #376 (line in Coconut source)
    act: Action[T.Any],  #377 (line in Coconut source)
    done: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]  #378 (line in Coconut source)
    ) -> IO[Unit]:  #379 (line in Coconut source)
    return _coconut_tail_call_of(addPool)(PoolResume, env.shared.pool, (bind)(readIORef(parts),  #380 (line in Coconut source)
        (lambda state: pure(()) if state.failed  #381 (line in Coconut source)
        else runAction(newLocal(env), measured(act), lambda result:  #382 (line in Coconut source)
            ((bind)(atomicModifyIORef(parts, _coconut_partial(_part_done, i, result, done)), ident))))))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_part)  #373 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #388 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def measured(act: Action[_coconut_typevar_A_18]) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_18, Local])]:  #388 (line in Coconut source)
    """
    act's result, and what it did, with a negative discount for its own time:
    something else that waited for it, which discounted all of that, adds this.
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withEnv(lambda env: IO(env.shared.time)),  #393 (line in Coconut source)
        (lambda start: (bind)(act, (lambda x: (bind)(getEnv, (lambda env: getLocal(  #394 (line in Coconut source)
            lambda local: (  #395 (line in Coconut source)
                x, local._replace(discount=local.discount - (env.shared.time() - start))))))))))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measured)  #388 (line in Coconut source)


if TYPE_CHECKING:  #402 (line in Coconut source)
    def _part_done(i: int, result: Either[BaseException, T.Any], done: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]], parts: _Parts) -> (_coconut.typing.Tuple[_Parts, IO[Unit]]):  #402 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #402 (line in Coconut source)
            if _coconut.isinstance(parts, _Parts):  #402 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = parts[2]  #402 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 is True:  #402 (line in Coconut source)
                    pass  #402 (line in Coconut source)
                else:  #402 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #402 (line in Coconut source)
                    if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #402 (line in Coconut source)
                        pass  #402 (line in Coconut source)
                    else:  #402 (line in Coconut source)
                        _coconut.match_must_be_total(result)  #402 (line in Coconut source)
            else:  #402 (line in Coconut source)
                _coconut.match_unhandled(parts)  #402 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #402 (line in Coconut source)
                    pass  #402 (line in Coconut source)
                else:  #402 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #402 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #410 (line in Coconut source)
        if _coconut.isinstance(parts, _Parts) and _coconut.isinstance(parts.failed, _coconut.bool) and parts.failed is True:  #406 (line in Coconut source)
            _coconut_case_parts_0 = parts  #406 (line in Coconut source)
            return (_coconut_case_parts_0, pure(()))  #406 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #407 (line in Coconut source)
            failure = result  #408 (line in Coconut source)
            return (parts._replace(failed=True), done(failure))  #408 (line in Coconut source)
        _coconut_case_item_1 = result  #410 (line in Coconut source)
        if _coconut.isinstance(parts, _Parts) and _coconut.bool():  #410 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #410 (line in Coconut source)
            x = _coconut.fields_of(Right)(_coconut_case_item_1)[0]  #410 (line in Coconut source)
            left = parts.left  #410 (line in Coconut source)
            results = parts.results  #410 (line in Coconut source)
            _coconut_where_now_0 = results | {i: x}  #412 (line in Coconut source)


            return (_Parts(left - 1, _coconut_where_now_0, False), done(Right(_coconut_where_now_0)) if left == 1 else pure(()))  #411 (line in Coconut source)

        raise _coconut.NotImplementedError  #402 (line in Coconut source)
else:  #402 (line in Coconut source)
    @_coconut_match_params('2 i, result, done, parts', {"i": 'int', "result": 'Either[BaseException, T.Any]', "done": '_coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]', "parts": '_Parts', "return": '(_coconut.typing.Tuple[_Parts, IO[Unit]])'})  #402 (line in Coconut source)
    def _part_done(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #402 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #402 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #402 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #402 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #402 (line in Coconut source)
        if not _coconut_match_check_7:  #406 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #406 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("parts" in _coconut_match_kwargs)):  #406 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("parts")  #406 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _Parts):  #406 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_15  #406 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Parts and _coconut.len(_coconut_match_temp_15) == 3 else _coconut_match_data_fields(_coconut_match_temp_15, _Parts, '_Parts', 3)  #406 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[2] is True):  #406 (line in Coconut source)
                        if not _coconut_match_kwargs:  #406 (line in Coconut source)
                            _coconut_match_check_7 = True  #406 (line in Coconut source)
            if _coconut_match_check_7:  #406 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #406 (line in Coconut source)

                return (parts, pure(()))  #406 (line in Coconut source)

        if not _coconut_match_check_7:  #407 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #407 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("failure" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("parts" in _coconut_match_kwargs)):  #407 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("failure")  #407 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #407 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("parts")  #407 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Left):  #407 (line in Coconut source)
                    _coconut_match_set_name_failure = _coconut_match_temp_17  #407 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_18  #407 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_19  #407 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #407 (line in Coconut source)
                        if not _coconut_match_kwargs:  #407 (line in Coconut source)
                            _coconut_match_check_7 = True  #407 (line in Coconut source)
            if _coconut_match_check_7:  #407 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #407 (line in Coconut source)
                done = _coconut_match_set_name_done  #407 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #407 (line in Coconut source)

                return (parts._replace(failed=True), done(failure))  #408 (line in Coconut source)

        if not _coconut_match_check_7:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("i" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #410 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[0]  #410 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #410 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[2]  #410 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3]  #410 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_21, Right)) and (_coconut.isinstance(_coconut_match_temp_22, _Parts)):  #410 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Right, 'Right', 1)  # type: _coconut_matched_fields  #410 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Parts and _coconut.len(_coconut_match_temp_22) == 3 else _coconut_match_data_fields(_coconut_match_temp_22, _Parts, '_Parts', 3)  #410 (line in Coconut source)
                    if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #410 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #410 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_24[0]  #410 (line in Coconut source)
                        _coconut_match_set_name_results = _coconut_match_temp_24[1]  #410 (line in Coconut source)
                        if not _coconut_match_kwargs:  #410 (line in Coconut source)
                            _coconut_match_check_7 = True  #410 (line in Coconut source)
            if _coconut_match_check_7:  #410 (line in Coconut source)
                i = _coconut_match_set_name_i  #410 (line in Coconut source)
                x = _coconut_match_set_name_x  #410 (line in Coconut source)
                done = _coconut_match_set_name_done  #410 (line in Coconut source)
                left = _coconut_match_set_name_left  #410 (line in Coconut source)
                results = _coconut_match_set_name_results  #410 (line in Coconut source)

                _coconut_where_now_0 = results | {i: x}  #412 (line in Coconut source)


                return (_Parts(left - 1, _coconut_where_now_0, False), done(Right(_coconut_where_now_0)) if left == 1 else pure(()))  #411 (line in Coconut source)


        if _coconut_match_check_7 is False:  #402 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _part_done:', _coconut_match_args, _coconut_match_kwargs)  #402 (line in Coconut source)




_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #411 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #411 (line in Coconut source)

@_coconut_tco  #411 (line in Coconut source)
def forP(xs: _coconut.typing.Iterable[_coconut_typevar_A_19], func: _coconut.typing.Callable[[_coconut_typevar_A_19], Action[_coconut_typevar_B_2]]) -> Action[T.List[_coconut_typevar_B_2]]:  #415 (line in Coconut source)
    """
    forP :: [a] -> (a -> Action b) -> Action [b]
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(parallel)(map(func, xs))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forP)  #415 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #422 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #422 (line in Coconut source)

@_coconut_tco  #422 (line in Coconut source)
def par(left: Action[_coconut_typevar_A_20], right: Action[_coconut_typevar_B_3]) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_B_3])]:  #422 (line in Coconut source)
    """
    par :: Action a -> Action b -> Action (a, b)
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tuple, parallel(T.cast(T.List[Action[T.Any]], [left, right])))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(par)  #422 (line in Coconut source)


class _Batched(_coconut.typing.NamedTuple("_Batched", [("item", 'T.Any'), ("env", 'Env'), ("fence", 'Fence[T.Any]')])):  #429 (line in Coconut source)
    """Something in a batch that hasn't started."""  #430 (line in Coconut source)


    __slots__ = ()  #429 (line in Coconut source)
    _coconut_is_data = True  #429 (line in Coconut source)
    __match_args__ = ('item', 'env', 'fence')  #429 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #429 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #429 (line in Coconut source)
    def __eq__(self, other):  #429 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #429 (line in Coconut source)
    def __hash__(self):  #429 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #429 (line in Coconut source)
    if not TYPE_CHECKING:  #429 (line in Coconut source)
        item: T.Any  #429 (line in Coconut source)
        env: Env  #429 (line in Coconut source)
        fence: Fence[T.Any]  #429 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #429 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #429 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #429 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #429 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #429 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (item, env, fence,) = _coconut.data_field_getters(3)  #429 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #429 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('item', 'env', 'fence'))  #429 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #433 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #433 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def batch(  #433 (line in Coconut source)
    most: int,  #434 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_21], Action[T.Any]]], Rules[T.Any]],  #435 (line in Coconut source)
    one: _coconut.typing.Callable[[_coconut_typevar_A_21], Action[_coconut_typevar_B_4]],  #436 (line in Coconut source)
    many: _coconut.typing.Callable[[T.List[_coconut_typevar_B_4]], Action[T.Any]]  #437 (line in Coconut source)
    ) -> Rules[Unit]:  #438 (line in Coconut source)
    """
    batch :: Int -> ((a -> Action ()) -> Rules ()) -> (a -> Action b) -> ([b] -> Action ()) -> Rules ()
    -- rules for up to most things at once: pred adds a rule given what to do,
    --  one is run for each, and many with what one gave for some of them
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(_batch)(most, pred, one, many)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(batch)  #433 (line in Coconut source)


if TYPE_CHECKING:  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    def _batch(most: int, pred: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Action[T.Any]]], Rules[T.Any]], one: _coconut.typing.Callable[[T.Any], Action[T.Any]], many: _coconut.typing.Callable[[T.Any], Action[T.Any]]) -> Rules[Unit]:  #447 (line in Coconut source)

        if most <= 0:  #454 (line in Coconut source)
            return error(  #454 (line in Coconut source)
                f"Can't call batchable with <= 0, you used {most}")  #455 (line in Coconut source)
        if most == 1:  #457 (line in Coconut source)
            return pred(lambda x: (bind)(one(x), (lambda y: many([y,]))))  #457 (line in Coconut source)
        return (bind)(rulesIO(newIORef(())),  #458 (line in Coconut source)
            (lambda todo: pred(lambda x: (bind)(one(x), _coconut_partial(_batch_item, most, todo, many)))))  #459 (line in Coconut source)


else:  #447 (line in Coconut source)
    @_coconut_tco  #447 (line in Coconut source)
    @_coconut_match_params('0 most, pred, one, many', {"most": 'int', "pred": '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Action[T.Any]]], Rules[T.Any]]', "one": '_coconut.typing.Callable[[T.Any], Action[T.Any]]', "many": '_coconut.typing.Callable[[T.Any], Action[T.Any]]', "return": 'Rules[Unit]'})  #448 (line in Coconut source)
    def _batch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #447 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #447 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #447 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #447 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #447 (line in Coconut source)
        if not _coconut_match_check_8:  #454 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("most" not in _coconut_match_kwargs):  #454 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_args[0]  #454 (line in Coconut source)
                if not _coconut_match_kwargs:  #454 (line in Coconut source)
                    _coconut_match_check_8 = True  #454 (line in Coconut source)
            if _coconut_match_check_8:  #454 (line in Coconut source)
                most = _coconut_match_set_name_most  #454 (line in Coconut source)
                if most <= 0:  #454 (line in Coconut source)

                    return _coconut_tail_call_of(error)(  #454 (line in Coconut source)
                        f"Can't call batchable with <= 0, you used {most}")  #455 (line in Coconut source)
                else:  #454 (line in Coconut source)
                    _coconut_match_check_8 = False  #454 (line in Coconut source)

        if not _coconut_match_check_8:  #457 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #457 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("many" in _coconut_match_kwargs)):  #457 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #457 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pred")  #457 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("one")  #457 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("many")  #457 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_25  #457 (line in Coconut source)
                    _coconut_match_set_name_one = _coconut_match_temp_26  #457 (line in Coconut source)
                    _coconut_match_set_name_many = _coconut_match_temp_27  #457 (line in Coconut source)
                    if not _coconut_match_kwargs:  #457 (line in Coconut source)
                        _coconut_match_check_8 = True  #457 (line in Coconut source)
            if _coconut_match_check_8:  #457 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #457 (line in Coconut source)
                one = _coconut_match_set_name_one  #457 (line in Coconut source)
                many = _coconut_match_set_name_many  #457 (line in Coconut source)

                return _coconut_tail_call_of(pred)(lambda x: (bind)(one(x), (lambda y: many([y,]))))  #457 (line in Coconut source)

        if not _coconut_match_check_8:  #458 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #458 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("most" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("many" in _coconut_match_kwargs)):  #458 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("most")  #458 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pred")  #458 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("one")  #458 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("many")  #458 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_temp_28  #458 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_29  #458 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_30  #458 (line in Coconut source)
                _coconut_match_set_name_many = _coconut_match_temp_31  #458 (line in Coconut source)
                if not _coconut_match_kwargs:  #458 (line in Coconut source)
                    _coconut_match_check_8 = True  #458 (line in Coconut source)
            if _coconut_match_check_8:  #458 (line in Coconut source)
                most = _coconut_match_set_name_most  #458 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #458 (line in Coconut source)
                one = _coconut_match_set_name_one  #458 (line in Coconut source)
                many = _coconut_match_set_name_many  #458 (line in Coconut source)

                return _coconut_tail_call_of((bind))(rulesIO(newIORef(())),  #458 (line in Coconut source)
                    (lambda todo: pred(lambda x: (bind)(one(x), _coconut_partial(_batch_item, most, todo, many)))))  #459 (line in Coconut source)



        if _coconut_match_check_8 is False:  #447 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _batch:', _coconut_match_args, _coconut_match_kwargs)  #447 (line in Coconut source)




_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #463 (line in Coconut source)

@_coconut_tco  #463 (line in Coconut source)
def rulesIO(io: IO[_coconut_typevar_A_22]) -> Rules[_coconut_typevar_A_22]:  #463 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda _: io)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rulesIO)  #463 (line in Coconut source)


if TYPE_CHECKING:  #467 (line in Coconut source)
    _Todo = _coconut.TypeAliasType("_Todo", 'IORef[T.Tuple[_Batched, ...]]')  # type: _coconut.typing.TypeAlias  #467 (line in Coconut source)
else:  #467 (line in Coconut source)
    _Todo = _coconut_type_alias('_Todo', 'IORef[T.Tuple[_Batched, ...]]', _coconut.globals())  #467 (line in Coconut source)



@_coconut_tco  #470 (line in Coconut source)
def _batch_item(  #470 (line in Coconut source)
    most: int,  #471 (line in Coconut source)
    todo: _Todo,  #472 (line in Coconut source)
    many: _coconut.typing.Callable[[T.Any], Action[T.Any]],  #473 (line in Coconut source)
    item: T.Any  #474 (line in Coconut source)
    ) -> Action[Unit]:  #475 (line in Coconut source)
# (the first one starts a batch, but only once there's nothing else to do)
    return _coconut_tail_call_of((bind))(timed((bind)(withEnv(lambda env:  #477 (line in Coconut source)
        (bind)(  #479 (line in Coconut source)
        newFence(), (lambda fence:  #477 (line in Coconut source)
        (seqM)((bind)(  #479 (line in Coconut source)
        atomicModifyIORef(  #477 (line in Coconut source)
        todo, lambda waiting: ((*waiting, _Batched(item, env, fence)), len(waiting) + 1)),  #478 (line in Coconut source)
        (lambda size: _start_batch(most, todo, many, env, size == most, size == 1))), pure(fence))))), waitFence)),  #479 (line in Coconut source)
        (lambda local: modifyLocal(lambda root: mergeLocals(root, [local,]))))  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_batch_item)  #470 (line in Coconut source)


@_coconut_tco  #484 (line in Coconut source)
def _start_batch(  #484 (line in Coconut source)
    most: int,  #485 (line in Coconut source)
    todo: _Todo,  #486 (line in Coconut source)
    many: _coconut.typing.Callable[[T.Any], Action[T.Any]],  #487 (line in Coconut source)
    env: Env,  #488 (line in Coconut source)
    full: bool,  #489 (line in Coconut source)
    some: bool  #490 (line in Coconut source)
    ) -> IO[Unit]:  #491 (line in Coconut source)
    if full or some:  #498 (line in Coconut source)
        return _coconut_tail_call_of(addPool)(  #493 (line in Coconut source)
                PoolResume if full else PoolBatch,  #494 (line in Coconut source)
                env.shared.pool,  #495 (line in Coconut source)
                _run_batch(most, todo, many))  #496 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_batch)  #484 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def _run_batch(most: int, todo: _Todo, many: _coconut.typing.Callable[[T.Any], Action[T.Any]]) -> IO[Unit]:  #503 (line in Coconut source)
    @_coconut_tco  #504 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #504 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #504 (line in Coconut source)
        _coconut_match_check_9 = False  #504 (line in Coconut source)
        if TYPE_CHECKING:  #504 (line in Coconut source)
            _coconut_match_set_name_now = _coconut_sentinel  #504 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #504 (line in Coconut source)
            now = _coconut_sentinel  #504 (line in Coconut source)
            left = _coconut_sentinel  #504 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #505 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #504 (line in Coconut source)
        if _coconut_match_args_len == 1:  #504 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_args[0]  #504 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #504 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_temp_32[0]  #504 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_32[1]  #504 (line in Coconut source)
                if not _coconut_match_kwargs:  #504 (line in Coconut source)
                    _coconut_match_check_9 = True  #504 (line in Coconut source)
        if _coconut_match_check_9:  #504 (line in Coconut source)
            now = _coconut_match_set_name_now  #504 (line in Coconut source)
            left = _coconut_match_set_name_left  #504 (line in Coconut source)
        if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #504 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((now, left)) => \\pure(()) if not now\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #504 (line in Coconut source)
        if _coconut_match_check_9 is False:  #504 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((now, left)) => \\pure(()) if not now', _coconut_match_args, _coconut_match_kwargs)  #504 (line in Coconut source)
        if not now:  #505 (line in Coconut source)
            return _coconut_tail_call_of(pure)(())  #505 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(_start_batch(most, todo, many, now[0].env, left >= most, left >= 1), runAction(  #506 (line in Coconut source)
                newLocal(now[0].env),  #507 (line in Coconut source)
                measured(many([batched.item for batched in now])),  #508 (line in Coconut source)
                lambda result: mapM_((lambda batched: signalFence(batched.fence, _shared_result(len(now), result))), now)))  #509 (line in Coconut source)

    return _coconut_tail_call_of((bind))(atomicModifyIORef(todo, lambda waiting: (waiting[most:], (waiting[:most], len(waiting[most:])))), (_coconut_lambda_4))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_batch)  #503 (line in Coconut source)


if TYPE_CHECKING:  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    def _shared_result(size: int, result: Either[BaseException, (_coconut.typing.Tuple[T.Any, Local])]) -> Either[BaseException, Local]:  #514 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #517 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Right)(result)[0]  #517 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #517 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #517 (line in Coconut source)
            local = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #517 (line in Coconut source)
            return Right(local._replace(discount=local.discount / size))  #517 (line in Coconut source)
        failure = result  #518 (line in Coconut source)
        return T.cast(T.Any, failure)  #518 (line in Coconut source)


else:  #514 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    @_coconut_match_params('2 size, result', {"size": 'int', "result": 'Either[BaseException, (_coconut.typing.Tuple[T.Any, Local])]', "return": 'Either[BaseException, Local]'})  # (each of them took an equal part of the time)  #515 (line in Coconut source)
    def _shared_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #514 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #514 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #514 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #514 (line in Coconut source)
        if not _coconut_match_check_10:  #517 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("size" not in _coconut_match_kwargs):  #517 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[0]  #517 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #517 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Right):  #517 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Right, 'Right', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #517 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[0]  #517 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #517 (line in Coconut source)
                            _coconut_match_set_name_local = _coconut_match_temp_35[1]  #517 (line in Coconut source)
                            if not _coconut_match_kwargs:  #517 (line in Coconut source)
                                _coconut_match_check_10 = True  #517 (line in Coconut source)
            if _coconut_match_check_10:  #517 (line in Coconut source)
                size = _coconut_match_set_name_size  #517 (line in Coconut source)
                local = _coconut_match_set_name_local  #517 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #517 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shared_result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #517 (line in Coconut source)

                return _coconut_tail_call_of(Right)(local._replace(discount=local.discount / size))  #517 (line in Coconut source)

        if not _coconut_match_check_10:  #518 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("failure" in _coconut_match_kwargs)):  #518 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("failure")  #518 (line in Coconut source)
                _coconut_match_set_name_failure = _coconut_match_temp_36  #518 (line in Coconut source)
                if not _coconut_match_kwargs:  #518 (line in Coconut source)
                    _coconut_match_check_10 = True  #518 (line in Coconut source)
            if _coconut_match_check_10:  #518 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #518 (line in Coconut source)

                return _coconut_tail_call_of(T.cast)(T.Any, failure)  #518 (line in Coconut source)



        if _coconut_match_check_10 is False:  #514 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shared_result:', _coconut_match_args, _coconut_match_kwargs)  #514 (line in Coconut source)




_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #521 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #521 (line in Coconut source)

@_coconut_tco  #521 (line in Coconut source)
def newCacheIO(act: _coconut.typing.Callable[[_coconut_typevar_K_0], Action[_coconut_typevar_V_0]]) -> IO[_coconut.typing.Callable[[_coconut_typevar_K_0], Action[_coconut_typevar_V_0]]]:  #521 (line in Coconut source)
    """
    newCacheIO :: (Eq k, Hashable k) => (k -> Action v) -> IO (k -> Action v)
    """  #524 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #525 (line in Coconut source)
        if TYPE_CHECKING:  #525 (line in Coconut source)
            cache = key = _coconut.typing.cast(_coconut.typing.Any, None)  #525 (line in Coconut source)
        else:  #525 (line in Coconut source)
            try: cache = _coconut_lambda_locals_1['cache'] if 'cache' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #525 (line in Coconut source)
            except _coconut.NameError: pass  #525 (line in Coconut source)
            try: key = _coconut_lambda_locals_1['key'] if 'key' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #525 (line in Coconut source)
            except _coconut.NameError: pass  #525 (line in Coconut source)
        @_coconut_tco  #525 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #525 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #525 (line in Coconut source)
            _coconut_match_check_11 = False  #525 (line in Coconut source)
            if TYPE_CHECKING:  #525 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #525 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_sentinel  #525 (line in Coconut source)
                first = _coconut_sentinel  #525 (line in Coconut source)
                fence = _coconut_sentinel  #525 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #527 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #525 (line in Coconut source)
            if _coconut_match_args_len == 1:  #525 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #525 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_37) == 2):  #525 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_37[0]  #525 (line in Coconut source)
                    _coconut_match_set_name_fence = _coconut_match_temp_37[1]  #525 (line in Coconut source)
                    if not _coconut_match_kwargs:  #525 (line in Coconut source)
                        _coconut_match_check_11 = True  #525 (line in Coconut source)
            if _coconut_match_check_11:  #525 (line in Coconut source)
                first = _coconut_match_set_name_first  #525 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #525 (line in Coconut source)
            if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #525 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \')) `bind` (def ((first, fence)) => _fill_cache(act(key), fence) if first else timed(waitFence(fence)) `bind` _add_cached))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #525 (line in Coconut source)
            if _coconut_match_check_11 is False:  #525 (line in Coconut source)
                raise _coconut_FunctionMatchError(')) `bind` (def ((first, fence)) => _fill_cache(act(key), fence) if first else timed(waitFence(fence)) `bind` _add_cached))', _coconut_match_args, _coconut_match_kwargs)  #525 (line in Coconut source)
            if first:  #527 (line in Coconut source)
                return _coconut_tail_call_of(_fill_cache)(act(key), fence)  #527 (line in Coconut source)
            return _coconut_tail_call_of((bind))(timed(waitFence(fence)), _add_cached)  #527 (line in Coconut source)

        return _coconut_lambda_5  #525 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda cache: lambda key: (bind)(withEnv(lambda _:  #525 (line in Coconut source)
        (bind)(  #527 (line in Coconut source)
        newFence(),  #525 (line in Coconut source)
        (lambda fence: atomicModifyIORef(cache, _coconut_partial(_cached, key, fence))))), (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: cache,  #526 (line in Coconut source)
        lambda: key, ))))),  #527 (line in Coconut source)
        newIORef(frozendict()))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCacheIO)  #521 (line in Coconut source)


if TYPE_CHECKING:  #530 (line in Coconut source)
    def _cached(key: T.Any, fence: Fence[T.Any], cache: frozendict[T.Any, Fence[T.Any]]) -> (_coconut.typing.Tuple[frozendict, (_coconut.typing.Tuple[bool, Fence[T.Any]])]):  #530 (line in Coconut source)

        _coconut_case_key_0 = key  #532 (line in Coconut source)
        if _coconut_case_key_0 in cache:  #532 (line in Coconut source)
            return (cache, (False, cache[_coconut_case_key_0]))  #532 (line in Coconut source)
        return (cache | {key: fence}, (True, fence))  #533 (line in Coconut source)


else:  #530 (line in Coconut source)
    @_coconut_match_params('0 key, fence, cache', {"key": 'T.Any', "fence": 'Fence[T.Any]', "cache": 'frozendict[T.Any, Fence[T.Any]]', "return": '(_coconut.typing.Tuple[frozendict, (_coconut.typing.Tuple[bool, Fence[T.Any]])])'})  #530 (line in Coconut source)
    def _cached(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #530 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #530 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #530 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #530 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #530 (line in Coconut source)
        if not _coconut_match_check_12:  #532 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #532 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("key" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("cache" in _coconut_match_kwargs)):  #532 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #532 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cache")  #532 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_temp_38  #532 (line in Coconut source)
                if not _coconut_match_kwargs:  #532 (line in Coconut source)
                    _coconut_match_check_12 = True  #532 (line in Coconut source)
            if _coconut_match_check_12:  #532 (line in Coconut source)
                key = _coconut_match_set_name_key  #532 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #532 (line in Coconut source)
                if key in cache:  #532 (line in Coconut source)

                    return (cache, (False, cache[key]))  #532 (line in Coconut source)
                else:  #532 (line in Coconut source)
                    _coconut_match_check_12 = False  #532 (line in Coconut source)

        if not _coconut_match_check_12:  #533 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #533 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("fence" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("cache" in _coconut_match_kwargs)):  #533 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #533 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fence")  #533 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cache")  #533 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_39  #533 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_temp_40  #533 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_temp_41  #533 (line in Coconut source)
                if not _coconut_match_kwargs:  #533 (line in Coconut source)
                    _coconut_match_check_12 = True  #533 (line in Coconut source)
            if _coconut_match_check_12:  #533 (line in Coconut source)
                key = _coconut_match_set_name_key  #533 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #533 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #533 (line in Coconut source)

                return (cache | {key: fence}, (True, fence))  #533 (line in Coconut source)



        if _coconut_match_check_12 is False:  #530 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cached:', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)




@_coconut_tco  #536 (line in Coconut source)
def _fill_cache(act: Action[T.Any], fence: Fence[T.Any]) -> Action[T.Any]:  #536 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLocal(ident), (lambda before: ((bind)(  #537 (line in Coconut source)
        (seqM)(  #539 (line in Coconut source)
        modifyLocal(_coconut.operator.methodcaller("_replace", depends=())),  #538 (line in Coconut source)
        tryAction(act)),  #539 (line in Coconut source)
        (lambda result:  #540 (line in Coconut source)
        (seqM)(  #545 (line in Coconut source)
        (bind)(getLocal(((lambda _coconut_obj: _coconut_obj.depends) if TYPE_CHECKING else _coconut.operator.attrgetter("depends"))), (lambda depends:  #540 (line in Coconut source)
            ((seqM)(  #544 (line in Coconut source)
            modifyLocal(  #541 (line in Coconut source)
                lambda local: mergeDepends(local._replace(depends=before.depends), depends)),  #542 (line in Coconut source)
            withEnv(lambda _: signalFence(fence, (fmap)(lambda x: (x, depends), result))))))),  #544 (line in Coconut source)
        either(throwAction, pure, result)))))))  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_cache)  #536 (line in Coconut source)


if TYPE_CHECKING:  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    def _add_cached(result: (_coconut.typing.Tuple[T.Any, T.Any])) -> Action[T.Any]:  #549 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #549 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.tuple) and _coconut.len(result) == 2:  #549 (line in Coconut source)
                pass  #549 (line in Coconut source)
            else:  #549 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(result, result if not _coconut.isinstance(result, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #549 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.abc.Sequence) and _coconut.len(result) == 2:  #551 (line in Coconut source)
            x = result[0]  # pyright: ignore[reportGeneralTypeIssues]  #551 (line in Coconut source)
            depends = result[1]  # pyright: ignore[reportGeneralTypeIssues]  #551 (line in Coconut source)
            return (seqM)(modifyLocal(lambda local: mergeDepends(local, depends)), pure(  #551 (line in Coconut source)
                x))  #552 (line in Coconut source)


        raise _coconut.NotImplementedError  #549 (line in Coconut source)
else:  #549 (line in Coconut source)
    @_coconut_tco  #549 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '(_coconut.typing.Tuple[T.Any, T.Any])', "return": 'Action[T.Any]'})  #550 (line in Coconut source)
    def _add_cached(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #549 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #549 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #549 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #549 (line in Coconut source)
        if not _coconut_match_check_13:  #551 (line in Coconut source)
            if _coconut_match_args_len == 1:  #551 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #551 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2):  #551 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_42[0]  #551 (line in Coconut source)
                    _coconut_match_set_name_depends = _coconut_match_temp_42[1]  #551 (line in Coconut source)
                    if not _coconut_match_kwargs:  #551 (line in Coconut source)
                        _coconut_match_check_13 = True  #551 (line in Coconut source)
            if _coconut_match_check_13:  #551 (line in Coconut source)
                x = _coconut_match_set_name_x  #551 (line in Coconut source)
                depends = _coconut_match_set_name_depends  #551 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #551 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _add_cached:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #551 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(modifyLocal(lambda local: mergeDepends(local, depends)), pure(  #551 (line in Coconut source)
                    x))  #552 (line in Coconut source)



        if _coconut_match_check_13 is False:  #549 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_cached:', _coconut_match_args, _coconut_match_kwargs)  #549 (line in Coconut source)




@_coconut_tco  #556 (line in Coconut source)
def mergeDepends(local: Local, depends: T.Any) -> Local:  #556 (line in Coconut source)
    return _coconut_tail_call_of(local._replace)(  #557 (line in Coconut source)
        depends=reduce(lambda rest, group: (group, rest), _in_order(depends), local.depends))  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeDepends)  #556 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #562 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #562 (line in Coconut source)

@_coconut_tco  #562 (line in Coconut source)
def newCache(act: _coconut.typing.Callable[[_coconut_typevar_K_1], Action[_coconut_typevar_V_1]]) -> Rules[_coconut.typing.Callable[[_coconut_typevar_K_1], Action[_coconut_typevar_V_1]]]:  #562 (line in Coconut source)
    """
    newCache :: (Eq k, Hashable k) => (k -> Action v) -> Rules (k -> Action v)
    -- a function that runs act only once for each key in a build, and shares
    --  what it needed, for something like parsing a file
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(rulesIO)(newCacheIO(act))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCache)  #562 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #571 (line in Coconut source)

@_coconut_tco  #571 (line in Coconut source)
def orderOnlyAction(act: Action[_coconut_typevar_A_23]) -> Action[_coconut_typevar_A_23]:  #571 (line in Coconut source)
    """
    orderOnlyAction :: Action a -> Action a
    -- act, without depending on what it needs
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLocal(((lambda _coconut_obj: _coconut_obj.depends) if TYPE_CHECKING else _coconut.operator.attrgetter("depends"))),  #576 (line in Coconut source)
        (lambda before: (bind)(act,  #577 (line in Coconut source)
            (lambda x: (fmap)(const(x), modifyLocal(_coconut.operator.methodcaller("_replace", depends=before)))))))  #578 (line in Coconut source)


# Lint's checks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderOnlyAction)  #571 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def _if_linting(act: Action[Unit]) -> Action[Unit]:  #586 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions,  #587 (line in Coconut source)
        (lambda opts: act if (isinstance)(opts.shakeLint, Just) else pure(())))  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_if_linting)  #586 (line in Coconut source)


def needed_by(local: Local) -> T.Set[T.Any]:  #592 (line in Coconut source)
    return {entry.key for group in _in_order(local.depends) for entry in group}  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(needed_by)  #592 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def lintTrackRead(keys: _coconut.typing.Iterable[T.Any]) -> Action[Unit]:  #597 (line in Coconut source)
    """
    lintTrackRead :: ShakeValue key => [key] -> Action ()
    -- says that a rule has used the values of keys, which it should need
    """  #601 (line in Coconut source)
    return _coconut_tail_call_of(_if_linting)(_track(tuple(keys), lambda local, used: local._replace(reads=local.reads + tuple(  #602 (line in Coconut source)
        (key for key in used if key not in needed_by(local))))))  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintTrackRead)  #597 (line in Coconut source)


@_coconut_tco  #607 (line in Coconut source)
def lintTrackWrite(keys: _coconut.typing.Iterable[T.Any]) -> Action[Unit]:  #607 (line in Coconut source)
    """
    lintTrackWrite :: ShakeValue key => [key] -> Action ()
    -- says that a rule has changed the values of keys, which no other should
    """  #611 (line in Coconut source)
    return _coconut_tail_call_of(_if_linting)(  #612 (line in Coconut source)
        _track(tuple(keys), lambda local, used: local._replace(writes=local.writes + used)))  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintTrackWrite)  #607 (line in Coconut source)


@_coconut_tco  #617 (line in Coconut source)
def _track(  #617 (line in Coconut source)
    keys: T.Tuple[T.Any, ...],  #618 (line in Coconut source)
    add: _coconut.typing.Callable[[Local, T.Tuple[T.Any, ...]], Local]  #619 (line in Coconut source)
    ) -> Action[Unit]:  #620 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv, (lambda env: modifyLocal(lambda local: add(local, tuple(  #621 (line in Coconut source)
        (key for key in keys if Just(key) != topKey(env) and not _allowed(local, key)))))))  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_track)  #617 (line in Coconut source)


def _allowed(local: Local, key: T.Any) -> bool:  #626 (line in Coconut source)
    return any(  #626 (line in Coconut source)
        (allow(key) for allow in local.allows))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allowed)  #626 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def lintTrackAllow(allow: _coconut.typing.Callable[[T.Any], bool]) -> Action[Unit]:  #631 (line in Coconut source)
    """
    lintTrackAllow :: ShakeValue key => (key -> Bool) -> Action ()
    -- lets the rule use and change the keys for which allow is true (allow
    --  gets keys of every type)
    """  #636 (line in Coconut source)
    return _coconut_tail_call_of(_if_linting)(modifyLocal(lambda local: local._replace(allows=(*local.allows, allow))))  #637 (line in Coconut source)


#: lintTrackFinished :: Action ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintTrackAllow)  #631 (line in Coconut source)


lintTrackFinished: Action[Unit] = (bind)(getEnv, (lambda env: (bind)(getLocal(ident)  #641 (line in Coconut source)
    , (lambda local: (bind)(withEnv(lambda _: IO(lambda: _check_tracked(env, local))),  #642 (line in Coconut source)
        (lambda unexpected: withEnv(  #643 (line in Coconut source)
            lambda _: atomicModifyIORef(  #644 (line in Coconut source)
                env.shared.absent, lambda absent: (absent + unexpected, ())))))))))  #645 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #641 (line in Coconut source)


def _check_tracked(env: Env, local: Local) -> T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]:  #652 (line in Coconut source)
    depends = needed_by(local)  #653 (line in Coconut source)
    used = {key for key in local.reads if not _allowed(local, key)}  #654 (line in Coconut source)
    _check_used(  #655 (line in Coconut source)
        "used but not depended upon", [key for key in used if key not in depends])  #656 (line in Coconut source)
# (something that was built by a rule has to be needed before it's used)
    entries = env.shared.database.entries  #659 (line in Coconut source)
    _check_used(  #660 (line in Coconut source)
        "depended upon after being used",  #661 (line in Coconut source)
        [key for key in used if T.cast(T.Any, statusOf(entries[key])).result.depends])  #662 (line in Coconut source)
    top = topKey(env)  #664 (line in Coconut source)
    return tuple(  #665 (line in Coconut source)
        ((maybe(key, ident, top), key)  #666 (line in Coconut source)
        for key in set(local.writes)  #667 (line in Coconut source)
        if not _allowed(local, key)))  #668 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_tracked)  #652 (line in Coconut source)


def _check_used(problem: str, keys: T.List[T.Any]) -> (_coconut.typing.Tuple[()]):  #672 (line in Coconut source)
    if keys:  #673 (line in Coconut source)
        raise errorStructured(  #674 (line in Coconut source)
            f"Lint checking error - {('value was' if len(keys) == 1 else f'{len(keys)} values were')} {problem}",  #675 (line in Coconut source)
            [("Used", Just(showKey(key))) for key in keys],  #676 (line in Coconut source)
            "")  #677 (line in Coconut source)
    return ()  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_used)  #672 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def lintCurrentDirectory(wanted: str, when_: str) -> IO[Unit]:  #682 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getCurrentDirectory, (lambda now: pure(()) if now == wanted else throwIO(errorStructured(  #683 (line in Coconut source)
        "Lint checking error - current directory has changed",  #684 (line in Coconut source)
        [("When", Just(when_)), ("Wanted", Just(wanted)), ("Got", Just(now))],  #685 (line in Coconut source)
        ""))))  #686 (line in Coconut source)


# What a rule says about itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintCurrentDirectory)  #682 (line in Coconut source)


@_coconut_tco  #693 (line in Coconut source)
def _produces(checked: bool, paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #693 (line in Coconut source)
    return _coconut_tail_call_of(modifyLocal)(  #694 (line in Coconut source)
        lambda local: local._replace(  #695 (line in Coconut source)
            produces=local.produces + tuple(((checked, path) for path in paths))))  #696 (line in Coconut source)


#: producesChecked :: [FilePath] -> Action ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_produces)  #693 (line in Coconut source)


producesChecked: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], Action[Unit]] = _coconut_partial(_produces, True)  #702 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #702 (line in Coconut source)

#: producesUnchecked :: [FilePath] -> Action ()
producesUnchecked: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], Action[Unit]] = _coconut_partial(_produces, False)  #705 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #705 (line in Coconut source)


#: producesCheck :: Action ()
producesCheck: Action[Unit] = (bind)(getLocal(((lambda _coconut_obj: _coconut_obj.produces) if TYPE_CHECKING else _coconut.operator.attrgetter("produces"))), (lambda produces: withEnv(lambda _: IO(  #709 (line in Coconut source)
    lambda: _check_files(  #710 (line in Coconut source)
        [path for checked, path in produces if checked and not _os.path.isfile(path)])))))  #711 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #709 (line in Coconut source)


def _check_files(missing: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[()]):  #716 (line in Coconut source)
    if missing:  #717 (line in Coconut source)
        raise errorStructured(  #718 (line in Coconut source)
            "Files declared by 'produces' not produced",  #719 (line in Coconut source)
            [(f"File {i}", Just(path)) for i, path in enumerate(missing, 1)],  #720 (line in Coconut source)
            "")  #721 (line in Coconut source)
    return ()  #723 (line in Coconut source)


# Resources:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_files)  #716 (line in Coconut source)


class Resource(_coconut.typing.NamedTuple("Resource", [("name", 'str'), ("order", 'int'), ("acquire", '_coconut.typing.Callable[[Env, int], IO[Maybe[Fence[Unit]]]]'), ("release", '_coconut.typing.Callable[[Env, int], IO[Unit]]')])):  #729 (line in Coconut source)
    """
    data Resource
    -- something of which there is only so much, or that can only be used so
    --  often (see newResource and newThrottle)
    """  #739 (line in Coconut source)
    __slots__ = ()  #729 (line in Coconut source)
    _coconut_is_data = True  #729 (line in Coconut source)
    __match_args__ = ('name', 'order', 'acquire', 'release')  #729 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #729 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #729 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #729 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #729 (line in Coconut source)
    if not TYPE_CHECKING:  #729 (line in Coconut source)
        name: str  #729 (line in Coconut source)
        order: int  #729 (line in Coconut source)
        acquire: _coconut.typing.Callable[[Env, int], IO[Maybe[Fence[Unit]]]]  #729 (line in Coconut source)
        release: _coconut.typing.Callable[[Env, int], IO[Unit]]  #729 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #729 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #729 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #729 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #729 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, order, acquire, release,) = _coconut.data_field_getters(4)  #729 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #729 (line in Coconut source)

    def __repr__(self) -> str:  #740 (line in Coconut source)
        return self.name  #740 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #742 (line in Coconut source)
        return ((isinstance)(other, Resource) and self.order == other.order)  #743 (line in Coconut source)


    def __hash__(self) -> int:  #746 (line in Coconut source)
        return self.order  #746 (line in Coconut source)


#: (what tells resources apart, and the order in which they're acquired)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'order', 'acquire', 'release'))  #746 (line in Coconut source)

_resource_numbers = iter(count(1))  #750 (line in Coconut source)


def _check_quantity(shown: str, limit: int, wanted: int) -> (_coconut.typing.Tuple[()]):  #753 (line in Coconut source)
    if wanted < 0:  #754 (line in Coconut source)
        raise userError(  #755 (line in Coconut source)
            f"You cannot acquire a negative quantity of {shown}, requested {wanted}")  #756 (line in Coconut source)
    if wanted > limit:  #758 (line in Coconut source)
        raise userError(  #759 (line in Coconut source)
            f"You cannot acquire more than {limit} of {shown}, requested {wanted}")  #760 (line in Coconut source)
    return ()  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_quantity)  #753 (line in Coconut source)


def _check_limit(kind: str, name: str, limit: int) -> (_coconut.typing.Tuple[()]):  #765 (line in Coconut source)
    if limit < 0:  #766 (line in Coconut source)
        raise userError(  #767 (line in Coconut source)
            f"You cannot create a {kind} named {name} with a negative quantity, you used {limit}")  #768 (line in Coconut source)
    return ()  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_limit)  #765 (line in Coconut source)


class _Finite(_coconut.typing.NamedTuple("_Finite", [("available", 'int'), ("waiting", 'T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]')])):  #773 (line in Coconut source)
    """How much of a resource is left, and what waits for some of it."""  #774 (line in Coconut source)


    __slots__ = ()  #773 (line in Coconut source)
    _coconut_is_data = True  #773 (line in Coconut source)
    __match_args__ = ('available', 'waiting')  #773 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #773 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #773 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #773 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #773 (line in Coconut source)
    def __eq__(self, other):  #773 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #773 (line in Coconut source)
    def __hash__(self):  #773 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #773 (line in Coconut source)
    if not TYPE_CHECKING:  #773 (line in Coconut source)
        available: int  #773 (line in Coconut source)
        waiting: T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]  #773 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #773 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #773 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #773 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #773 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #773 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (available, waiting,) = _coconut.data_field_getters(2)  #773 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #773 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('available', 'waiting'))  #773 (line in Coconut source)

@_coconut_tco  #777 (line in Coconut source)
def newResourceIO(name: str, limit: int) -> IO[Resource]:  #777 (line in Coconut source)
    """
    newResourceIO :: String -> Int -> IO Resource
    """  #780 (line in Coconut source)
    _coconut_where_shown_0 = f"Resource {name}"  #793 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(  #781 (line in Coconut source)
        lambda state: Resource(  #782 (line in Coconut source)
            _coconut_where_shown_0,  #783 (line in Coconut source)
            -next(_resource_numbers),  #784 (line in Coconut source)
            lambda _, wanted: (bind)((seqM)(IO(lambda: _check_quantity(_coconut_where_shown_0, limit, wanted)), newFence()),  #785 (line in Coconut source)
                (lambda fence: atomicModifyIORef(state, _coconut_partial(_take, wanted, fence)))),  #786 (line in Coconut source)
            lambda _, given:  #788 (line in Coconut source)
            (bind)(  #790 (line in Coconut source)
            atomicModifyIORef(  #788 (line in Coconut source)
                state, lambda finite: _hand_out(finite._replace(available=finite.available + given), pure(()))),  #789 (line in Coconut source)
            ident)),  #790 (line in Coconut source)
        (seqM)(IO(lambda: _check_limit("resource", name, limit)), newIORef(_Finite(limit, ()))))  #781 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newResourceIO)  #777 (line in Coconut source)


if TYPE_CHECKING:  #796 (line in Coconut source)
    def _take(wanted: int, fence: Fence[Unit], finite: _Finite) -> (_coconut.typing.Tuple[_Finite, Maybe[Fence[Unit]]]):  #796 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #796 (line in Coconut source)
            if _coconut.isinstance(finite, _Finite):  #796 (line in Coconut source)
                pass  #796 (line in Coconut source)
            else:  #796 (line in Coconut source)
                _coconut.match_must_be_total(finite)  #796 (line in Coconut source)
        if _coconut.isinstance(finite, _Finite):  #798 (line in Coconut source)
            _coconut_case_available_0 = finite.available  #798 (line in Coconut source)
            _coconut_case_waiting_0 = finite.waiting  #798 (line in Coconut source)
            if wanted <= _coconut_case_available_0:  #798 (line in Coconut source)
                return (_Finite(_coconut_case_available_0 - wanted, _coconut_case_waiting_0), nothing)  #799 (line in Coconut source)
        if _coconut.isinstance(finite, _Finite):  #801 (line in Coconut source)
            _coconut_case_available_1 = finite.available  #801 (line in Coconut source)
            _coconut_case_waiting_1 = finite.waiting  #801 (line in Coconut source)
            return (_Finite(_coconut_case_available_1, (*_coconut_case_waiting_1, (wanted, fence))), Just(fence))  #801 (line in Coconut source)


        raise _coconut.NotImplementedError  #796 (line in Coconut source)
else:  #796 (line in Coconut source)
    @_coconut_match_params('3 wanted, fence, finite', {"wanted": 'int', "fence": 'Fence[Unit]', "finite": '_Finite', "return": '(_coconut.typing.Tuple[_Finite, Maybe[Fence[Unit]]])'})  #796 (line in Coconut source)
    def _take(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #796 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #796 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #796 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #796 (line in Coconut source)
        if not _coconut_match_check_14:  #798 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("wanted" not in _coconut_match_kwargs):  #798 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #798 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2]  #798 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, _Finite):  #798 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is _Finite and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, _Finite, '_Finite', 2)  #798 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #798 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_44[0]  #798 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_44[1]  #798 (line in Coconut source)
                        if not _coconut_match_kwargs:  #798 (line in Coconut source)
                            _coconut_match_check_14 = True  #798 (line in Coconut source)
            if _coconut_match_check_14:  #798 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #798 (line in Coconut source)
                available = _coconut_match_set_name_available  #798 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #798 (line in Coconut source)
                if wanted <= available:  #798 (line in Coconut source)

                    return (_Finite(available - wanted, waiting), nothing)  #799 (line in Coconut source)
                else:  #798 (line in Coconut source)
                    _coconut_match_check_14 = False  #798 (line in Coconut source)

        if not _coconut_match_check_14:  #800 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("wanted" not in _coconut_match_kwargs) and ("fence" not in _coconut_match_kwargs):  #800 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #800 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_args[1]  #800 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2]  #800 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, _Finite):  #800 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is _Finite and _coconut.len(_coconut_match_temp_45) == 2 else _coconut_match_data_fields(_coconut_match_temp_45, _Finite, '_Finite', 2)  #800 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #800 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_46[0]  #800 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_46[1]  #800 (line in Coconut source)
                        if not _coconut_match_kwargs:  #800 (line in Coconut source)
                            _coconut_match_check_14 = True  #800 (line in Coconut source)
            if _coconut_match_check_14:  #800 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #800 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #800 (line in Coconut source)
                available = _coconut_match_set_name_available  #800 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #800 (line in Coconut source)

                return (_Finite(available, (*waiting, (wanted, fence))), Just(fence))  #801 (line in Coconut source)



        if _coconut_match_check_14 is False:  #796 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take:', _coconut_match_args, _coconut_match_kwargs)  #796 (line in Coconut source)




@_coconut_tco  #805 (line in Coconut source)
def _hand_out(finite: _Finite, done: IO[Unit]) -> (_coconut.typing.Tuple[_Finite, IO[Unit]]):  #805 (line in Coconut source)
    """Gives what's available to whatever is waiting and can use it."""  #806 (line in Coconut source)
    while True:  #805 (line in Coconut source)
        first = next((  #807 (line in Coconut source)
                i  #809 (line in Coconut source)
                for i, (wanted, _) in enumerate(finite.waiting)  #810 (line in Coconut source)
                if wanted <= finite.available),  #811 (line in Coconut source)
            None)  #813 (line in Coconut source)
        if first is None:  #815 (line in Coconut source)
            return (finite, done)  #816 (line in Coconut source)
        wanted, fence = finite.waiting[first]  #817 (line in Coconut source)
        try:  #818 (line in Coconut source)
            _coconut_tre_check_0 = _hand_out is _coconut_recursive_func_0  #818 (line in Coconut source)
        except _coconut.NameError:  #818 (line in Coconut source)
            _coconut_tre_check_0 = False  #818 (line in Coconut source)
        if _coconut_tre_check_0:  #818 (line in Coconut source)
            (finite, done,) = (  #818 (line in Coconut source)
                _Finite(  #819 (line in Coconut source)
                    finite.available - wanted,  #820 (line in Coconut source)
                    finite.waiting[:first] + finite.waiting[first + 1:]),  #821 (line in Coconut source)
                (seqM)(done, signalFence(fence, Right(()))),)  #823 (line in Coconut source)
            continue  #818 (line in Coconut source)
        else:  #818 (line in Coconut source)
            return _coconut_tail_call_of(_hand_out)(  #818 (line in Coconut source)
                _Finite(  #819 (line in Coconut source)
                    finite.available - wanted,  #820 (line in Coconut source)
                    finite.waiting[:first] + finite.waiting[first + 1:]),  #821 (line in Coconut source)
                (seqM)(done, signalFence(fence, Right(()))))  #823 (line in Coconut source)
        return None  #805 (line in Coconut source)


_coconut_recursive_func_0 = _hand_out  #805 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hand_out)  #805 (line in Coconut source)


class _Throttled(_coconut.typing.NamedTuple("_Throttled", [("available", 'int'), ("waiting", 'T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]'), ("stop", 'IO[Unit]')])):  #827 (line in Coconut source)
    """Like _Finite, but in order, and with how to say that the pool can finish."""  #828 (line in Coconut source)


    __slots__ = ()  #827 (line in Coconut source)
    _coconut_is_data = True  #827 (line in Coconut source)
    __match_args__ = ('available', 'waiting', 'stop')  #827 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #827 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #827 (line in Coconut source)
    def __eq__(self, other):  #827 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #827 (line in Coconut source)
    def __hash__(self):  #827 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #827 (line in Coconut source)
    if not TYPE_CHECKING:  #827 (line in Coconut source)
        available: int  #827 (line in Coconut source)
        waiting: T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]  #827 (line in Coconut source)
        stop: IO[Unit]  #827 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #827 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #827 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #827 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #827 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #827 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (available, waiting, stop,) = _coconut.data_field_getters(3)  #827 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #827 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('available', 'waiting', 'stop'))  #827 (line in Coconut source)

@_coconut_tco  #831 (line in Coconut source)
def newThrottleIO(name: str, limit: int, period: float) -> IO[Resource]:  #831 (line in Coconut source)
    """
    newThrottleIO :: String -> Int -> Double -> IO Resource
    """  #834 (line in Coconut source)
    _coconut_where_shown_1 = f"Throttle {name}"  #849 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(  #835 (line in Coconut source)
        lambda state: Resource(  #836 (line in Coconut source)
            _coconut_where_shown_1,  #837 (line in Coconut source)
            next(_resource_numbers),  #838 (line in Coconut source)
            lambda env, wanted: (bind)((seqM)(IO(lambda: _check_quantity(_coconut_where_shown_1, limit, wanted)), newFence()),  #839 (line in Coconut source)
                (lambda fence: (bind)(keepAlivePool(env.shared.pool)  #840 (line in Coconut source)
                    , (lambda stop: (bind)(atomicModifyIORef(state, _coconut_partial(_take_throttled, wanted, fence, stop)), ident))))),  #841 (line in Coconut source)
            lambda _, given:  #844 (line in Coconut source)
            (fmap)(const(()),  #846 (line in Coconut source)
            forkIO(  #844 (line in Coconut source)
            (bind)(  #846 (line in Coconut source)
            (seqM)(sleep(period), atomicModifyIORef(  #844 (line in Coconut source)
                state, lambda throttled: _let_through(throttled, given, pure(())))),  #845 (line in Coconut source)
            ident)))),  #846 (line in Coconut source)
        (seqM)(IO(lambda: _check_limit("throttle", name, limit)), newIORef(_Throttled(limit, (), pure(())))))  #835 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newThrottleIO)  #831 (line in Coconut source)


if TYPE_CHECKING:  #852 (line in Coconut source)
    def _take_throttled(wanted: int, fence: Fence[Unit], stop: IO[Unit], throttled: _Throttled) -> (_coconut.typing.Tuple[_Throttled, IO[Maybe[Fence[Unit]]]]):  #852 (line in Coconut source)
# (while anything is waiting, only a timer will go on with it)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) == 0 and _coconut.bool():  #855 (line in Coconut source)
            _coconut_case_available_2 = throttled.available  #855 (line in Coconut source)
            old = throttled.stop  #855 (line in Coconut source)
            if wanted <= _coconut_case_available_2:  #855 (line in Coconut source)
                return (_Throttled(_coconut_case_available_2 - wanted, (), old), (fmap)(const(nothing), stop))  #856 (line in Coconut source)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) == 0 and _coconut.bool():  #857 (line in Coconut source)
            _coconut_case_available_3 = throttled.available  #857 (line in Coconut source)
            return (_Throttled(0, ((wanted - _coconut_case_available_3, fence),), stop), pure(Just(fence)))  #858 (line in Coconut source)
        return (  #859 (line in Coconut source)
            throttled._replace(waiting=(*throttled.waiting, (wanted, fence))),  #860 (line in Coconut source)
            (fmap)(const(Just(fence)), stop))  #861 (line in Coconut source)


else:  #852 (line in Coconut source)
    @_coconut_match_params('0 wanted, fence, stop, throttled', {"wanted": 'int', "fence": 'Fence[Unit]', "stop": 'IO[Unit]', "throttled": '_Throttled', "return": '(_coconut.typing.Tuple[_Throttled, IO[Maybe[Fence[Unit]]]])'})  #852 (line in Coconut source)
    def _take_throttled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #852 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #852 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #852 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #852 (line in Coconut source)
        if not _coconut_match_check_15:  #855 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("wanted" not in _coconut_match_kwargs) and ("stop" not in _coconut_match_kwargs):  #855 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #855 (line in Coconut source)
                _coconut_match_set_name_stop = _coconut_match_args[2]  #855 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[3]  #855 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, _Throttled):  #855 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is _Throttled and _coconut.len(_coconut_match_temp_47) == 3 else _coconut_match_data_fields(_coconut_match_temp_47, _Throttled, '_Throttled', 3)  #855 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #855 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_48[0]  #855 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[1]  #855 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_48[2]  #855 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 0):  #855 (line in Coconut source)
                            if not _coconut_match_kwargs:  #855 (line in Coconut source)
                                _coconut_match_check_15 = True  #855 (line in Coconut source)
            if _coconut_match_check_15:  #855 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #855 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #855 (line in Coconut source)
                available = _coconut_match_set_name_available  #855 (line in Coconut source)
                old = _coconut_match_set_name_old  #855 (line in Coconut source)
                if wanted <= available:  #855 (line in Coconut source)
                    if _coconut_match_check_15 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #855 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _take_throttled:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #855 (line in Coconut source)

                    return (_Throttled(available - wanted, (), old), (fmap)(const(nothing), stop))  #856 (line in Coconut source)
                else:  #855 (line in Coconut source)
                    _coconut_match_check_15 = False  #855 (line in Coconut source)

        if not _coconut_match_check_15:  #857 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("wanted" not in _coconut_match_kwargs) and ("fence" not in _coconut_match_kwargs) and ("stop" not in _coconut_match_kwargs):  #857 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #857 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_args[1]  #857 (line in Coconut source)
                _coconut_match_set_name_stop = _coconut_match_args[2]  #857 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[3]  #857 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, _Throttled):  #857 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is _Throttled and _coconut.len(_coconut_match_temp_50) == 3 else _coconut_match_data_fields(_coconut_match_temp_50, _Throttled, '_Throttled', 3)  #857 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #857 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_51[0]  #857 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_51[1]  #857 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 0):  #857 (line in Coconut source)
                            if not _coconut_match_kwargs:  #857 (line in Coconut source)
                                _coconut_match_check_15 = True  #857 (line in Coconut source)
            if _coconut_match_check_15:  #857 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #857 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #857 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #857 (line in Coconut source)
                available = _coconut_match_set_name_available  #857 (line in Coconut source)
                if _coconut_match_check_15 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #857 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _take_throttled:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #857 (line in Coconut source)

                return (_Throttled(0, ((wanted - available, fence),), stop), pure(Just(fence)))  #858 (line in Coconut source)

        if not _coconut_match_check_15:  #859 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("fence" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stop" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("throttled" in _coconut_match_kwargs)):  #859 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wanted")  #859 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fence")  #859 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stop")  #859 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("throttled")  #859 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_53  #859 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_temp_54  #859 (line in Coconut source)
                _coconut_match_set_name_stop = _coconut_match_temp_55  #859 (line in Coconut source)
                _coconut_match_set_name_throttled = _coconut_match_temp_56  #859 (line in Coconut source)
                if not _coconut_match_kwargs:  #859 (line in Coconut source)
                    _coconut_match_check_15 = True  #859 (line in Coconut source)
            if _coconut_match_check_15:  #859 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #859 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #859 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #859 (line in Coconut source)
                throttled = _coconut_match_set_name_throttled  #859 (line in Coconut source)

                return (throttled._replace(waiting=(*throttled.waiting, (wanted, fence))),  #860 (line in Coconut source)
                    (fmap)(const(Just(fence)), stop))  #861 (line in Coconut source)



        if _coconut_match_check_15 is False:  #852 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take_throttled:', _coconut_match_args, _coconut_match_kwargs)  #852 (line in Coconut source)




if TYPE_CHECKING:  #865 (line in Coconut source)
    @_coconut_tco  #865 (line in Coconut source)
    def _let_through(throttled: _Throttled, given: int, done: IO[Unit]) -> (_coconut.typing.Tuple[_Throttled, IO[Unit]]):  #865 (line in Coconut source)

        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) == 0 and _coconut.bool():  #867 (line in Coconut source)
            available = throttled.available  #867 (line in Coconut source)
            _coconut_case_stop_0 = throttled.stop  #867 (line in Coconut source)
            return (_Throttled(available + given, (), pure(())), (seqM)(done, _coconut_case_stop_0))  #868 (line in Coconut source)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) >= 1 and _coconut.bool():  #870 (line in Coconut source)
            _coconut_case_item_3 = throttled.waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #869 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #869 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #869 (line in Coconut source)
            _coconut_case_wanted_0 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #869 (line in Coconut source)
            _coconut_case_fence_0 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #869 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.tuple(throttled.waiting)[1:]  #870 (line in Coconut source)
            _coconut_case_stop_1 = throttled.stop  #870 (line in Coconut source)
            if given >= _coconut_case_wanted_0:  #872 (line in Coconut source)
                return _let_through(  #874 (line in Coconut source)
                    _Throttled(0, _coconut_case_rest_0, _coconut_case_stop_1),  #875 (line in Coconut source)
                    given -  #876 (line in Coconut source)
                    _coconut_case_wanted_0, (seqM)(done, signalFence(_coconut_case_fence_0, Right(()))))  #877 (line in Coconut source)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) >= 1 and _coconut.bool():  #879 (line in Coconut source)
            _coconut_case_item_4 = throttled.waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #879 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #879 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #879 (line in Coconut source)
            _coconut_case_wanted_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #879 (line in Coconut source)
            _coconut_case_fence_1 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #879 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.tuple(throttled.waiting)[1:]  #879 (line in Coconut source)
            _coconut_case_stop_2 = throttled.stop  #879 (line in Coconut source)
            return (_Throttled(0, ((_coconut_case_wanted_1 - given, _coconut_case_fence_1), *_coconut_case_rest_1), _coconut_case_stop_2), done)  #880 (line in Coconut source)


        raise _coconut.NotImplementedError  #865 (line in Coconut source)
else:  #865 (line in Coconut source)
    @_coconut_tco  #865 (line in Coconut source)
    @_coconut_match_params('1 throttled, given, done', {"throttled": '_Throttled', "given": 'int', "done": 'IO[Unit]', "return": '(_coconut.typing.Tuple[_Throttled, IO[Unit]])'})  #866 (line in Coconut source)
    def _let_through(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #865 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #865 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #865 (line in Coconut source)
        while True:  #865 (line in Coconut source)
            _coconut_match_check_16 = False  # type: _coconut.bool  #865 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #865 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #865 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #865 (line in Coconut source)
            if not _coconut_match_check_16:  #867 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #867 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("given" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #867 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #867 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("given")  #867 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #867 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, _Throttled):  #867 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is _Throttled and _coconut.len(_coconut_match_temp_57) == 3 else _coconut_match_data_fields(_coconut_match_temp_57, _Throttled, '_Throttled', 3)  #867 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_match_temp_58  #867 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_59  #867 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #867 (line in Coconut source)
                            _coconut_match_set_name_available = _coconut_match_temp_60[0]  #867 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_match_temp_60[1]  #867 (line in Coconut source)
                            _coconut_match_set_name_stop = _coconut_match_temp_60[2]  #867 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 0):  #867 (line in Coconut source)
                                if not _coconut_match_kwargs:  #867 (line in Coconut source)
                                    _coconut_match_check_16 = True  #867 (line in Coconut source)
                if _coconut_match_check_16:  #867 (line in Coconut source)
                    available = _coconut_match_set_name_available  #867 (line in Coconut source)
                    stop = _coconut_match_set_name_stop  #867 (line in Coconut source)
                    given = _coconut_match_set_name_given  #867 (line in Coconut source)
                    done = _coconut_match_set_name_done  #867 (line in Coconut source)
                    if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #867 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _let_through:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #867 (line in Coconut source)

                    return (_Throttled(available + given, (), pure(())), (seqM)(done, stop))  #868 (line in Coconut source)

            if not _coconut_match_check_16:  #869 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #869 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("given" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #869 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #869 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("given")  #869 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #869 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, _Throttled):  #869 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is _Throttled and _coconut.len(_coconut_match_temp_62) == 3 else _coconut_match_data_fields(_coconut_match_temp_62, _Throttled, '_Throttled', 3)  #869 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_match_temp_63  #869 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_64  #869 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #869 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_match_temp_65[1]  #869 (line in Coconut source)
                            _coconut_match_set_name_stop = _coconut_match_temp_65[2]  #869 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list) or _coconut.isinstance(_coconut_match_temp_66, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_66) >= 1):  #869 (line in Coconut source)
                                _coconut_match_temp_67 = _coconut_match_temp_66[0]  #869 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 2):  #869 (line in Coconut source)
                                    _coconut_match_set_name_wanted = _coconut_match_temp_67[0]  #869 (line in Coconut source)
                                    _coconut_match_set_name_fence = _coconut_match_temp_67[1]  #869 (line in Coconut source)
                                    _coconut_match_temp_68 = _coconut.tuple(_coconut_match_temp_66)[1:]  #869 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_68  #869 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #869 (line in Coconut source)
                                        _coconut_match_check_16 = True  #869 (line in Coconut source)
                if _coconut_match_check_16:  #869 (line in Coconut source)
                    wanted = _coconut_match_set_name_wanted  #869 (line in Coconut source)
                    fence = _coconut_match_set_name_fence  #869 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #869 (line in Coconut source)
                    stop = _coconut_match_set_name_stop  #869 (line in Coconut source)
                    given = _coconut_match_set_name_given  #869 (line in Coconut source)
                    done = _coconut_match_set_name_done  #869 (line in Coconut source)
                    if given >= wanted:  #872 (line in Coconut source)
                        if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_66, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #869 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _let_through:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #869 (line in Coconut source)

                        try:  #874 (line in Coconut source)
                            _coconut_tre_check_0 = _let_through is _coconut_recursive_func_1  #874 (line in Coconut source)
                        except _coconut.NameError:  #874 (line in Coconut source)
                            _coconut_tre_check_0 = False  #874 (line in Coconut source)
                        if _coconut_tre_check_0:  #874 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #874 (line in Coconut source)
                                _Throttled(0, rest, stop),  #875 (line in Coconut source)
                                given - wanted,  #876 (line in Coconut source)
                                (seqM)(done, signalFence(fence, Right(()))))  #877 (line in Coconut source)
                            continue  #874 (line in Coconut source)
                        else:  #874 (line in Coconut source)
                            return _coconut_tail_call_of(_let_through)(  #874 (line in Coconut source)
                                _Throttled(0, rest, stop),  #875 (line in Coconut source)
                                given - wanted,  #876 (line in Coconut source)
                                (seqM)(done, signalFence(fence, Right(()))))  #877 (line in Coconut source)

                    else:  #872 (line in Coconut source)
                        _coconut_match_check_16 = False  #869 (line in Coconut source)

            if not _coconut_match_check_16:  #879 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #879 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("given" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #879 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #879 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("given")  #879 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #879 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, _Throttled):  #879 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_69 if _coconut_type(_coconut_match_temp_69) is _Throttled and _coconut.len(_coconut_match_temp_69) == 3 else _coconut_match_data_fields(_coconut_match_temp_69, _Throttled, '_Throttled', 3)  #879 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_match_temp_70  #879 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_71  #879 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #879 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut_match_temp_72[1]  #879 (line in Coconut source)
                            _coconut_match_set_name_stop = _coconut_match_temp_72[2]  #879 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_73) >= 1):  #879 (line in Coconut source)
                                _coconut_match_temp_74 = _coconut_match_temp_73[0]  #879 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_74) == 2):  #879 (line in Coconut source)
                                    _coconut_match_set_name_wanted = _coconut_match_temp_74[0]  #879 (line in Coconut source)
                                    _coconut_match_set_name_fence = _coconut_match_temp_74[1]  #879 (line in Coconut source)
                                    _coconut_match_temp_75 = _coconut.tuple(_coconut_match_temp_73)[1:]  #879 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_75  #879 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #879 (line in Coconut source)
                                        _coconut_match_check_16 = True  #879 (line in Coconut source)
                if _coconut_match_check_16:  #879 (line in Coconut source)
                    wanted = _coconut_match_set_name_wanted  #879 (line in Coconut source)
                    fence = _coconut_match_set_name_fence  #879 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #879 (line in Coconut source)
                    stop = _coconut_match_set_name_stop  #879 (line in Coconut source)
                    given = _coconut_match_set_name_given  #879 (line in Coconut source)
                    done = _coconut_match_set_name_done  #879 (line in Coconut source)
                    if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #879 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _let_through:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #879 (line in Coconut source)

                    return (_Throttled(0, ((wanted - given, fence), *rest), stop), done)  #880 (line in Coconut source)



            if _coconut_match_check_16 is False:  #865 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _let_through:', _coconut_match_args, _coconut_match_kwargs)  #865 (line in Coconut source)
            return None  #865 (line in Coconut source)

    _coconut_recursive_func_1 = _let_through  #865 (line in Coconut source)



@_coconut_tco  #883 (line in Coconut source)
def newResource(name: str, limit: int) -> Rules[Resource]:  #883 (line in Coconut source)
    """
    newResource :: String -> Int -> Rules Resource
    -- limit of something, such as a program that can only run limit times at
    --  once, or megabytes of memory
    """  #888 (line in Coconut source)
    return _coconut_tail_call_of(rulesIO)(newResourceIO(name, limit))  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newResource)  #883 (line in Coconut source)


@_coconut_tco  #892 (line in Coconut source)
def newThrottle(name: str, limit: int, period: float) -> Rules[Resource]:  #892 (line in Coconut source)
    """
    newThrottle :: String -> Int -> Double -> Rules Resource
    -- something that can only be used limit times every period seconds
    """  #896 (line in Coconut source)
    return _coconut_tail_call_of(rulesIO)(newThrottleIO(name, limit, period))  #897 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newThrottle)  #892 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #900 (line in Coconut source)

@_coconut_tco  #900 (line in Coconut source)
def withResource(resource: Resource, quantity: int, act: Action[_coconut_typevar_A_24]) -> Action[_coconut_typevar_A_24]:  #900 (line in Coconut source)
    """
    withResource :: Resource -> Int -> Action a -> Action a
    -- act, which can't need anything, once there's enough of resource
    """  #904 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(withEnv(lambda env: resource.acquire(env, quantity)), _coconut_partial(maybe, pure(()), _coconut_base_compose(waitFence, (timed, 0, False)))), getEnv.__bind__(  #905 (line in Coconut source)
        lambda env: actionFinally(  #906 (line in Coconut source)
            blockApply(f"Within withResource using {resource}", act),  #907 (line in Coconut source)
            resource.release(env, quantity))))  #908 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResource)  #900 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #913 (line in Coconut source)

def withResources(resources: _coconut.typing.Sequence[(_coconut.typing.Tuple[Resource, int])], act: Action[_coconut_typevar_A_25]) -> Action[_coconut_typevar_A_25]:  #913 (line in Coconut source)
    """
    withResources :: [(Resource, Int)] -> Action a -> Action a
    -- acquires them in an order that can't make two actions wait for each other
    """  #917 (line in Coconut source)
    _coconut_where_needed_0 = collectby(_coconut.operator.itemgetter((0)), resources, value_func=_coconut.operator.itemgetter((1)))  #919 (line in Coconut source)
    _coconut_where_in_order_0 = sorted(_coconut_where_needed_0, key=((lambda _coconut_obj: _coconut_obj.order) if TYPE_CHECKING else _coconut.operator.attrgetter("order")), reverse=True)  #920 (line in Coconut source)


    return reduce(lambda inner, resource: withResource(resource, sum(_coconut_where_needed_0[resource]), inner), _coconut_where_in_order_0, act)  #918 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResources)  #913 (line in Coconut source)


__all__ = [  #923 (line in Coconut source)
    "getShakeOptions",  #924 (line in Coconut source)
    "getProgress",  #925 (line in Coconut source)
    "runAfter",  #926 (line in Coconut source)
    "getVerbosity",  #927 (line in Coconut source)
    "putWhen",  #928 (line in Coconut source)
    "putVerbose",  #929 (line in Coconut source)
    "putInfo",  #930 (line in Coconut source)
    "putWarn",  #931 (line in Coconut source)
    "putError",  #932 (line in Coconut source)
    "withVerbosity",  #933 (line in Coconut source)
    "quietly",  #934 (line in Coconut source)
    "blockApply",  #935 (line in Coconut source)
    "unsafeAllowApply",  #936 (line in Coconut source)
    "traced",  #937 (line in Coconut source)
    "actionBracketEx",  #938 (line in Coconut source)
    "actionBracket",  #939 (line in Coconut source)
    "actionFinally",  #940 (line in Coconut source)
    "actionOnException",  #941 (line in Coconut source)
    "actionCatch",  #942 (line in Coconut source)
    "actionRetry",  #943 (line in Coconut source)
    "Fence",  #944 (line in Coconut source)
    "newFence",  #945 (line in Coconut source)
    "signalFence",  #946 (line in Coconut source)
    "waitFence",  #947 (line in Coconut source)
    "requeue",  #948 (line in Coconut source)
    "reschedule",  #949 (line in Coconut source)
    "unsafeExtraThread",  #950 (line in Coconut source)
    "parallel",  #951 (line in Coconut source)
    "measured",  #952 (line in Coconut source)
    "forP",  #953 (line in Coconut source)
    "par",  #954 (line in Coconut source)
    "batch",  #955 (line in Coconut source)
    "rulesIO",  #956 (line in Coconut source)
    "newCacheIO",  #957 (line in Coconut source)
    "mergeDepends",  #958 (line in Coconut source)
    "newCache",  #959 (line in Coconut source)
    "orderOnlyAction",  #960 (line in Coconut source)
    "needed_by",  #961 (line in Coconut source)
    "lintTrackRead",  #962 (line in Coconut source)
    "lintTrackWrite",  #963 (line in Coconut source)
    "lintTrackAllow",  #964 (line in Coconut source)
    "lintTrackFinished",  #965 (line in Coconut source)
    "lintCurrentDirectory",  #966 (line in Coconut source)
    "producesChecked",  #967 (line in Coconut source)
    "producesUnchecked",  #968 (line in Coconut source)
    "producesCheck",  #969 (line in Coconut source)
    "Resource",  #970 (line in Coconut source)
    "newResourceIO",  #971 (line in Coconut source)
    "newThrottleIO",  #972 (line in Coconut source)
    "newResource",  #973 (line in Coconut source)
    "newThrottle",  #974 (line in Coconut source)
    "withResource",  #975 (line in Coconut source)
    "withResources"]  #976 (line in Coconut source)
