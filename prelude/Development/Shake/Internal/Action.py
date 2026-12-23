#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x98673175

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from prelude.Control.Concurrent import forkIO  #14 (line in Coconut source)
from prelude.Control.Exception import finally_  #15 (line in Coconut source)
from prelude.Control.Exception import mask  #15 (line in Coconut source)
from prelude.Control.Exception import throwIO  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import register  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import release  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runInternalState  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import unprotect  #17 (line in Coconut source)
from prelude.Data.IORef import IORef  #18 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #18 (line in Coconut source)
from prelude.Data.IORef import newIORef  #18 (line in Coconut source)
from prelude.Data.IORef import readIORef  #18 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Env  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Local  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Rules  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Trace  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import _in_order  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getEnv  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getLocal  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import mergeLocals  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import modifyLocal  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import newLocal  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import showKey  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import statusOf  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import timed  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import topKey  #19 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import ShakeException  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Errors import errorStructured  #35 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #36 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import capture  #36 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import catchAction  #36 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import runAction  #36 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import throwAction  #36 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import tryAction  #36 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import withEnv  #36 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import within  #36 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Error  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Info  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Progress  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbosity  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Warn  #46 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolBatch  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolDeprioritize  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolException  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolPriority  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import PoolResume  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import addPool  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import increasePool  #47 (line in Coconut source)
from prelude.Development.Shake.Internal.Pool import keepAlivePool  #47 (line in Coconut source)
from prelude.System.Directory import getCurrentDirectory  #57 (line in Coconut source)
from prelude.System.Time.Extra import sleep  #58 (line in Coconut source)


#: getShakeOptions :: Action ShakeOptions
getShakeOptions: Action[ShakeOptions] = (fmap)(((lambda _coconut_obj: _coconut_obj.shared.opts) if TYPE_CHECKING else _coconut.operator.attrgetter("shared.opts")), getEnv)  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)


#: getProgress :: Action Progress
#: -- how far along the build is
getProgress: Action[Progress] = withEnv(lambda env: env.shared.progress)  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def runAfter(io: IO[T.Any]) -> Action[Unit]:  #70 (line in Coconut source)
    """
    runAfter :: IO () -> Action ()
    -- something to do once the build is finished and its database is closed
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(lambda env: atomicModifyIORef(env.shared.after, lambda after: ((io, *after), ())))  #75 (line in Coconut source)


# Messages:


#: getVerbosity :: Action Verbosity
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runAfter)  #70 (line in Coconut source)


getVerbosity: Action[Verbosity] = (fmap)(((lambda _coconut_obj: _coconut_obj.verbosity) if TYPE_CHECKING else _coconut.operator.attrgetter("verbosity")), getEnv)  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def putWhen(level: Verbosity, msg: str) -> Action[Unit]:  #85 (line in Coconut source)
    return _coconut_tail_call_of(withEnv)(lambda env: env.shared.output(level, msg) if env.verbosity >= level else pure(()))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWhen)  #85 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def putVerbose(msg: str) -> Action[Unit]:  #89 (line in Coconut source)
    """
    putVerbose :: String -> Action ()
    -- a message to show if the verbosity is at least Verbose (and similarly
    --  for the ones below)
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(putWhen)(Verbose(), msg)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putVerbose)  #89 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def putInfo(msg: str) -> Action[Unit]:  #98 (line in Coconut source)
    """
    putInfo :: String -> Action ()
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(putWhen)(Info(), msg)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putInfo)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def putWarn(msg: str) -> Action[Unit]:  #105 (line in Coconut source)
    """
    putWarn :: String -> Action ()
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(putWhen)(Warn(), msg)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWarn)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def putError(msg: str) -> Action[Unit]:  #112 (line in Coconut source)
    """
    putError :: String -> Action ()
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(putWhen)(Error(), msg)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putError)  #112 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #119 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def withVerbosity(level: Verbosity, act: Action[_coconut_typevar_A_0]) -> Action[_coconut_typevar_A_0]:  #119 (line in Coconut source)
    """
    withVerbosity :: Verbosity -> Action a -> Action a
    -- what act needs is built with the verbosity of the options, though
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(within)(_coconut.operator.methodcaller("_replace", verbosity=level), act)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVerbosity)  #119 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def quietly(act: Action[_coconut_typevar_A_1]) -> Action[_coconut_typevar_A_1]:  #127 (line in Coconut source)
    """
    quietly :: Action a -> Action a
    -- only shows errors, and not traced commands
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(withVerbosity)(Error(), act)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quietly)  #127 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def blockApply(reason: str, act: Action[_coconut_typevar_A_2]) -> Action[_coconut_typevar_A_2]:  #135 (line in Coconut source)
    """act, which can't need anything, because of reason."""  #136 (line in Coconut source)
    return _coconut_tail_call_of(within)(_coconut.operator.methodcaller("_replace", blocked=Just(reason)), act)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blockApply)  #135 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #140 (line in Coconut source)
def unsafeAllowApply(act: Action[_coconut_typevar_A_3]) -> Action[_coconut_typevar_A_3]:  #140 (line in Coconut source)
    """
    unsafeAllowApply :: Action a -> Action a
    -- lets act need things even where that's not allowed, such as in
    --  withResource, which can make the build wait forever
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(within)(_coconut.operator.methodcaller("_replace", blocked=nothing), act)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeAllowApply)  #140 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def traced(msg: str, io: IO[_coconut_typevar_A_4]) -> Action[_coconut_typevar_A_4]:  #149 (line in Coconut source)
    """
    traced :: String -> IO a -> Action a
    -- runs io, and says so, with what it's for: this is what's shown of a
    --  build by default. cmd traces its commands itself.
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(getEnv.__bind__)(lambda env: _traced(env, msg, maybe("", showKey, topKey(env)), io))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traced)  #149 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def _traced(env: Env, msg: str, key: str, io: IO[_coconut_typevar_A_5]) -> Action[_coconut_typevar_A_5]:  #158 (line in Coconut source)
    _coconut_where_opts_0 = env.shared.opts  #166 (line in Coconut source)


    if TYPE_CHECKING:  #169 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(modifyLocal(lambda local: local._replace(traces=(*local.traces, Trace(msg, start, end)))).__fmap__(lambda _: x)) for [x, start, end] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #169 (line in Coconut source)
    else:  #169 (line in Coconut source)
        @_coconut_tco  #169 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #169 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)
            _coconut_match_check_0 = False  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #169 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #169 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #169 (line in Coconut source)
                x = _coconut_sentinel  #169 (line in Coconut source)
                start = _coconut_sentinel  #169 (line in Coconut source)
                end = _coconut_sentinel  #169 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
            if _coconut_match_args_len == 1:  #169 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #169 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 3):  #169 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #169 (line in Coconut source)
                    _coconut_match_set_name_start = _coconut_match_temp_0[1]  #169 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_0[2]  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_0 = True  #169 (line in Coconut source)
            if _coconut_match_check_0:  #169 (line in Coconut source)
                x = _coconut_match_set_name_x  #169 (line in Coconut source)
                start = _coconut_match_set_name_start  #169 (line in Coconut source)
                end = _coconut_match_set_name_end  #169 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #169 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \')).__bind__(def ((x, start, end)) => modifyLocal(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #169 (line in Coconut source)
            if _coconut_match_check_0 is False:  #169 (line in Coconut source)
                raise _coconut_FunctionMatchError(')).__bind__(def ((x, start, end)) => modifyLocal(', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)
            return _coconut_tail_call_of(modifyLocal(lambda local: local._replace(traces=(*local.traces, Trace(msg, start, end)))).__fmap__)(lambda _: x)  #169 (line in Coconut source)

    return _coconut_tail_call_of(putInfo(f"# {msg} (for {key})").__bind__(lambda _: withEnv(  #159 (line in Coconut source)
        lambda _: _timed_io(env.shared.time, (finally_)(_coconut_where_opts_0.shakeTrace(key, msg, True).__bind__(lambda _: io), _coconut_where_opts_0.shakeTrace(  #160 (line in Coconut source)
            key, msg, False))))).  #161 (line in Coconut source)
        __bind__)(((lambda _coconut_lambda_arg_0: ([(modifyLocal(  #163 (line in Coconut source)
        lambda local: local._replace(traces=(*local.traces, Trace(msg, start, end)))  #164 (line in Coconut source)
        ).__fmap__(lambda _: x)) for  #165 (line in Coconut source)
        [x, start, end] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #163 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_traced)  #158 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def _timed_io(time: _coconut.typing.Callable[[], float], io: IO[_coconut_typevar_A_6]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_6, float, float])]:  #169 (line in Coconut source)
    return _coconut_tail_call_of(IO(time).__bind__)(lambda start: io.__fmap__(lambda x: (x, start, time())))  #170 (line in Coconut source)


# Exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed_io)  #169 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def actionBracketEx(on_success: bool, alloc: IO[_coconut_typevar_A_7], free: _coconut.typing.Callable[[_coconut_typevar_A_7], IO[T.Any]], act: _coconut.typing.Callable[[_coconut_typevar_A_7], Action[_coconut_typevar_B_0]]) -> Action[_coconut_typevar_B_0]:  #176 (line in Coconut source)
# (if the whole build stops, free is run at its end)
    @_coconut_tco  #178 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #178 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
        _coconut_match_check_1 = False  #178 (line in Coconut source)
        if TYPE_CHECKING:  #178 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #178 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #178 (line in Coconut source)
            x = _coconut_sentinel  #178 (line in Coconut source)
            key = _coconut_sentinel  #178 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
        if _coconut_match_args_len == 1:  #178 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #178 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #178 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #178 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_1[1]  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_1 = True  #178 (line in Coconut source)
        if _coconut_match_check_1:  #178 (line in Coconut source)
            x = _coconut_match_set_name_x  #178 (line in Coconut source)
            key = _coconut_match_set_name_key  #178 (line in Coconut source)
        if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #178 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'))) `bind` (def ((x, key)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
        if _coconut_match_check_1 is False:  #178 (line in Coconut source)
            raise _coconut_FunctionMatchError('))) `bind` (def ((x, key)) => (', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
        return _coconut_tail_call_of((bind))(catchAction(act(x), lambda exc: (seqM)(withEnv(const(release(key))), throwAction(exc))),  #181 (line in Coconut source)
            (lambda y: (fmap)(const(y), withEnv(const(release(key) if on_success else unprotect(key))))))  #182 (line in Coconut source)

    return _coconut_tail_call_of((bind))(withEnv(lambda env: mask(lambda _: (bind)(alloc,  #178 (line in Coconut source)
        (lambda x: (fmap)(lambda key: (x, key), runInternalState(register(free(x)), env.shared.cleanup)))))), (_coconut_lambda_1))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionBracketEx)  #176 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #186 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def actionBracket(alloc: IO[_coconut_typevar_A_8], free: _coconut.typing.Callable[[_coconut_typevar_A_8], IO[T.Any]], act: _coconut.typing.Callable[[_coconut_typevar_A_8], Action[_coconut_typevar_B_1]]) -> Action[_coconut_typevar_B_1]:  #186 (line in Coconut source)
    """
    actionBracket :: IO a -> (a -> IO b) -> (a -> Action c) -> Action c
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(actionBracketEx)(True, alloc, free, act)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionBracket)  #186 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def actionFinally(act: Action[_coconut_typevar_A_9], io: IO[T.Any]) -> Action[_coconut_typevar_A_9]:  #193 (line in Coconut source)
    """
    actionFinally :: Action a -> IO b -> Action a
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(actionBracket)(pure(()), const(io), const(act))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionFinally)  #193 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def actionOnException(act: Action[_coconut_typevar_A_10], io: IO[T.Any]) -> Action[_coconut_typevar_A_10]:  #200 (line in Coconut source)
    """
    actionOnException :: Action a -> IO b -> Action a
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(actionBracketEx)(False, pure(()), const(io), const(act))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionOnException)  #200 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def actionCatch(  #207 (line in Coconut source)
    act: Action[_coconut_typevar_A_11], handler: _coconut.typing.Callable[[T.Any], Action[_coconut_typevar_A_11]], exc_type: type[BaseException]=Exception  #208 (line in Coconut source)
    ) -> Action[_coconut_typevar_A_11]:  #209 (line in Coconut source)
    """
    actionCatch :: Exception e => Action a -> (e -> Action a) -> Action a
    -- catches exceptions of act itself, but not of what it needs, whose
    --  rules have failed for good
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(catchAction)(act, lambda exc: (  #215 (line in Coconut source)
        handler(exc) if (isinstance)(exc, exc_type) and not (isinstance)(exc, ShakeException) else throwAction(exc)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionCatch)  #207 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def actionRetry(n: int, act: Action[_coconut_typevar_A_12]) -> Action[_coconut_typevar_A_12]:  #220 (line in Coconut source)
        """
    actionRetry :: Int -> Action a -> Action a
    -- up to n tries
    """  #220 (line in Coconut source)

        if n <= 0:  #226 (line in Coconut source)
            return throwAction(userError(f"actionRetry first argument must be positive, got {n}"))  #226 (line in Coconut source)
        if n == 1:  #227 (line in Coconut source)
            return act  #227 (line in Coconut source)
        return catchAction(act, lambda _: actionRetry(n - 1, act))  #228 (line in Coconut source)


# Waiting:


else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('0 n, act', {"n": 'int'})  #224 (line in Coconut source)
    def actionRetry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)
        """
    actionRetry :: Int -> Action a -> Action a
    -- up to n tries
    """  #220 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #220 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #220 (line in Coconut source)
        if not _coconut_match_check_2:  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_2 = True  #226 (line in Coconut source)
            if _coconut_match_check_2:  #226 (line in Coconut source)
                n = _coconut_match_set_name_n  #226 (line in Coconut source)
                if n <= 0:  #226 (line in Coconut source)

                    return _coconut_tail_call_of(throwAction)(userError(f"actionRetry first argument must be positive, got {n}"))  #226 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_2 = False  #226 (line in Coconut source)

        if not _coconut_match_check_2:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("act" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #227 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("act")  #227 (line in Coconut source)
                    _coconut_match_set_name_act = _coconut_match_temp_2  #227 (line in Coconut source)
                    if not _coconut_match_kwargs:  #227 (line in Coconut source)
                        _coconut_match_check_2 = True  #227 (line in Coconut source)
            if _coconut_match_check_2:  #227 (line in Coconut source)
                act = _coconut_match_set_name_act  #227 (line in Coconut source)

                return act  #227 (line in Coconut source)

        if not _coconut_match_check_2:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("act" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #228 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("act")  #228 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_3  #228 (line in Coconut source)
                _coconut_match_set_name_act = _coconut_match_temp_4  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_2 = True  #228 (line in Coconut source)
            if _coconut_match_check_2:  #228 (line in Coconut source)
                n = _coconut_match_set_name_n  #228 (line in Coconut source)
                act = _coconut_match_set_name_act  #228 (line in Coconut source)

                return _coconut_tail_call_of(catchAction)(act, lambda _: actionRetry(n - 1, act))  #228 (line in Coconut source)






        if _coconut_match_check_2 is False:  #220 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def actionRetry[A]:', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #234 (line in Coconut source)
if TYPE_CHECKING:  #234 (line in Coconut source)
    class _coconut_data_fields_Fence(_coconut.typing.Tuple['IORef[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_13]):  #234 (line in Coconut source)
        __match_args__ = ('state',)  #234 (line in Coconut source)
        def __new__(cls, state: 'IORef[T.Any]') -> 'Fence[_coconut.typing.Any]':  #234 (line in Coconut source)
            raise _coconut.NotImplementedError()  #234 (line in Coconut source)
        @_coconut.property  #234 (line in Coconut source)
        def state(self) -> 'IORef[T.Any]':  #234 (line in Coconut source)
            raise _coconut.NotImplementedError()  #234 (line in Coconut source)
else:  #234 (line in Coconut source)
    class _coconut_data_fields_Fence(_coconut.typing.NamedTuple("Fence", [("state", 'IORef[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_13]):  #234 (line in Coconut source)
        __slots__ = ()  #234 (line in Coconut source)
class Fence(_coconut_data_fields_Fence[_coconut_typevar_A_13], _coconut.typing.Generic[_coconut_typevar_A_13]):  #234 (line in Coconut source)
    """Something to wait for: what has to go on once there's a result, or the result."""  #235 (line in Coconut source)


    __slots__ = ()  #234 (line in Coconut source)
    _coconut_is_data = True  #234 (line in Coconut source)
    __match_args__ = ('state',)  #234 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #234 (line in Coconut source)
    def __eq__(self, other):  #234 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #234 (line in Coconut source)
    def __hash__(self):  #234 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #234 (line in Coconut source)
    if not TYPE_CHECKING:  #234 (line in Coconut source)
        state: IORef[T.Any]  #234 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #234 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #234 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #234 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #234 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #234 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state,) = _coconut.data_field_getters(1)  #234 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #234 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state',))  #234 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def newFence() -> IO[Fence[_coconut_typevar_A_14]]:  #238 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Fence, newIORef(((), nothing)))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFence)  #238 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def signalFence(fence: Fence[T.Any], result: Either[BaseException, T.Any]) -> IO[Unit]:  #241 (line in Coconut source)
    if TYPE_CHECKING:  #242 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((((), Just(result)), waiting)) for [waiting, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #242 (line in Coconut source)
    else:  #242 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #242 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)
            _coconut_match_check_3 = False  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #242 (line in Coconut source)
                waiting = _coconut_sentinel  #242 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
            if _coconut_match_args_len == 1:  #242 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #242 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #242 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_5[0]  #242 (line in Coconut source)
                    if not _coconut_match_kwargs:  #242 (line in Coconut source)
                        _coconut_match_check_3 = True  #242 (line in Coconut source)
            if _coconut_match_check_3:  #242 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #242 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #242 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'atomicModifyIORef(fence.state, (def ((waiting, _)) => (((), Just(result)), waiting))) `bind` mapM_$(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #242 (line in Coconut source)
            if _coconut_match_check_3 is False:  #242 (line in Coconut source)
                raise _coconut_FunctionMatchError('atomicModifyIORef(fence.state, (def ((waiting, _)) => (((), Just(result)), waiting))) `bind` mapM_$(', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)
            return (((), Just(result)), waiting)  #242 (line in Coconut source)

    return _coconut_tail_call_of((bind))(atomicModifyIORef(fence.state, (((lambda _coconut_lambda_arg_0: ([((((), Just(result)), waiting)) for [waiting, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))), _coconut_lambda_partial(mapM_,  #242 (line in Coconut source)
        lambda go_on: go_on(result)))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signalFence)  #241 (line in Coconut source)


def _requeue(  #247 (line in Coconut source)
    env: Env, resume: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]) -> (  #248 (line in Coconut source)
    _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]):  #249 (line in Coconut source)
    return lambda result: addPool(PoolResume if result else PoolException, env.shared.pool, resume(result))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_requeue)  #247 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def waitFence(fence: Fence[_coconut_typevar_A_15]) -> Action[_coconut_typevar_A_15]:  #253 (line in Coconut source)
    """The fence's result, for which nothing else has to wait."""  #254 (line in Coconut source)
    return _coconut_tail_call_of(capture)(lambda env, resume: (bind)(atomicModifyIORef(fence.state, _coconut_partial(_joining, _requeue(env, resume))), ident))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitFence)  #253 (line in Coconut source)


if TYPE_CHECKING:  #258 (line in Coconut source)
    def _joining(go_on: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]], state: T.Any) -> (_coconut.typing.Tuple[T.Any, IO[Unit]]):  #258 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.abc.Sequence) and not _coconut.isinstance(state, (_coconut.str, _coconut.bytes)) and _coconut.len(state) == 2 and _coconut.bool():  #260 (line in Coconut source)
            _coconut_case_item_0 = state[1]  # pyright: ignore[reportGeneralTypeIssues]  #260 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #260 (line in Coconut source)
            result = _coconut.fields_of(Just)(_coconut_case_item_0)[0]  #260 (line in Coconut source)
            _coconut_case_state_0 = state  #260 (line in Coconut source)
            return (_coconut_case_state_0, go_on(result))  #260 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.abc.Sequence) and not _coconut.isinstance(state, (_coconut.str, _coconut.bytes)) and _coconut.len(state) == 2:  #261 (line in Coconut source)
            none = _coconut_sentinel  #261 (line in Coconut source)
            waiting = state[0]  # pyright: ignore[reportGeneralTypeIssues]  #261 (line in Coconut source)
            return (((*waiting, go_on), none), pure(()))  #261 (line in Coconut source)


        raise _coconut.NotImplementedError  #258 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(go_on: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]], state: T.Any) -> None:  #258 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.tuple) and _coconut.len(state) == 2:  #258 (line in Coconut source)
            pass  #258 (line in Coconut source)
        else:  #258 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(state, state if not _coconut.isinstance(state, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #258 (line in Coconut source)

else:  #258 (line in Coconut source)
    @_coconut_match_params('0 go_on, state', {"go_on": '_coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]', "state": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, IO[Unit]])'})  #258 (line in Coconut source)
    def _joining(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #258 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #258 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #258 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #258 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #258 (line in Coconut source)
        if not _coconut_match_check_4:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("go_on" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("go_on")  #260 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #260 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #260 (line in Coconut source)
                    _coconut_match_set_name_go_on = _coconut_match_temp_6  #260 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_7  #260 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7[1]  #260 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Just):  #260 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #260 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_9[0]  #260 (line in Coconut source)
                            if not _coconut_match_kwargs:  #260 (line in Coconut source)
                                _coconut_match_check_4 = True  #260 (line in Coconut source)
            if _coconut_match_check_4:  #260 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #260 (line in Coconut source)
                state = _coconut_match_set_name_state  #260 (line in Coconut source)
                result = _coconut_match_set_name_result  #260 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #260 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _joining:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #260 (line in Coconut source)

                return (state, go_on(result))  #260 (line in Coconut source)

        if not _coconut_match_check_4:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("go_on" not in _coconut_match_kwargs):  #261 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_match_args[0]  #261 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #261 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #261 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_10[0]  #261 (line in Coconut source)
                    _coconut_match_set_name_none = _coconut_match_temp_10[1]  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  #261 (line in Coconut source)
                        _coconut_match_check_4 = True  #261 (line in Coconut source)
            if _coconut_match_check_4:  #261 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #261 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #261 (line in Coconut source)
                none = _coconut_match_set_name_none  #261 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #261 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _joining:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #261 (line in Coconut source)

                return (((*waiting, go_on), none), pure(()))  #261 (line in Coconut source)



        if _coconut_match_check_4 is False:  #258 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joining:', _coconut_match_args, _coconut_match_kwargs)  #258 (line in Coconut source)




@_coconut_tco  #264 (line in Coconut source)
def requeue(priority: PoolPriority) -> Action[Unit]:  #264 (line in Coconut source)
    """Lets other jobs on the pool go first, if they're more urgent."""  #265 (line in Coconut source)
    return _coconut_tail_call_of(timed)(capture(lambda env, resume: addPool(priority, env.shared.pool, resume(Right(())))))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requeue)  #264 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def reschedule(priority: float) -> Action[Unit]:  #269 (line in Coconut source)
    """
    reschedule :: Double -> Action ()
    -- lets everything else go first, except for what's rescheduled with a
    --  lower priority. For an action that takes long, but that nothing else
    --  waits for.
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(requeue)(PoolDeprioritize(-priority))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reschedule)  #269 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def unsafeExtraThread(act: Action[_coconut_typevar_A_16]) -> Action[_coconut_typevar_A_16]:  #279 (line in Coconut source)
    """
    unsafeExtraThread :: Action a -> Action a
    -- runs act, which doesn't count towards shakeThreads, for something that
    --  mostly waits
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withEnv(lambda env: increasePool(env.shared.pool)), (lambda stop: ((bind)(  #285 (line in Coconut source)
        tryAction(blockApply("Within unsafeExtraThread", act)),  #286 (line in Coconut source)
        (lambda result: (seqM)((seqM)(withEnv(const(stop)), requeue(PoolResume)), either(throwAction, pure, result)))))))  #287 (line in Coconut source)


# Running many actions at once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeExtraThread)  #279 (line in Coconut source)


class _Parts(_coconut.typing.NamedTuple("_Parts", [("left", 'int'), ("results", 'T.Any'), ("failed", 'bool')])):  #294 (line in Coconut source)
    """How many haven't finished, and what the others gave."""  #295 (line in Coconut source)


    __slots__ = ()  #294 (line in Coconut source)
    _coconut_is_data = True  #294 (line in Coconut source)
    __match_args__ = ('left', 'results', 'failed')  #294 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #294 (line in Coconut source)
    def __eq__(self, other):  #294 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #294 (line in Coconut source)
    def __hash__(self):  #294 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #294 (line in Coconut source)
    if not TYPE_CHECKING:  #294 (line in Coconut source)
        left: int  #294 (line in Coconut source)
        results: T.Any  #294 (line in Coconut source)
        failed: bool  #294 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #294 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #294 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #294 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #294 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #294 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, results, failed,) = _coconut.data_field_getters(3)  #294 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #294 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'results', 'failed'))  #294 (line in Coconut source)

_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def parallel(acts: _coconut.typing.Iterable[Action[_coconut_typevar_A_17]]) -> Action[T.List[_coconut_typevar_A_17]]:  #298 (line in Coconut source)
    """
    parallel :: [Action a] -> Action [a]
    -- runs actions at the same time, if there are enough threads. Needing many
    --  things at once with need or apply is better where it's possible.
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(_parallel)(list(acts))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #298 (line in Coconut source)


if TYPE_CHECKING:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def _parallel(acts: T.List[Action[T.Any]]) -> Action[T.List[T.Any]]:  #307 (line in Coconut source)

        if _coconut.isinstance(acts, _coconut.abc.Sequence) and _coconut.len(acts) == 0:  #309 (line in Coconut source)
            return pure([])  #309 (line in Coconut source)
        if _coconut.isinstance(acts, _coconut.abc.Sequence) and _coconut.len(acts) == 1:  #310 (line in Coconut source)
            _coconut_case_act_0 = acts[0]  # pyright: ignore[reportGeneralTypeIssues]  #310 (line in Coconut source)
            return (fmap)(lambda x: [x,], _coconut_case_act_0)  #310 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                env = parts = resume = _coconut.typing.cast(_coconut.typing.Any, None)  #312 (line in Coconut source)
            else:  #311 (line in Coconut source)
                try: env = _coconut_lambda_locals_0['env'] if 'env' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #311 (line in Coconut source)
                except _coconut.NameError: pass  #311 (line in Coconut source)
                try: parts = _coconut_lambda_locals_0['parts'] if 'parts' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #311 (line in Coconut source)
                except _coconut.NameError: pass  #311 (line in Coconut source)
                try: resume = _coconut_lambda_locals_0['resume'] if 'resume' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #311 (line in Coconut source)
                except _coconut.NameError: pass  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #312 (line in Coconut source)
            else:  #311 (line in Coconut source)
                @_coconut_tco  #311 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #311 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
                    _coconut_match_check_5 = False  #311 (line in Coconut source)
                    if TYPE_CHECKING:  #311 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #311 (line in Coconut source)
                        _coconut_match_set_name_act = _coconut_sentinel  #311 (line in Coconut source)
                        i = _coconut_sentinel  #311 (line in Coconut source)
                        act = _coconut_sentinel  #311 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #312 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[0]  #311 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #311 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_11[0]  #311 (line in Coconut source)
                            _coconut_match_set_name_act = _coconut_match_temp_11[1]  #311 (line in Coconut source)
                            if not _coconut_match_kwargs:  #311 (line in Coconut source)
                                _coconut_match_check_5 = True  #311 (line in Coconut source)
                    if _coconut_match_check_5:  #311 (line in Coconut source)
                        i = _coconut_match_set_name_i  #311 (line in Coconut source)
                        act = _coconut_match_set_name_act  #311 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #311 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'parts => mapM_((def ((i, act)) => _start_part(env, parts, i, act, _requeue(env, resume))), enumerate(acts))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #311 (line in Coconut source)
                    if _coconut_match_check_5 is False:  #311 (line in Coconut source)
                        raise _coconut_FunctionMatchError('parts => mapM_((def ((i, act)) => _start_part(env, parts, i, act, _requeue(env, resume))), enumerate(acts))', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
                    return _coconut_tail_call_of(_start_part)(env, parts, i, act, _requeue(env, resume))  #312 (line in Coconut source)

            return _coconut_lambda_3  #311 (line in Coconut source)
        return (bind)(timed(capture(lambda env, resume: (bind)(newIORef(_Parts(len(acts), frozendict(), False)),  #311 (line in Coconut source)
            (lambda parts: mapM_((((lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: env, lambda: parts, lambda: resume, ))))), enumerate(acts)))))),  #312 (line in Coconut source)
            (lambda results:  #313 (line in Coconut source)
            ((seqM)(  #315 (line in Coconut source)
            modifyLocal(lambda root: mergeLocals(root, [results[i][1] for i in range(len(acts))])),  #314 (line in Coconut source)
            pure([results[i][0] for i in range(len(acts))])))))  #315 (line in Coconut source)


else:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    @_coconut_match_params('0 acts', {"acts": 'T.List[Action[T.Any]]', "return": 'Action[T.List[T.Any]]'})  #308 (line in Coconut source)
    def _parallel(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
        if not _coconut_match_check_6:  #309 (line in Coconut source)
            if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #309 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 0):  #309 (line in Coconut source)
                    if not _coconut_match_kwargs:  #309 (line in Coconut source)
                        _coconut_match_check_6 = True  #309 (line in Coconut source)
            if _coconut_match_check_6:  #309 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #309 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parallel:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #309 (line in Coconut source)

                return _coconut_tail_call_of(pure)([])  #309 (line in Coconut source)

        if not _coconut_match_check_6:  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #310 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 1):  #310 (line in Coconut source)
                    _coconut_match_set_name_act = _coconut_match_temp_13[0]  #310 (line in Coconut source)
                    if not _coconut_match_kwargs:  #310 (line in Coconut source)
                        _coconut_match_check_6 = True  #310 (line in Coconut source)
            if _coconut_match_check_6:  #310 (line in Coconut source)
                act = _coconut_match_set_name_act  #310 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #310 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parallel:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #310 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda x: [x,], act)  #310 (line in Coconut source)

        if not _coconut_match_check_6:  #311 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("acts" in _coconut_match_kwargs)):  #311 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acts")  #311 (line in Coconut source)
                _coconut_match_set_name_acts = _coconut_match_temp_14  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_6 = True  #311 (line in Coconut source)
            if _coconut_match_check_6:  #311 (line in Coconut source)
                acts = _coconut_match_set_name_acts  #311 (line in Coconut source)

                def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #317 (line in Coconut source)
                    if TYPE_CHECKING:  #317 (line in Coconut source)
                        env = parts = resume = _coconut.typing.cast(_coconut.typing.Any, None)  #317 (line in Coconut source)
                    else:  #317 (line in Coconut source)
                        try: env = _coconut_lambda_locals_0['env'] if 'env' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #317 (line in Coconut source)
                        except _coconut.NameError: pass  #317 (line in Coconut source)
                        try: parts = _coconut_lambda_locals_0['parts'] if 'parts' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #317 (line in Coconut source)
                        except _coconut.NameError: pass  #317 (line in Coconut source)
                        try: resume = _coconut_lambda_locals_0['resume'] if 'resume' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #317 (line in Coconut source)
                        except _coconut.NameError: pass  #317 (line in Coconut source)
                    if TYPE_CHECKING:  #317 (line in Coconut source)
                        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #317 (line in Coconut source)
                    else:  #317 (line in Coconut source)
                        @_coconut_tco  #317 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #317 (line in Coconut source)
                        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #317 (line in Coconut source)
                            _coconut_match_check_5 = False  #317 (line in Coconut source)
                            if TYPE_CHECKING:  #317 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_sentinel  #317 (line in Coconut source)
                                _coconut_match_set_name_act = _coconut_sentinel  #317 (line in Coconut source)
                                i = _coconut_sentinel  #317 (line in Coconut source)
                                act = _coconut_sentinel  #317 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #317 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_args[0]  #317 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #317 (line in Coconut source)
                                    _coconut_match_set_name_i = _coconut_match_temp_11[0]  #317 (line in Coconut source)
                                    _coconut_match_set_name_act = _coconut_match_temp_11[1]  #317 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #317 (line in Coconut source)
                                        _coconut_match_check_5 = True  #317 (line in Coconut source)
                            if _coconut_match_check_5:  #317 (line in Coconut source)
                                i = _coconut_match_set_name_i  #317 (line in Coconut source)
                                act = _coconut_match_set_name_act  #317 (line in Coconut source)
                            if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #317 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'parts => mapM_((def ((i, act)) => _start_part(env, parts, i, act, _requeue(env, resume))), enumerate(acts))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #317 (line in Coconut source)
                            if _coconut_match_check_5 is False:  #317 (line in Coconut source)
                                raise _coconut_FunctionMatchError('parts => mapM_((def ((i, act)) => _start_part(env, parts, i, act, _requeue(env, resume))), enumerate(acts))', _coconut_match_args, _coconut_match_kwargs)  #317 (line in Coconut source)
                            return _coconut_tail_call_of(_start_part)(env, parts, i, act, _requeue(env, resume))  #317 (line in Coconut source)

                    return _coconut_lambda_3  #317 (line in Coconut source)
                return _coconut_tail_call_of((bind))(  #313 (line in Coconut source)
                    timed(capture(lambda env, resume: (bind)(newIORef(_Parts(len(acts), frozendict(), False)),  #311 (line in Coconut source)
                    (lambda parts: mapM_((((lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: env, lambda: parts, lambda: resume, ))))), enumerate(acts)))))),  #312 (line in Coconut source)
                    (lambda results:  #313 (line in Coconut source)
                    ((seqM)(  #315 (line in Coconut source)
                    modifyLocal(lambda root: mergeLocals(root, [results[i][1] for i in range(len(acts))])),  #314 (line in Coconut source)
                    pure([results[i][0] for i in range(len(acts))])))))  #315 (line in Coconut source)



        if _coconut_match_check_6 is False:  #307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parallel:', _coconut_match_args, _coconut_match_kwargs)  #307 (line in Coconut source)




@_coconut_tco  #319 (line in Coconut source)
def _start_part(  #319 (line in Coconut source)
    env: Env, parts: IORef[_Parts], i: int, act: Action[T.Any], done: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]  #320 (line in Coconut source)
    ) -> IO[Unit]:  #321 (line in Coconut source)
    return _coconut_tail_call_of(addPool)(PoolResume, env.shared.pool, (bind)(readIORef(parts),  #322 (line in Coconut source)
        (lambda state: pure(()) if state.failed  #323 (line in Coconut source)
        else runAction(newLocal(env), measured(act), lambda result:  #324 (line in Coconut source)
            ((bind)(atomicModifyIORef(parts, _coconut_partial(_part_done, i, result, done)), ident))))))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_part)  #319 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #330 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def measured(act: Action[_coconut_typevar_A_18]) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_18, Local])]:  #330 (line in Coconut source)
    """
    act's result, and what it did, with a negative discount for its own time:
    something else that waited for it, which discounted all of that, adds this.
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withEnv(lambda env: IO(env.shared.time)),  #335 (line in Coconut source)
        (lambda start: (bind)(act, (lambda x: (bind)(getEnv, (lambda env: getLocal(  #336 (line in Coconut source)
            lambda local: (x, local._replace(discount=local.discount - (env.shared.time() - start))))))))))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measured)  #330 (line in Coconut source)


if TYPE_CHECKING:  #342 (line in Coconut source)
    def _part_done(i: int, result: Either[BaseException, T.Any], done: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]], parts: _Parts) -> (_coconut.typing.Tuple[_Parts, IO[Unit]]):  #342 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
        if _coconut.isinstance(parts, _Parts) and _coconut.isinstance(parts.failed, _coconut.bool) and parts.failed is True:  #346 (line in Coconut source)
            _coconut_case_parts_0 = parts  #346 (line in Coconut source)
            return (_coconut_case_parts_0, pure(()))  #346 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #347 (line in Coconut source)
            failure = result  #347 (line in Coconut source)
            return (parts._replace(failed=True), done(failure))  #347 (line in Coconut source)
        _coconut_case_item_1 = result  #348 (line in Coconut source)
        if _coconut.isinstance(parts, _Parts) and _coconut.bool():  #348 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #348 (line in Coconut source)
            x = _coconut.fields_of(Right)(_coconut_case_item_1)[0]  #348 (line in Coconut source)
            left = parts.left  #348 (line in Coconut source)
            results = parts.results  #348 (line in Coconut source)
            _coconut_where_now_0 = results | {i: x}  #350 (line in Coconut source)


            return (_Parts(left - 1, _coconut_where_now_0, False), done(Right(_coconut_where_now_0)) if left == 1 else pure(()))  #349 (line in Coconut source)

        raise _coconut.NotImplementedError  #342 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(i: int, result: Either[BaseException, T.Any], done: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]], parts: _Parts) -> None:  #342 (line in Coconut source)
        if _coconut.isinstance(parts, _Parts):  #342 (line in Coconut source)
            _coconut_exhaustiveness_field_0 = parts[2]  #342 (line in Coconut source)
            if _coconut_exhaustiveness_field_0 is True:  #342 (line in Coconut source)
                pass  #342 (line in Coconut source)
            else:  #342 (line in Coconut source)
                _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #342 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #342 (line in Coconut source)
                    pass  #342 (line in Coconut source)
                else:  #342 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #342 (line in Coconut source)
        else:  #342 (line in Coconut source)
            _coconut.match_unhandled(parts)  #342 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #342 (line in Coconut source)
                pass  #342 (line in Coconut source)
            else:  #342 (line in Coconut source)
                _coconut.match_must_be_total(result)  #342 (line in Coconut source)

else:  #342 (line in Coconut source)
    @_coconut_match_params('2 i, result, done, parts', {"i": 'int', "result": 'Either[BaseException, T.Any]', "done": '_coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]', "parts": '_Parts', "return": '(_coconut.typing.Tuple[_Parts, IO[Unit]])'})  #342 (line in Coconut source)
    def _part_done(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #342 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #342 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #342 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #342 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #342 (line in Coconut source)
        if not _coconut_match_check_7:  #346 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #346 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("parts" in _coconut_match_kwargs)):  #346 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("parts")  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _Parts):  #346 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_15  #346 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Parts and _coconut.len(_coconut_match_temp_15) == 3 else _coconut_match_data_fields(_coconut_match_temp_15, _Parts, '_Parts', 3)  #346 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[2] is True):  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_7 = True  #346 (line in Coconut source)
            if _coconut_match_check_7:  #346 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #346 (line in Coconut source)

                return (parts, pure(()))  #346 (line in Coconut source)

        if not _coconut_match_check_7:  #347 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #347 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("failure" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("parts" in _coconut_match_kwargs)):  #347 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("failure")  #347 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #347 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("parts")  #347 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Left):  #347 (line in Coconut source)
                    _coconut_match_set_name_failure = _coconut_match_temp_17  #347 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_18  #347 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_19  #347 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #347 (line in Coconut source)
                        if not _coconut_match_kwargs:  #347 (line in Coconut source)
                            _coconut_match_check_7 = True  #347 (line in Coconut source)
            if _coconut_match_check_7:  #347 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #347 (line in Coconut source)
                done = _coconut_match_set_name_done  #347 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #347 (line in Coconut source)

                return (parts._replace(failed=True), done(failure))  #347 (line in Coconut source)

        if not _coconut_match_check_7:  #348 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #348 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("i" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #348 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[0]  #348 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #348 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[2]  #348 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3]  #348 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_21, Right)) and (_coconut.isinstance(_coconut_match_temp_22, _Parts)):  #348 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Right, 'Right', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Parts and _coconut.len(_coconut_match_temp_22) == 3 else _coconut_match_data_fields(_coconut_match_temp_22, _Parts, '_Parts', 3)  #348 (line in Coconut source)
                    if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #348 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #348 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_24[0]  #348 (line in Coconut source)
                        _coconut_match_set_name_results = _coconut_match_temp_24[1]  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_7 = True  #348 (line in Coconut source)
            if _coconut_match_check_7:  #348 (line in Coconut source)
                i = _coconut_match_set_name_i  #348 (line in Coconut source)
                x = _coconut_match_set_name_x  #348 (line in Coconut source)
                done = _coconut_match_set_name_done  #348 (line in Coconut source)
                left = _coconut_match_set_name_left  #348 (line in Coconut source)
                results = _coconut_match_set_name_results  #348 (line in Coconut source)

                _coconut_where_now_0 = results | {i: x}  #350 (line in Coconut source)


                return (_Parts(left - 1, _coconut_where_now_0, False), done(Right(_coconut_where_now_0)) if left == 1 else pure(()))  #349 (line in Coconut source)


        if _coconut_match_check_7 is False:  #342 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _part_done:', _coconut_match_args, _coconut_match_kwargs)  #342 (line in Coconut source)




_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #349 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #349 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def forP(xs: _coconut.typing.Iterable[_coconut_typevar_A_19], func: _coconut.typing.Callable[[_coconut_typevar_A_19], Action[_coconut_typevar_B_2]]) -> Action[T.List[_coconut_typevar_B_2]]:  #353 (line in Coconut source)
    """
    forP :: [a] -> (a -> Action b) -> Action [b]
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(parallel)(map(func, xs))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forP)  #353 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #360 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def par(left: Action[_coconut_typevar_A_20], right: Action[_coconut_typevar_B_3]) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_B_3])]:  #360 (line in Coconut source)
    """
    par :: Action a -> Action b -> Action (a, b)
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tuple, parallel(T.cast(T.List[Action[T.Any]], [left, right])))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(par)  #360 (line in Coconut source)


class _Batched(_coconut.typing.NamedTuple("_Batched", [("item", 'T.Any'), ("env", 'Env'), ("fence", 'Fence[T.Any]')])):  #367 (line in Coconut source)
    """Something in a batch that hasn't started."""  #368 (line in Coconut source)


    __slots__ = ()  #367 (line in Coconut source)
    _coconut_is_data = True  #367 (line in Coconut source)
    __match_args__ = ('item', 'env', 'fence')  #367 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #367 (line in Coconut source)
    def __eq__(self, other):  #367 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #367 (line in Coconut source)
    def __hash__(self):  #367 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #367 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        item: T.Any  #367 (line in Coconut source)
        env: Env  #367 (line in Coconut source)
        fence: Fence[T.Any]  #367 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #367 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #367 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #367 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #367 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #367 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (item, env, fence,) = _coconut.data_field_getters(3)  #367 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #367 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('item', 'env', 'fence'))  #367 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #371 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def batch(  #371 (line in Coconut source)
    most: int,  #372 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_21], Action[T.Any]]], Rules[T.Any]],  #373 (line in Coconut source)
    one: _coconut.typing.Callable[[_coconut_typevar_A_21], Action[_coconut_typevar_B_4]],  #374 (line in Coconut source)
    many: _coconut.typing.Callable[[T.List[_coconut_typevar_B_4]], Action[T.Any]],  #375 (line in Coconut source)
    ) -> Rules[Unit]:  #376 (line in Coconut source)
    """
    batch :: Int -> ((a -> Action ()) -> Rules ()) -> (a -> Action b) -> ([b] -> Action ()) -> Rules ()
    -- rules for up to most things at once: pred adds a rule given what to do,
    --  one is run for each, and many with what one gave for some of them
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(_batch)(most, pred, one, many)  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(batch)  #371 (line in Coconut source)


if TYPE_CHECKING:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    def _batch(most: int, pred: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Action[T.Any]]], Rules[T.Any]], one: _coconut.typing.Callable[[T.Any], Action[T.Any]], many: _coconut.typing.Callable[[T.Any], Action[T.Any]]) -> Rules[Unit]:  #385 (line in Coconut source)

        if most <= 0:  #392 (line in Coconut source)
            return error(f"Can't call batchable with <= 0, you used {most}")  #392 (line in Coconut source)
        if most == 1:  #393 (line in Coconut source)
            return pred(lambda x: (bind)(one(x), (lambda y: many([y,]))))  #393 (line in Coconut source)
        return (bind)(rulesIO(newIORef(())),  #394 (line in Coconut source)
            (lambda todo: pred(lambda x: (bind)(one(x), _coconut_partial(_batch_item, most, todo, many)))))  #395 (line in Coconut source)


else:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    @_coconut_match_params('0 most, pred, one, many', {"most": 'int', "pred": '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Action[T.Any]]], Rules[T.Any]]', "one": '_coconut.typing.Callable[[T.Any], Action[T.Any]]', "many": '_coconut.typing.Callable[[T.Any], Action[T.Any]]', "return": 'Rules[Unit]'})  #386 (line in Coconut source)
    def _batch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #385 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #385 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #385 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #385 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #385 (line in Coconut source)
        if not _coconut_match_check_8:  #392 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("most" not in _coconut_match_kwargs):  #392 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_args[0]  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  #392 (line in Coconut source)
                    _coconut_match_check_8 = True  #392 (line in Coconut source)
            if _coconut_match_check_8:  #392 (line in Coconut source)
                most = _coconut_match_set_name_most  #392 (line in Coconut source)
                if most <= 0:  #392 (line in Coconut source)

                    return _coconut_tail_call_of(error)(f"Can't call batchable with <= 0, you used {most}")  #392 (line in Coconut source)
                else:  #392 (line in Coconut source)
                    _coconut_match_check_8 = False  #392 (line in Coconut source)

        if not _coconut_match_check_8:  #393 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #393 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("many" in _coconut_match_kwargs)):  #393 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #393 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pred")  #393 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("one")  #393 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("many")  #393 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_25  #393 (line in Coconut source)
                    _coconut_match_set_name_one = _coconut_match_temp_26  #393 (line in Coconut source)
                    _coconut_match_set_name_many = _coconut_match_temp_27  #393 (line in Coconut source)
                    if not _coconut_match_kwargs:  #393 (line in Coconut source)
                        _coconut_match_check_8 = True  #393 (line in Coconut source)
            if _coconut_match_check_8:  #393 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #393 (line in Coconut source)
                one = _coconut_match_set_name_one  #393 (line in Coconut source)
                many = _coconut_match_set_name_many  #393 (line in Coconut source)

                return _coconut_tail_call_of(pred)(lambda x: (bind)(one(x), (lambda y: many([y,]))))  #393 (line in Coconut source)

        if not _coconut_match_check_8:  #394 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #394 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("most" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("many" in _coconut_match_kwargs)):  #394 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("most")  #394 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pred")  #394 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("one")  #394 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("many")  #394 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_temp_28  #394 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_29  #394 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_30  #394 (line in Coconut source)
                _coconut_match_set_name_many = _coconut_match_temp_31  #394 (line in Coconut source)
                if not _coconut_match_kwargs:  #394 (line in Coconut source)
                    _coconut_match_check_8 = True  #394 (line in Coconut source)
            if _coconut_match_check_8:  #394 (line in Coconut source)
                most = _coconut_match_set_name_most  #394 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #394 (line in Coconut source)
                one = _coconut_match_set_name_one  #394 (line in Coconut source)
                many = _coconut_match_set_name_many  #394 (line in Coconut source)

                return _coconut_tail_call_of((bind))(rulesIO(newIORef(())),  #394 (line in Coconut source)
                    (lambda todo: pred(lambda x: (bind)(one(x), _coconut_partial(_batch_item, most, todo, many)))))  #395 (line in Coconut source)



        if _coconut_match_check_8 is False:  #385 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _batch:', _coconut_match_args, _coconut_match_kwargs)  #385 (line in Coconut source)




_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #399 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def rulesIO(io: IO[_coconut_typevar_A_22]) -> Rules[_coconut_typevar_A_22]:  #399 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda _: io)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rulesIO)  #399 (line in Coconut source)


if TYPE_CHECKING:  #403 (line in Coconut source)
    _Todo = _coconut.TypeAliasType("_Todo", 'IORef[T.Tuple[_Batched, ...]]')  # type: _coconut.typing.TypeAlias  #403 (line in Coconut source)
else:  #403 (line in Coconut source)
    _Todo = _coconut_type_alias('_Todo', 'IORef[T.Tuple[_Batched, ...]]', _coconut.globals())  #403 (line in Coconut source)



@_coconut_tco  #406 (line in Coconut source)
def _batch_item(most: int, todo: _Todo, many: _coconut.typing.Callable[[T.Any], Action[T.Any]], item: T.Any) -> Action[Unit]:  #406 (line in Coconut source)
# (the first one starts a batch, but only once there's nothing else to do)
    return _coconut_tail_call_of((bind))(timed((bind)(withEnv(lambda env:  #408 (line in Coconut source)
        (bind)(  #410 (line in Coconut source)
        newFence(), (lambda fence:  #408 (line in Coconut source)
        (seqM)((bind)(  #410 (line in Coconut source)
        atomicModifyIORef(  #408 (line in Coconut source)
        todo, lambda waiting: ((*waiting, _Batched(item, env, fence)), len(waiting) + 1)),  #409 (line in Coconut source)
        (lambda size: _start_batch(most, todo, many, env, size == most, size == 1))), pure(fence))))), waitFence)),  #410 (line in Coconut source)
        (lambda local: modifyLocal(lambda root: mergeLocals(root, [local,]))))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_batch_item)  #406 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def _start_batch(  #415 (line in Coconut source)
    most: int, todo: _Todo, many: _coconut.typing.Callable[[T.Any], Action[T.Any]], env: Env, full: bool, some: bool  #416 (line in Coconut source)
    ) -> IO[Unit]:  #417 (line in Coconut source)
    if full or some:  #419 (line in Coconut source)
        return _coconut_tail_call_of(addPool)(PoolResume if full else PoolBatch, env.shared.pool, _run_batch(most, todo, many))  #419 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_batch)  #415 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def _run_batch(most: int, todo: _Todo, many: _coconut.typing.Callable[[T.Any], Action[T.Any]]) -> IO[Unit]:  #424 (line in Coconut source)
    @_coconut_tco  #425 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #425 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #425 (line in Coconut source)
        _coconut_match_check_9 = False  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            _coconut_match_set_name_now = _coconut_sentinel  #425 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #425 (line in Coconut source)
            now = _coconut_sentinel  #425 (line in Coconut source)
            left = _coconut_sentinel  #425 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #426 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #425 (line in Coconut source)
        if _coconut_match_args_len == 1:  #425 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_args[0]  #425 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #425 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_temp_32[0]  #425 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_32[1]  #425 (line in Coconut source)
                if not _coconut_match_kwargs:  #425 (line in Coconut source)
                    _coconut_match_check_9 = True  #425 (line in Coconut source)
        if _coconut_match_check_9:  #425 (line in Coconut source)
            now = _coconut_match_set_name_now  #425 (line in Coconut source)
            left = _coconut_match_set_name_left  #425 (line in Coconut source)
        if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #425 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((now, left)) => \\pure(()) if not now\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #425 (line in Coconut source)
        if _coconut_match_check_9 is False:  #425 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((now, left)) => \\pure(()) if not now', _coconut_match_args, _coconut_match_kwargs)  #425 (line in Coconut source)
        if not now:  #426 (line in Coconut source)
            return _coconut_tail_call_of(pure)(())  #426 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(_start_batch(most, todo, many, now[0].env, left >= most, left >= 1), runAction(  #427 (line in Coconut source)
                newLocal(now[0].env),  #428 (line in Coconut source)
                measured(many([batched.item for batched in now])),  #429 (line in Coconut source)
                lambda result: mapM_((lambda batched: signalFence(batched.fence, _shared_result(len(now), result))), now)))  #430 (line in Coconut source)

    return _coconut_tail_call_of((bind))(atomicModifyIORef(todo, lambda waiting: (waiting[most:], (waiting[:most], len(waiting[most:])))), (_coconut_lambda_4))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_batch)  #424 (line in Coconut source)


if TYPE_CHECKING:  #435 (line in Coconut source)
    @_coconut_tco  #435 (line in Coconut source)
    def _shared_result(size: int, result: Either[BaseException, (_coconut.typing.Tuple[T.Any, Local])]) -> Either[BaseException, Local]:  #435 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #438 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Right)(result)[0]  #438 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #438 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #438 (line in Coconut source)
            local = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #438 (line in Coconut source)
            return Right(local._replace(discount=local.discount / size))  #438 (line in Coconut source)
        failure = result  #439 (line in Coconut source)
        return T.cast(T.Any, failure)  #439 (line in Coconut source)


else:  #435 (line in Coconut source)
    @_coconut_tco  #435 (line in Coconut source)
    @_coconut_match_params('2 size, result', {"size": 'int', "result": 'Either[BaseException, (_coconut.typing.Tuple[T.Any, Local])]', "return": 'Either[BaseException, Local]'})  # (each of them took an equal part of the time)  #436 (line in Coconut source)
    def _shared_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #435 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #435 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #435 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #435 (line in Coconut source)
        if not _coconut_match_check_10:  #438 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("size" not in _coconut_match_kwargs):  #438 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[0]  #438 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #438 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Right):  #438 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Right, 'Right', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #438 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[0]  #438 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #438 (line in Coconut source)
                            _coconut_match_set_name_local = _coconut_match_temp_35[1]  #438 (line in Coconut source)
                            if not _coconut_match_kwargs:  #438 (line in Coconut source)
                                _coconut_match_check_10 = True  #438 (line in Coconut source)
            if _coconut_match_check_10:  #438 (line in Coconut source)
                size = _coconut_match_set_name_size  #438 (line in Coconut source)
                local = _coconut_match_set_name_local  #438 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #438 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _shared_result:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #438 (line in Coconut source)

                return _coconut_tail_call_of(Right)(local._replace(discount=local.discount / size))  #438 (line in Coconut source)

        if not _coconut_match_check_10:  #439 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("failure" in _coconut_match_kwargs)):  #439 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("failure")  #439 (line in Coconut source)
                _coconut_match_set_name_failure = _coconut_match_temp_36  #439 (line in Coconut source)
                if not _coconut_match_kwargs:  #439 (line in Coconut source)
                    _coconut_match_check_10 = True  #439 (line in Coconut source)
            if _coconut_match_check_10:  #439 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #439 (line in Coconut source)

                return _coconut_tail_call_of(T.cast)(T.Any, failure)  #439 (line in Coconut source)



        if _coconut_match_check_10 is False:  #435 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shared_result:', _coconut_match_args, _coconut_match_kwargs)  #435 (line in Coconut source)




_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #442 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #442 (line in Coconut source)

@_coconut_tco  #442 (line in Coconut source)
def newCacheIO(act: _coconut.typing.Callable[[_coconut_typevar_K_0], Action[_coconut_typevar_V_0]]) -> IO[_coconut.typing.Callable[[_coconut_typevar_K_0], Action[_coconut_typevar_V_0]]]:  #442 (line in Coconut source)
    """
    newCacheIO :: (Eq k, Hashable k) => (k -> Action v) -> IO (k -> Action v)
    """  #445 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #446 (line in Coconut source)
        if TYPE_CHECKING:  #446 (line in Coconut source)
            cache = key = _coconut.typing.cast(_coconut.typing.Any, None)  #446 (line in Coconut source)
        else:  #446 (line in Coconut source)
            try: cache = _coconut_lambda_locals_1['cache'] if 'cache' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #446 (line in Coconut source)
            except _coconut.NameError: pass  #446 (line in Coconut source)
            try: key = _coconut_lambda_locals_1['key'] if 'key' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #446 (line in Coconut source)
            except _coconut.NameError: pass  #446 (line in Coconut source)
        @_coconut_tco  #446 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #446 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #446 (line in Coconut source)
            _coconut_match_check_11 = False  #446 (line in Coconut source)
            if TYPE_CHECKING:  #446 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #446 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_sentinel  #446 (line in Coconut source)
                first = _coconut_sentinel  #446 (line in Coconut source)
                fence = _coconut_sentinel  #446 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #448 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #446 (line in Coconut source)
            if _coconut_match_args_len == 1:  #446 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #446 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_37) == 2):  #446 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_37[0]  #446 (line in Coconut source)
                    _coconut_match_set_name_fence = _coconut_match_temp_37[1]  #446 (line in Coconut source)
                    if not _coconut_match_kwargs:  #446 (line in Coconut source)
                        _coconut_match_check_11 = True  #446 (line in Coconut source)
            if _coconut_match_check_11:  #446 (line in Coconut source)
                first = _coconut_match_set_name_first  #446 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #446 (line in Coconut source)
            if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #446 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \')) `bind` (def ((first, fence)) => _fill_cache(act(key), fence) if first else timed(waitFence(fence)) `bind` _add_cached))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #446 (line in Coconut source)
            if _coconut_match_check_11 is False:  #446 (line in Coconut source)
                raise _coconut_FunctionMatchError(')) `bind` (def ((first, fence)) => _fill_cache(act(key), fence) if first else timed(waitFence(fence)) `bind` _add_cached))', _coconut_match_args, _coconut_match_kwargs)  #446 (line in Coconut source)
            if first:  #448 (line in Coconut source)
                return _coconut_tail_call_of(_fill_cache)(act(key), fence)  #448 (line in Coconut source)
            return _coconut_tail_call_of((bind))(timed(waitFence(fence)), _add_cached)  #448 (line in Coconut source)

        return _coconut_lambda_5  #446 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda cache: lambda key: (bind)(withEnv(lambda _:  #446 (line in Coconut source)
        (bind)(  #448 (line in Coconut source)
        newFence(),  #446 (line in Coconut source)
        (lambda fence: atomicModifyIORef(cache, _coconut_partial(_cached, key, fence))))), (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: cache,  #447 (line in Coconut source)
        lambda: key, ))))),  #448 (line in Coconut source)
        newIORef(frozendict()))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCacheIO)  #442 (line in Coconut source)


if TYPE_CHECKING:  #451 (line in Coconut source)
    def _cached(key: T.Any, fence: Fence[T.Any], cache: frozendict[T.Any, Fence[T.Any]]) -> (_coconut.typing.Tuple[frozendict, (_coconut.typing.Tuple[bool, Fence[T.Any]])]):  #451 (line in Coconut source)

        _coconut_case_key_0 = key  #453 (line in Coconut source)
        if _coconut_case_key_0 in cache:  #453 (line in Coconut source)
            return (cache, (False, cache[_coconut_case_key_0]))  #453 (line in Coconut source)
        return (cache | {key: fence}, (True, fence))  #454 (line in Coconut source)


else:  #451 (line in Coconut source)
    @_coconut_match_params('0 key, fence, cache', {"key": 'T.Any', "fence": 'Fence[T.Any]', "cache": 'frozendict[T.Any, Fence[T.Any]]', "return": '(_coconut.typing.Tuple[frozendict, (_coconut.typing.Tuple[bool, Fence[T.Any]])])'})  #451 (line in Coconut source)
    def _cached(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #451 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #451 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #451 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #451 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #451 (line in Coconut source)
        if not _coconut_match_check_12:  #453 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #453 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("key" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("cache" in _coconut_match_kwargs)):  #453 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #453 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cache")  #453 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_temp_38  #453 (line in Coconut source)
                if not _coconut_match_kwargs:  #453 (line in Coconut source)
                    _coconut_match_check_12 = True  #453 (line in Coconut source)
            if _coconut_match_check_12:  #453 (line in Coconut source)
                key = _coconut_match_set_name_key  #453 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #453 (line in Coconut source)
                if key in cache:  #453 (line in Coconut source)

                    return (cache, (False, cache[key]))  #453 (line in Coconut source)
                else:  #453 (line in Coconut source)
                    _coconut_match_check_12 = False  #453 (line in Coconut source)

        if not _coconut_match_check_12:  #454 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #454 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("fence" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("cache" in _coconut_match_kwargs)):  #454 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #454 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fence")  #454 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cache")  #454 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_39  #454 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_temp_40  #454 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_temp_41  #454 (line in Coconut source)
                if not _coconut_match_kwargs:  #454 (line in Coconut source)
                    _coconut_match_check_12 = True  #454 (line in Coconut source)
            if _coconut_match_check_12:  #454 (line in Coconut source)
                key = _coconut_match_set_name_key  #454 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #454 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #454 (line in Coconut source)

                return (cache | {key: fence}, (True, fence))  #454 (line in Coconut source)



        if _coconut_match_check_12 is False:  #451 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cached:', _coconut_match_args, _coconut_match_kwargs)  #451 (line in Coconut source)




@_coconut_tco  #457 (line in Coconut source)
def _fill_cache(act: Action[T.Any], fence: Fence[T.Any]) -> Action[T.Any]:  #457 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLocal(ident), (lambda before: ((bind)(  #458 (line in Coconut source)
        (seqM)(  #460 (line in Coconut source)
        modifyLocal(_coconut.operator.methodcaller("_replace", depends=())),  #459 (line in Coconut source)
        tryAction(act)),  #460 (line in Coconut source)
        (lambda result:  #461 (line in Coconut source)
        (seqM)(  #464 (line in Coconut source)
        (bind)(getLocal(((lambda _coconut_obj: _coconut_obj.depends) if TYPE_CHECKING else _coconut.operator.attrgetter("depends"))), (lambda depends:  #461 (line in Coconut source)
            ((seqM)(  #463 (line in Coconut source)
            modifyLocal(lambda local: mergeDepends(local._replace(depends=before.depends), depends)),  #462 (line in Coconut source)
            withEnv(lambda _: signalFence(fence, (fmap)(lambda x: (x, depends), result))))))),  #463 (line in Coconut source)
        either(throwAction, pure, result)))))))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_cache)  #457 (line in Coconut source)


if TYPE_CHECKING:  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    def _add_cached(result: (_coconut.typing.Tuple[T.Any, T.Any])) -> Action[T.Any]:  #468 (line in Coconut source)

        if _coconut.isinstance(result, _coconut.abc.Sequence) and _coconut.len(result) == 2:  #470 (line in Coconut source)
            x = result[0]  # pyright: ignore[reportGeneralTypeIssues]  #470 (line in Coconut source)
            depends = result[1]  # pyright: ignore[reportGeneralTypeIssues]  #470 (line in Coconut source)
            return (seqM)(modifyLocal(lambda local: mergeDepends(local, depends)), pure(x))  #470 (line in Coconut source)


        raise _coconut.NotImplementedError  #468 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(result: (_coconut.typing.Tuple[T.Any, T.Any])) -> None:  #468 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.tuple) and _coconut.len(result) == 2:  #468 (line in Coconut source)
            pass  #468 (line in Coconut source)
        else:  #468 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(result, result if not _coconut.isinstance(result, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #468 (line in Coconut source)

else:  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '(_coconut.typing.Tuple[T.Any, T.Any])', "return": 'Action[T.Any]'})  #469 (line in Coconut source)
    def _add_cached(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #468 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #468 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
        if not _coconut_match_check_13:  #470 (line in Coconut source)
            if _coconut_match_args_len == 1:  #470 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #470 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2):  #470 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_42[0]  #470 (line in Coconut source)
                    _coconut_match_set_name_depends = _coconut_match_temp_42[1]  #470 (line in Coconut source)
                    if not _coconut_match_kwargs:  #470 (line in Coconut source)
                        _coconut_match_check_13 = True  #470 (line in Coconut source)
            if _coconut_match_check_13:  #470 (line in Coconut source)
                x = _coconut_match_set_name_x  #470 (line in Coconut source)
                depends = _coconut_match_set_name_depends  #470 (line in Coconut source)
                if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #470 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _add_cached:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #470 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(modifyLocal(lambda local: mergeDepends(local, depends)), pure(x))  #470 (line in Coconut source)



        if _coconut_match_check_13 is False:  #468 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_cached:', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)




@_coconut_tco  #473 (line in Coconut source)
def mergeDepends(local: Local, depends: T.Any) -> Local:  #473 (line in Coconut source)
    return _coconut_tail_call_of(local._replace)(depends=reduce(lambda rest, group: (group, rest), _in_order(depends), local.depends))  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeDepends)  #473 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #477 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #477 (line in Coconut source)

@_coconut_tco  #477 (line in Coconut source)
def newCache(act: _coconut.typing.Callable[[_coconut_typevar_K_1], Action[_coconut_typevar_V_1]]) -> Rules[_coconut.typing.Callable[[_coconut_typevar_K_1], Action[_coconut_typevar_V_1]]]:  #477 (line in Coconut source)
    """
    newCache :: (Eq k, Hashable k) => (k -> Action v) -> Rules (k -> Action v)
    -- a function that runs act only once for each key in a build, and shares
    --  what it needed, for something like parsing a file
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(rulesIO)(newCacheIO(act))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCache)  #477 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #486 (line in Coconut source)

@_coconut_tco  #486 (line in Coconut source)
def orderOnlyAction(act: Action[_coconut_typevar_A_23]) -> Action[_coconut_typevar_A_23]:  #486 (line in Coconut source)
    """
    orderOnlyAction :: Action a -> Action a
    -- act, without depending on what it needs
    """  #490 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLocal(((lambda _coconut_obj: _coconut_obj.depends) if TYPE_CHECKING else _coconut.operator.attrgetter("depends"))),  #491 (line in Coconut source)
        (lambda before: (bind)(act, (lambda x: (fmap)(const(x), modifyLocal(_coconut.operator.methodcaller("_replace", depends=before)))))))  #492 (line in Coconut source)


# Lint's checks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderOnlyAction)  #486 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def _if_linting(act: Action[Unit]) -> Action[Unit]:  #499 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions, (lambda opts: act if (isinstance)(opts.shakeLint, Just) else pure(())))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_if_linting)  #499 (line in Coconut source)


def needed_by(local: Local) -> T.Set[T.Any]:  #503 (line in Coconut source)
    return {entry.key for group in _in_order(local.depends) for entry in group}  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(needed_by)  #503 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def lintTrackRead(keys: _coconut.typing.Iterable[T.Any]) -> Action[Unit]:  #506 (line in Coconut source)
    """
    lintTrackRead :: ShakeValue key => [key] -> Action ()
    -- says that a rule has used the values of keys, which it should need
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(_if_linting)(_track(tuple(keys), lambda local, used: local._replace(reads=local.reads + tuple(  #511 (line in Coconut source)
        (key for key in used if key not in needed_by(local))))))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintTrackRead)  #506 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def lintTrackWrite(keys: _coconut.typing.Iterable[T.Any]) -> Action[Unit]:  #516 (line in Coconut source)
    """
    lintTrackWrite :: ShakeValue key => [key] -> Action ()
    -- says that a rule has changed the values of keys, which no other should
    """  #520 (line in Coconut source)
    return _coconut_tail_call_of(_if_linting)(_track(tuple(keys), lambda local, used: local._replace(writes=local.writes + used)))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintTrackWrite)  #516 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def _track(keys: T.Tuple[T.Any, ...], add: _coconut.typing.Callable[[Local, T.Tuple[T.Any, ...]], Local]) -> Action[Unit]:  #524 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv, (lambda env: modifyLocal(lambda local: add(local, tuple(  #525 (line in Coconut source)
        (key for key in keys if Just(key) != topKey(env) and not _allowed(local, key)))))))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_track)  #524 (line in Coconut source)


def _allowed(local: Local, key: T.Any) -> bool:  #530 (line in Coconut source)
    return any((allow(key) for allow in local.allows))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allowed)  #530 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def lintTrackAllow(allow: _coconut.typing.Callable[[T.Any], bool]) -> Action[Unit]:  #533 (line in Coconut source)
    """
    lintTrackAllow :: ShakeValue key => (key -> Bool) -> Action ()
    -- lets the rule use and change the keys for which allow is true (allow
    --  gets keys of every type)
    """  #538 (line in Coconut source)
    return _coconut_tail_call_of(_if_linting)(modifyLocal(lambda local: local._replace(allows=(*local.allows, allow))))  #539 (line in Coconut source)


#: lintTrackFinished :: Action ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintTrackAllow)  #533 (line in Coconut source)


lintTrackFinished: Action[Unit] = (bind)(getEnv, (lambda env: (bind)(getLocal(ident)  #543 (line in Coconut source)
    , (lambda local: (bind)(withEnv(lambda _: IO(lambda: _check_tracked(env, local))),  #544 (line in Coconut source)
        (lambda unexpected: withEnv(lambda _: atomicModifyIORef(env.shared.absent, lambda absent: (absent + unexpected, ())))))))))  #545 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #543 (line in Coconut source)


def _check_tracked(env: Env, local: Local) -> T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]:  #550 (line in Coconut source)
    depends = needed_by(local)  #551 (line in Coconut source)
    used = {key for key in local.reads if not _allowed(local, key)}  #552 (line in Coconut source)
    _check_used("used but not depended upon", [key for key in used if key not in depends])  #553 (line in Coconut source)
# (something that was built by a rule has to be needed before it's used)
    entries = env.shared.database.entries  #555 (line in Coconut source)
    _check_used(  #556 (line in Coconut source)
        "depended upon after being used", [key for key in used if T.cast(T.Any, statusOf(entries[key])).result.depends])  #557 (line in Coconut source)
    top = topKey(env)  #559 (line in Coconut source)
    return tuple(  #560 (line in Coconut source)
        ((maybe(key, ident, top), key) for key in set(local.writes) if not _allowed(local, key)))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_tracked)  #550 (line in Coconut source)


def _check_used(problem: str, keys: T.List[T.Any]) -> (_coconut.typing.Tuple[()]):  #565 (line in Coconut source)
    if keys:  #566 (line in Coconut source)
        raise errorStructured(  #567 (line in Coconut source)
            f"Lint checking error - {('value was' if len(keys) == 1 else f'{len(keys)} values were')} {problem}",  #568 (line in Coconut source)
            [("Used", Just(showKey(key))) for key in keys],  #569 (line in Coconut source)
            "")  #570 (line in Coconut source)
    return ()  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_used)  #565 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def lintCurrentDirectory(wanted: str, when_: str) -> IO[Unit]:  #575 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getCurrentDirectory, (lambda now: pure(()) if now == wanted else throwIO(errorStructured(  #576 (line in Coconut source)
        "Lint checking error - current directory has changed",  #577 (line in Coconut source)
        [("When", Just(when_)), ("Wanted", Just(wanted)), ("Got", Just(now))],  #578 (line in Coconut source)
        ""))))  #579 (line in Coconut source)


# What a rule says about itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintCurrentDirectory)  #575 (line in Coconut source)


@_coconut_tco  #586 (line in Coconut source)
def _produces(checked: bool, paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #586 (line in Coconut source)
    return _coconut_tail_call_of(modifyLocal)(lambda local: local._replace(produces=local.produces + tuple(((checked, path) for path in paths))))  #587 (line in Coconut source)


#: producesChecked :: [FilePath] -> Action ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_produces)  #586 (line in Coconut source)


producesChecked: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], Action[Unit]] = _coconut_partial(_produces, True)  #591 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #591 (line in Coconut source)

#: producesUnchecked :: [FilePath] -> Action ()
producesUnchecked: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], Action[Unit]] = _coconut_partial(_produces, False)  #594 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #594 (line in Coconut source)


#: producesCheck :: Action ()
producesCheck: Action[Unit] = (bind)(getLocal(((lambda _coconut_obj: _coconut_obj.produces) if TYPE_CHECKING else _coconut.operator.attrgetter("produces"))), (lambda produces: withEnv(lambda _: IO(  #598 (line in Coconut source)
    lambda: _check_files([path for checked, path in produces if checked and not _os.path.isfile(path)])))))  #599 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #598 (line in Coconut source)


def _check_files(missing: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[()]):  #603 (line in Coconut source)
    if missing:  #604 (line in Coconut source)
        raise errorStructured(  #605 (line in Coconut source)
            "Files declared by 'produces' not produced",  #606 (line in Coconut source)
            [(f"File {i}", Just(path)) for i, path in enumerate(missing, 1)],  #607 (line in Coconut source)
            "")  #608 (line in Coconut source)
    return ()  #610 (line in Coconut source)


# Resources:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_files)  #603 (line in Coconut source)


class Resource(_coconut.typing.NamedTuple("Resource", [("name", 'str'), ("order", 'int'), ("acquire", '_coconut.typing.Callable[[Env, int], IO[Maybe[Fence[Unit]]]]'), ("release", '_coconut.typing.Callable[[Env, int], IO[Unit]]')])):  #616 (line in Coconut source)
    """
    data Resource
    -- something of which there is only so much, or that can only be used so
    --  often (see newResource and newThrottle)
    """  #621 (line in Coconut source)
    __slots__ = ()  #616 (line in Coconut source)
    _coconut_is_data = True  #616 (line in Coconut source)
    __match_args__ = ('name', 'order', 'acquire', 'release')  #616 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #616 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #616 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #616 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #616 (line in Coconut source)
    if not TYPE_CHECKING:  #616 (line in Coconut source)
        name: str  #616 (line in Coconut source)
        order: int  #616 (line in Coconut source)
        acquire: _coconut.typing.Callable[[Env, int], IO[Maybe[Fence[Unit]]]]  #616 (line in Coconut source)
        release: _coconut.typing.Callable[[Env, int], IO[Unit]]  #616 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #616 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #616 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #616 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #616 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, order, acquire, release,) = _coconut.data_field_getters(4)  #616 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #616 (line in Coconut source)

    def __repr__(self) -> str:  #622 (line in Coconut source)
        return self.name  #622 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #624 (line in Coconut source)
        return (isinstance)(other, Resource) and self.order == other.order  #624 (line in Coconut source)


    def __hash__(self) -> int:  #626 (line in Coconut source)
        return self.order  #626 (line in Coconut source)


#: (what tells resources apart, and the order in which they're acquired)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'order', 'acquire', 'release'))  #626 (line in Coconut source)

_resource_numbers = iter(count(1))  #630 (line in Coconut source)


def _check_quantity(shown: str, limit: int, wanted: int) -> (_coconut.typing.Tuple[()]):  #633 (line in Coconut source)
    if wanted < 0:  #634 (line in Coconut source)
        raise userError(f"You cannot acquire a negative quantity of {shown}, requested {wanted}")  #635 (line in Coconut source)
    if wanted > limit:  #636 (line in Coconut source)
        raise userError(f"You cannot acquire more than {limit} of {shown}, requested {wanted}")  #637 (line in Coconut source)
    return ()  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_quantity)  #633 (line in Coconut source)


def _check_limit(kind: str, name: str, limit: int) -> (_coconut.typing.Tuple[()]):  #641 (line in Coconut source)
    if limit < 0:  #642 (line in Coconut source)
        raise userError(f"You cannot create a {kind} named {name} with a negative quantity, you used {limit}")  #643 (line in Coconut source)
    return ()  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_limit)  #641 (line in Coconut source)


class _Finite(_coconut.typing.NamedTuple("_Finite", [("available", 'int'), ("waiting", 'T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]')])):  #647 (line in Coconut source)
    """How much of a resource is left, and what waits for some of it."""  #648 (line in Coconut source)


    __slots__ = ()  #647 (line in Coconut source)
    _coconut_is_data = True  #647 (line in Coconut source)
    __match_args__ = ('available', 'waiting')  #647 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #647 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #647 (line in Coconut source)
    def __eq__(self, other):  #647 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #647 (line in Coconut source)
    def __hash__(self):  #647 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #647 (line in Coconut source)
    if not TYPE_CHECKING:  #647 (line in Coconut source)
        available: int  #647 (line in Coconut source)
        waiting: T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]  #647 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #647 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #647 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #647 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #647 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #647 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (available, waiting,) = _coconut.data_field_getters(2)  #647 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #647 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('available', 'waiting'))  #647 (line in Coconut source)

@_coconut_tco  #651 (line in Coconut source)
def newResourceIO(name: str, limit: int) -> IO[Resource]:  #651 (line in Coconut source)
    """
    newResourceIO :: String -> Int -> IO Resource
    """  #654 (line in Coconut source)
    _coconut_where_shown_0 = f"Resource {name}"  #667 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(  #655 (line in Coconut source)
        lambda state: Resource(  #656 (line in Coconut source)
            _coconut_where_shown_0,  #657 (line in Coconut source)
            -next(_resource_numbers),  #658 (line in Coconut source)
            lambda _, wanted: (bind)((seqM)(IO(lambda: _check_quantity(_coconut_where_shown_0, limit, wanted)), newFence()),  #659 (line in Coconut source)
                (lambda fence: atomicModifyIORef(state, _coconut_partial(_take, wanted, fence)))),  #660 (line in Coconut source)
            lambda _, given:  #662 (line in Coconut source)
            (bind)(  #664 (line in Coconut source)
            atomicModifyIORef(  #662 (line in Coconut source)
                state, lambda finite: _hand_out(finite._replace(available=finite.available + given), pure(()))),  #663 (line in Coconut source)
            ident)),  #664 (line in Coconut source)
        (seqM)(IO(lambda: _check_limit("resource", name, limit)), newIORef(_Finite(limit, ()))))  #655 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newResourceIO)  #651 (line in Coconut source)


if TYPE_CHECKING:  #670 (line in Coconut source)
    def _take(wanted: int, fence: Fence[Unit], finite: _Finite) -> (_coconut.typing.Tuple[_Finite, Maybe[Fence[Unit]]]):  #670 (line in Coconut source)

        if _coconut.isinstance(finite, _Finite):  #672 (line in Coconut source)
            _coconut_case_available_0 = finite.available  #672 (line in Coconut source)
            _coconut_case_waiting_0 = finite.waiting  #672 (line in Coconut source)
            if wanted <= _coconut_case_available_0:  #672 (line in Coconut source)
                return (_Finite(_coconut_case_available_0 - wanted, _coconut_case_waiting_0), nothing)  #673 (line in Coconut source)
        if _coconut.isinstance(finite, _Finite):  #674 (line in Coconut source)
            _coconut_case_available_1 = finite.available  #674 (line in Coconut source)
            _coconut_case_waiting_1 = finite.waiting  #674 (line in Coconut source)
            return (_Finite(_coconut_case_available_1, (*_coconut_case_waiting_1, (wanted, fence))), Just(fence))  #674 (line in Coconut source)


        raise _coconut.NotImplementedError  #670 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_3(wanted: int, fence: Fence[Unit], finite: _Finite) -> None:  #670 (line in Coconut source)
        if _coconut.isinstance(finite, _Finite):  #670 (line in Coconut source)
            pass  #670 (line in Coconut source)
        else:  #670 (line in Coconut source)
            _coconut.match_must_be_total(finite)  #670 (line in Coconut source)

else:  #670 (line in Coconut source)
    @_coconut_match_params('3 wanted, fence, finite', {"wanted": 'int', "fence": 'Fence[Unit]', "finite": '_Finite', "return": '(_coconut.typing.Tuple[_Finite, Maybe[Fence[Unit]]])'})  #670 (line in Coconut source)
    def _take(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #670 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #670 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #670 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #670 (line in Coconut source)
        if not _coconut_match_check_14:  #672 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("wanted" not in _coconut_match_kwargs):  #672 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #672 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2]  #672 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, _Finite):  #672 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is _Finite and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, _Finite, '_Finite', 2)  #672 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #672 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_44[0]  #672 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_44[1]  #672 (line in Coconut source)
                        if not _coconut_match_kwargs:  #672 (line in Coconut source)
                            _coconut_match_check_14 = True  #672 (line in Coconut source)
            if _coconut_match_check_14:  #672 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #672 (line in Coconut source)
                available = _coconut_match_set_name_available  #672 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #672 (line in Coconut source)
                if wanted <= available:  #672 (line in Coconut source)

                    return (_Finite(available - wanted, waiting), nothing)  #673 (line in Coconut source)
                else:  #672 (line in Coconut source)
                    _coconut_match_check_14 = False  #672 (line in Coconut source)

        if not _coconut_match_check_14:  #674 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("wanted" not in _coconut_match_kwargs) and ("fence" not in _coconut_match_kwargs):  #674 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #674 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_args[1]  #674 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2]  #674 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, _Finite):  #674 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is _Finite and _coconut.len(_coconut_match_temp_45) == 2 else _coconut_match_data_fields(_coconut_match_temp_45, _Finite, '_Finite', 2)  #674 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #674 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_46[0]  #674 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_46[1]  #674 (line in Coconut source)
                        if not _coconut_match_kwargs:  #674 (line in Coconut source)
                            _coconut_match_check_14 = True  #674 (line in Coconut source)
            if _coconut_match_check_14:  #674 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #674 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #674 (line in Coconut source)
                available = _coconut_match_set_name_available  #674 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #674 (line in Coconut source)

                return (_Finite(available, (*waiting, (wanted, fence))), Just(fence))  #674 (line in Coconut source)



        if _coconut_match_check_14 is False:  #670 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take:', _coconut_match_args, _coconut_match_kwargs)  #670 (line in Coconut source)




@_coconut_tco  #677 (line in Coconut source)
def _hand_out(finite: _Finite, done: IO[Unit]) -> (_coconut.typing.Tuple[_Finite, IO[Unit]]):  #677 (line in Coconut source)
    """Gives what's available to whatever is waiting and can use it."""  #678 (line in Coconut source)
    while True:  #677 (line in Coconut source)
        first = next((i for i, (wanted, _) in enumerate(finite.waiting) if wanted <= finite.available), None)  #679 (line in Coconut source)
        if first is None:  #680 (line in Coconut source)
            return (finite, done)  #681 (line in Coconut source)
        wanted, fence = finite.waiting[first]  #682 (line in Coconut source)
        try:  #683 (line in Coconut source)
            _coconut_tre_check_0 = _hand_out is _coconut_recursive_func_0  #683 (line in Coconut source)
        except _coconut.NameError:  #683 (line in Coconut source)
            _coconut_tre_check_0 = False  #683 (line in Coconut source)
        if _coconut_tre_check_0:  #683 (line in Coconut source)
            (finite, done,) = (  #683 (line in Coconut source)
                _Finite(finite.available - wanted, finite.waiting[:first] + finite.waiting[first + 1:]),  #684 (line in Coconut source)
                (seqM)(done, signalFence(fence, Right(()))),)  #685 (line in Coconut source)
            continue  #683 (line in Coconut source)
        else:  #683 (line in Coconut source)
            return _coconut_tail_call_of(_hand_out)(  #683 (line in Coconut source)
                _Finite(finite.available - wanted, finite.waiting[:first] + finite.waiting[first + 1:]),  #684 (line in Coconut source)
                (seqM)(done, signalFence(fence, Right(()))))  #685 (line in Coconut source)
        return None  #677 (line in Coconut source)


_coconut_recursive_func_0 = _hand_out  #677 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hand_out)  #677 (line in Coconut source)


class _Throttled(_coconut.typing.NamedTuple("_Throttled", [("available", 'int'), ("waiting", 'T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]'), ("stop", 'IO[Unit]')])):  #689 (line in Coconut source)
    """Like _Finite, but in order, and with how to say that the pool can finish."""  #690 (line in Coconut source)


    __slots__ = ()  #689 (line in Coconut source)
    _coconut_is_data = True  #689 (line in Coconut source)
    __match_args__ = ('available', 'waiting', 'stop')  #689 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #689 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #689 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #689 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #689 (line in Coconut source)
    def __eq__(self, other):  #689 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #689 (line in Coconut source)
    def __hash__(self):  #689 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #689 (line in Coconut source)
    if not TYPE_CHECKING:  #689 (line in Coconut source)
        available: int  #689 (line in Coconut source)
        waiting: T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]  #689 (line in Coconut source)
        stop: IO[Unit]  #689 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #689 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #689 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #689 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #689 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #689 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (available, waiting, stop,) = _coconut.data_field_getters(3)  #689 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #689 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('available', 'waiting', 'stop'))  #689 (line in Coconut source)

@_coconut_tco  #693 (line in Coconut source)
def newThrottleIO(name: str, limit: int, period: float) -> IO[Resource]:  #693 (line in Coconut source)
    """
    newThrottleIO :: String -> Int -> Double -> IO Resource
    """  #696 (line in Coconut source)
    _coconut_where_shown_1 = f"Throttle {name}"  #711 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(  #697 (line in Coconut source)
        lambda state: Resource(  #698 (line in Coconut source)
            _coconut_where_shown_1,  #699 (line in Coconut source)
            next(_resource_numbers),  #700 (line in Coconut source)
            lambda env, wanted: (bind)((seqM)(IO(lambda: _check_quantity(_coconut_where_shown_1, limit, wanted)), newFence()),  #701 (line in Coconut source)
                (lambda fence: (bind)(keepAlivePool(env.shared.pool)  #702 (line in Coconut source)
                    , (lambda stop: (bind)(atomicModifyIORef(state, _coconut_partial(_take_throttled, wanted, fence, stop)), ident))))),  #703 (line in Coconut source)
            lambda _, given:  #706 (line in Coconut source)
            (fmap)(const(()),  #708 (line in Coconut source)
            forkIO(  #706 (line in Coconut source)
            (bind)(  #708 (line in Coconut source)
            (seqM)(sleep(period), atomicModifyIORef(  #706 (line in Coconut source)
                state, lambda throttled: _let_through(throttled, given, pure(())))),  #707 (line in Coconut source)
            ident)))),  #708 (line in Coconut source)
        (seqM)(IO(lambda: _check_limit("throttle", name, limit)), newIORef(_Throttled(limit, (), pure(())))))  #697 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newThrottleIO)  #693 (line in Coconut source)


if TYPE_CHECKING:  #714 (line in Coconut source)
    def _take_throttled(wanted: int, fence: Fence[Unit], stop: IO[Unit], throttled: _Throttled) -> (_coconut.typing.Tuple[_Throttled, IO[Maybe[Fence[Unit]]]]):  #714 (line in Coconut source)
# (while anything is waiting, only a timer will go on with it)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) == 0 and _coconut.bool():  #717 (line in Coconut source)
            _coconut_case_available_2 = throttled.available  #717 (line in Coconut source)
            old = throttled.stop  #717 (line in Coconut source)
            if wanted <= _coconut_case_available_2:  #717 (line in Coconut source)
                return (_Throttled(_coconut_case_available_2 - wanted, (), old), (fmap)(const(nothing), stop))  #718 (line in Coconut source)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) == 0 and _coconut.bool():  #719 (line in Coconut source)
            _coconut_case_available_3 = throttled.available  #719 (line in Coconut source)
            return (_Throttled(0, ((wanted - _coconut_case_available_3, fence),), stop), pure(Just(fence)))  #720 (line in Coconut source)
        return (  #721 (line in Coconut source)
            throttled._replace(waiting=(*throttled.waiting, (wanted, fence))), (fmap)(const(Just(fence)), stop))  #722 (line in Coconut source)


else:  #714 (line in Coconut source)
    @_coconut_match_params('0 wanted, fence, stop, throttled', {"wanted": 'int', "fence": 'Fence[Unit]', "stop": 'IO[Unit]', "throttled": '_Throttled', "return": '(_coconut.typing.Tuple[_Throttled, IO[Maybe[Fence[Unit]]]])'})  #714 (line in Coconut source)
    def _take_throttled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #714 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #714 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #714 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #714 (line in Coconut source)
        if not _coconut_match_check_15:  #717 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("wanted" not in _coconut_match_kwargs) and ("stop" not in _coconut_match_kwargs):  #717 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #717 (line in Coconut source)
                _coconut_match_set_name_stop = _coconut_match_args[2]  #717 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[3]  #717 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, _Throttled):  #717 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is _Throttled and _coconut.len(_coconut_match_temp_47) == 3 else _coconut_match_data_fields(_coconut_match_temp_47, _Throttled, '_Throttled', 3)  #717 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #717 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_48[0]  #717 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[1]  #717 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_48[2]  #717 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 0):  #717 (line in Coconut source)
                            if not _coconut_match_kwargs:  #717 (line in Coconut source)
                                _coconut_match_check_15 = True  #717 (line in Coconut source)
            if _coconut_match_check_15:  #717 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #717 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #717 (line in Coconut source)
                available = _coconut_match_set_name_available  #717 (line in Coconut source)
                old = _coconut_match_set_name_old  #717 (line in Coconut source)
                if wanted <= available:  #717 (line in Coconut source)
                    if _coconut_match_check_15 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #717 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _take_throttled:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #717 (line in Coconut source)

                    return (_Throttled(available - wanted, (), old), (fmap)(const(nothing), stop))  #718 (line in Coconut source)
                else:  #717 (line in Coconut source)
                    _coconut_match_check_15 = False  #717 (line in Coconut source)

        if not _coconut_match_check_15:  #719 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("wanted" not in _coconut_match_kwargs) and ("fence" not in _coconut_match_kwargs) and ("stop" not in _coconut_match_kwargs):  #719 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #719 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_args[1]  #719 (line in Coconut source)
                _coconut_match_set_name_stop = _coconut_match_args[2]  #719 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[3]  #719 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, _Throttled):  #719 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is _Throttled and _coconut.len(_coconut_match_temp_50) == 3 else _coconut_match_data_fields(_coconut_match_temp_50, _Throttled, '_Throttled', 3)  #719 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #719 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_51[0]  #719 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_51[1]  #719 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 0):  #719 (line in Coconut source)
                            if not _coconut_match_kwargs:  #719 (line in Coconut source)
                                _coconut_match_check_15 = True  #719 (line in Coconut source)
            if _coconut_match_check_15:  #719 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #719 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #719 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #719 (line in Coconut source)
                available = _coconut_match_set_name_available  #719 (line in Coconut source)
                if _coconut_match_check_15 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #719 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _take_throttled:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #719 (line in Coconut source)

                return (_Throttled(0, ((wanted - available, fence),), stop), pure(Just(fence)))  #720 (line in Coconut source)

        if not _coconut_match_check_15:  #721 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("fence" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stop" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("throttled" in _coconut_match_kwargs)):  #721 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wanted")  #721 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fence")  #721 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stop")  #721 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("throttled")  #721 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_53  #721 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_temp_54  #721 (line in Coconut source)
                _coconut_match_set_name_stop = _coconut_match_temp_55  #721 (line in Coconut source)
                _coconut_match_set_name_throttled = _coconut_match_temp_56  #721 (line in Coconut source)
                if not _coconut_match_kwargs:  #721 (line in Coconut source)
                    _coconut_match_check_15 = True  #721 (line in Coconut source)
            if _coconut_match_check_15:  #721 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #721 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #721 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #721 (line in Coconut source)
                throttled = _coconut_match_set_name_throttled  #721 (line in Coconut source)

                return (throttled._replace(waiting=(*throttled.waiting, (wanted, fence))), (fmap)(const(Just(fence)), stop))  #722 (line in Coconut source)



        if _coconut_match_check_15 is False:  #714 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take_throttled:', _coconut_match_args, _coconut_match_kwargs)  #714 (line in Coconut source)




if TYPE_CHECKING:  #726 (line in Coconut source)
    @_coconut_tco  #726 (line in Coconut source)
    def _let_through(throttled: _Throttled, given: int, done: IO[Unit]) -> (_coconut.typing.Tuple[_Throttled, IO[Unit]]):  #726 (line in Coconut source)

        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) == 0 and _coconut.bool():  #728 (line in Coconut source)
            available = throttled.available  #728 (line in Coconut source)
            _coconut_case_stop_0 = throttled.stop  #728 (line in Coconut source)
            return (_Throttled(available + given, (), pure(())), (seqM)(done, _coconut_case_stop_0))  #729 (line in Coconut source)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) >= 1 and _coconut.bool():  #730 (line in Coconut source)
            _coconut_case_item_3 = throttled.waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #730 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #730 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #730 (line in Coconut source)
            _coconut_case_wanted_0 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #730 (line in Coconut source)
            _coconut_case_fence_0 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #730 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.tuple(throttled.waiting)[1:]  #730 (line in Coconut source)
            _coconut_case_stop_1 = throttled.stop  #730 (line in Coconut source)
            if given >= _coconut_case_wanted_0:  #730 (line in Coconut source)
                return _let_through(_Throttled(0, _coconut_case_rest_0, _coconut_case_stop_1), given - _coconut_case_wanted_0, (seqM)(done, signalFence(_coconut_case_fence_0, Right(()))))  #731 (line in Coconut source)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) >= 1 and _coconut.bool():  #732 (line in Coconut source)
            _coconut_case_item_4 = throttled.waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #732 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #732 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #732 (line in Coconut source)
            _coconut_case_wanted_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #732 (line in Coconut source)
            _coconut_case_fence_1 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #732 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.tuple(throttled.waiting)[1:]  #732 (line in Coconut source)
            _coconut_case_stop_2 = throttled.stop  #732 (line in Coconut source)
            return (_Throttled(0, ((_coconut_case_wanted_1 - given, _coconut_case_fence_1), *_coconut_case_rest_1), _coconut_case_stop_2), done)  #733 (line in Coconut source)


        raise _coconut.NotImplementedError  #726 (line in Coconut source)
else:  #726 (line in Coconut source)
    @_coconut_tco  #726 (line in Coconut source)
    @_coconut_match_params('1 throttled, given, done', {"throttled": '_Throttled', "given": 'int', "done": 'IO[Unit]', "return": '(_coconut.typing.Tuple[_Throttled, IO[Unit]])'})  #727 (line in Coconut source)
    def _let_through(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #726 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #726 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #726 (line in Coconut source)
        while True:  #726 (line in Coconut source)
            _coconut_match_check_16 = False  # type: _coconut.bool  #726 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #726 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #726 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #726 (line in Coconut source)
            if not _coconut_match_check_16:  #728 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #728 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("given" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #728 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #728 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("given")  #728 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #728 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, _Throttled):  #728 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is _Throttled and _coconut.len(_coconut_match_temp_57) == 3 else _coconut_match_data_fields(_coconut_match_temp_57, _Throttled, '_Throttled', 3)  #728 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_match_temp_58  #728 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_59  #728 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #728 (line in Coconut source)
                            _coconut_match_set_name_available = _coconut_match_temp_60[0]  #728 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_match_temp_60[1]  #728 (line in Coconut source)
                            _coconut_match_set_name_stop = _coconut_match_temp_60[2]  #728 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 0):  #728 (line in Coconut source)
                                if not _coconut_match_kwargs:  #728 (line in Coconut source)
                                    _coconut_match_check_16 = True  #728 (line in Coconut source)
                if _coconut_match_check_16:  #728 (line in Coconut source)
                    available = _coconut_match_set_name_available  #728 (line in Coconut source)
                    stop = _coconut_match_set_name_stop  #728 (line in Coconut source)
                    given = _coconut_match_set_name_given  #728 (line in Coconut source)
                    done = _coconut_match_set_name_done  #728 (line in Coconut source)
                    if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #728 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _let_through:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #728 (line in Coconut source)

                    return (_Throttled(available + given, (), pure(())), (seqM)(done, stop))  #729 (line in Coconut source)

            if not _coconut_match_check_16:  #730 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #730 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("given" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #730 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #730 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("given")  #730 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #730 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, _Throttled):  #730 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is _Throttled and _coconut.len(_coconut_match_temp_62) == 3 else _coconut_match_data_fields(_coconut_match_temp_62, _Throttled, '_Throttled', 3)  #730 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_match_temp_63  #730 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_64  #730 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #730 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_match_temp_65[1]  #730 (line in Coconut source)
                            _coconut_match_set_name_stop = _coconut_match_temp_65[2]  #730 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list) or _coconut.isinstance(_coconut_match_temp_66, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_66) >= 1):  #730 (line in Coconut source)
                                _coconut_match_temp_67 = _coconut_match_temp_66[0]  #730 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 2):  #730 (line in Coconut source)
                                    _coconut_match_set_name_wanted = _coconut_match_temp_67[0]  #730 (line in Coconut source)
                                    _coconut_match_set_name_fence = _coconut_match_temp_67[1]  #730 (line in Coconut source)
                                    _coconut_match_temp_68 = _coconut.tuple(_coconut_match_temp_66)[1:]  #730 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_68  #730 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #730 (line in Coconut source)
                                        _coconut_match_check_16 = True  #730 (line in Coconut source)
                if _coconut_match_check_16:  #730 (line in Coconut source)
                    wanted = _coconut_match_set_name_wanted  #730 (line in Coconut source)
                    fence = _coconut_match_set_name_fence  #730 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #730 (line in Coconut source)
                    stop = _coconut_match_set_name_stop  #730 (line in Coconut source)
                    given = _coconut_match_set_name_given  #730 (line in Coconut source)
                    done = _coconut_match_set_name_done  #730 (line in Coconut source)
                    if given >= wanted:  #730 (line in Coconut source)
                        if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_66, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #730 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _let_through:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #730 (line in Coconut source)

                        try:  #731 (line in Coconut source)
                            _coconut_tre_check_0 = _let_through is _coconut_recursive_func_1  #731 (line in Coconut source)
                        except _coconut.NameError:  #731 (line in Coconut source)
                            _coconut_tre_check_0 = False  #731 (line in Coconut source)
                        if _coconut_tre_check_0:  #731 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(_Throttled(0, rest, stop), given - wanted, (seqM)(done, signalFence(fence, Right(()))))  #731 (line in Coconut source)
                            continue  #731 (line in Coconut source)
                        else:  #731 (line in Coconut source)
                            return _coconut_tail_call_of(_let_through)(_Throttled(0, rest, stop), given - wanted, (seqM)(done, signalFence(fence, Right(()))))  #731 (line in Coconut source)

                    else:  #730 (line in Coconut source)
                        _coconut_match_check_16 = False  #730 (line in Coconut source)

            if not _coconut_match_check_16:  #732 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #732 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("given" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #732 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #732 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("given")  #732 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #732 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, _Throttled):  #732 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_69 if _coconut_type(_coconut_match_temp_69) is _Throttled and _coconut.len(_coconut_match_temp_69) == 3 else _coconut_match_data_fields(_coconut_match_temp_69, _Throttled, '_Throttled', 3)  #732 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_match_temp_70  #732 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_71  #732 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #732 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut_match_temp_72[1]  #732 (line in Coconut source)
                            _coconut_match_set_name_stop = _coconut_match_temp_72[2]  #732 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_73) >= 1):  #732 (line in Coconut source)
                                _coconut_match_temp_74 = _coconut_match_temp_73[0]  #732 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_74) == 2):  #732 (line in Coconut source)
                                    _coconut_match_set_name_wanted = _coconut_match_temp_74[0]  #732 (line in Coconut source)
                                    _coconut_match_set_name_fence = _coconut_match_temp_74[1]  #732 (line in Coconut source)
                                    _coconut_match_temp_75 = _coconut.tuple(_coconut_match_temp_73)[1:]  #732 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_75  #732 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #732 (line in Coconut source)
                                        _coconut_match_check_16 = True  #732 (line in Coconut source)
                if _coconut_match_check_16:  #732 (line in Coconut source)
                    wanted = _coconut_match_set_name_wanted  #732 (line in Coconut source)
                    fence = _coconut_match_set_name_fence  #732 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #732 (line in Coconut source)
                    stop = _coconut_match_set_name_stop  #732 (line in Coconut source)
                    given = _coconut_match_set_name_given  #732 (line in Coconut source)
                    done = _coconut_match_set_name_done  #732 (line in Coconut source)
                    if _coconut_match_check_16 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #732 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _let_through:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #732 (line in Coconut source)

                    return (_Throttled(0, ((wanted - given, fence), *rest), stop), done)  #733 (line in Coconut source)



            if _coconut_match_check_16 is False:  #726 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _let_through:', _coconut_match_args, _coconut_match_kwargs)  #726 (line in Coconut source)
            return None  #726 (line in Coconut source)

    _coconut_recursive_func_1 = _let_through  #726 (line in Coconut source)



@_coconut_tco  #736 (line in Coconut source)
def newResource(name: str, limit: int) -> Rules[Resource]:  #736 (line in Coconut source)
    """
    newResource :: String -> Int -> Rules Resource
    -- limit of something, such as a program that can only run limit times at
    --  once, or megabytes of memory
    """  #741 (line in Coconut source)
    return _coconut_tail_call_of(rulesIO)(newResourceIO(name, limit))  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newResource)  #736 (line in Coconut source)


@_coconut_tco  #745 (line in Coconut source)
def newThrottle(name: str, limit: int, period: float) -> Rules[Resource]:  #745 (line in Coconut source)
    """
    newThrottle :: String -> Int -> Double -> Rules Resource
    -- something that can only be used limit times every period seconds
    """  #749 (line in Coconut source)
    return _coconut_tail_call_of(rulesIO)(newThrottleIO(name, limit, period))  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newThrottle)  #745 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #753 (line in Coconut source)

@_coconut_tco  #753 (line in Coconut source)
def withResource(resource: Resource, quantity: int, act: Action[_coconut_typevar_A_24]) -> Action[_coconut_typevar_A_24]:  #753 (line in Coconut source)
    """
    withResource :: Resource -> Int -> Action a -> Action a
    -- act, which can't need anything, once there's enough of resource
    """  #757 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(withEnv(lambda env: resource.acquire(env, quantity)), _coconut_partial(maybe, pure(()), _coconut_base_compose(waitFence, (timed, 0, False)))), getEnv.__bind__(  #758 (line in Coconut source)
        lambda env: actionFinally(  #759 (line in Coconut source)
            blockApply(f"Within withResource using {resource}", act), resource.release(env, quantity))))  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResource)  #753 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #765 (line in Coconut source)

def withResources(resources: _coconut.typing.Sequence[(_coconut.typing.Tuple[Resource, int])], act: Action[_coconut_typevar_A_25]) -> Action[_coconut_typevar_A_25]:  #765 (line in Coconut source)
    """
    withResources :: [(Resource, Int)] -> Action a -> Action a
    -- acquires them in an order that can't make two actions wait for each other
    """  #769 (line in Coconut source)
    _coconut_where_needed_0 = collectby(_coconut.operator.itemgetter((0)), resources, value_func=_coconut.operator.itemgetter((1)))  #771 (line in Coconut source)
    _coconut_where_in_order_0 = sorted(_coconut_where_needed_0, key=((lambda _coconut_obj: _coconut_obj.order) if TYPE_CHECKING else _coconut.operator.attrgetter("order")), reverse=True)  #772 (line in Coconut source)


    return reduce(lambda inner, resource: withResource(resource, sum(_coconut_where_needed_0[resource]), inner), _coconut_where_in_order_0, act)  #770 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResources)  #765 (line in Coconut source)


__all__ = [  #775 (line in Coconut source)
    "getShakeOptions",  #776 (line in Coconut source)
    "getProgress",  #777 (line in Coconut source)
    "runAfter",  #778 (line in Coconut source)
    "getVerbosity",  #779 (line in Coconut source)
    "putWhen",  #780 (line in Coconut source)
    "putVerbose",  #781 (line in Coconut source)
    "putInfo",  #782 (line in Coconut source)
    "putWarn",  #783 (line in Coconut source)
    "putError",  #784 (line in Coconut source)
    "withVerbosity",  #785 (line in Coconut source)
    "quietly",  #786 (line in Coconut source)
    "blockApply",  #787 (line in Coconut source)
    "unsafeAllowApply",  #788 (line in Coconut source)
    "traced",  #789 (line in Coconut source)
    "actionBracketEx",  #790 (line in Coconut source)
    "actionBracket",  #791 (line in Coconut source)
    "actionFinally",  #792 (line in Coconut source)
    "actionOnException",  #793 (line in Coconut source)
    "actionCatch",  #794 (line in Coconut source)
    "actionRetry",  #795 (line in Coconut source)
    "Fence",  #796 (line in Coconut source)
    "newFence",  #797 (line in Coconut source)
    "signalFence",  #798 (line in Coconut source)
    "waitFence",  #799 (line in Coconut source)
    "requeue",  #800 (line in Coconut source)
    "reschedule",  #801 (line in Coconut source)
    "unsafeExtraThread",  #802 (line in Coconut source)
    "parallel",  #803 (line in Coconut source)
    "measured",  #804 (line in Coconut source)
    "forP",  #805 (line in Coconut source)
    "par",  #806 (line in Coconut source)
    "batch",  #807 (line in Coconut source)
    "rulesIO",  #808 (line in Coconut source)
    "newCacheIO",  #809 (line in Coconut source)
    "mergeDepends",  #810 (line in Coconut source)
    "newCache",  #811 (line in Coconut source)
    "orderOnlyAction",  #812 (line in Coconut source)
    "needed_by",  #813 (line in Coconut source)
    "lintTrackRead",  #814 (line in Coconut source)
    "lintTrackWrite",  #815 (line in Coconut source)
    "lintTrackAllow",  #816 (line in Coconut source)
    "lintTrackFinished",  #817 (line in Coconut source)
    "lintCurrentDirectory",  #818 (line in Coconut source)
    "producesChecked",  #819 (line in Coconut source)
    "producesUnchecked",  #820 (line in Coconut source)
    "producesCheck",  #821 (line in Coconut source)
    "Resource",  #822 (line in Coconut source)
    "newResourceIO",  #823 (line in Coconut source)
    "newThrottleIO",  #824 (line in Coconut source)
    "newResource",  #825 (line in Coconut source)
    "newThrottle",  #826 (line in Coconut source)
    "withResource",  #827 (line in Coconut source)
    "withResources"]  #828 (line in Coconut source)
