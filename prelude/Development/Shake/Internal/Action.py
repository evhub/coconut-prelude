#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xda0f8de2

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import os as _os  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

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

@_coconut_tco  #149 (line in Coconut source)
def withVerbosity(level: Verbosity, act: Action[_coconut_typevar_A_0]) -> Action[_coconut_typevar_A_0]:  #145 (line in Coconut source)
    """
    withVerbosity :: Verbosity -> Action a -> Action a
    -- what act needs is built with the verbosity of the options, though
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(within)(_coconut.operator.methodcaller("_replace", verbosity=level), act)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withVerbosity)  #145 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def quietly(act: Action[_coconut_typevar_A_1]) -> Action[_coconut_typevar_A_1]:  #153 (line in Coconut source)
    """
    quietly :: Action a -> Action a
    -- only shows errors, and not traced commands
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(withVerbosity)(Error(), act)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quietly)  #153 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def blockApply(reason: str, act: Action[_coconut_typevar_A_2]) -> Action[_coconut_typevar_A_2]:  #161 (line in Coconut source)
    """act, which can't need anything, because of reason."""  #162 (line in Coconut source)
    return _coconut_tail_call_of(within)(_coconut.operator.methodcaller("_replace", blocked=Just(reason)), act)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blockApply)  #161 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def unsafeAllowApply(act: Action[_coconut_typevar_A_3]) -> Action[_coconut_typevar_A_3]:  #166 (line in Coconut source)
    """
    unsafeAllowApply :: Action a -> Action a
    -- lets act need things even where that's not allowed, such as in
    --  withResource, which can make the build wait forever
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(within)(_coconut.operator.methodcaller("_replace", blocked=nothing), act)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeAllowApply)  #166 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #180 (line in Coconut source)
def traced(msg: str, io: IO[_coconut_typevar_A_4]) -> Action[_coconut_typevar_A_4]:  #175 (line in Coconut source)
    """
    traced :: String -> IO a -> Action a
    -- runs io, and says so, with what it's for: this is what's shown of a
    --  build by default. cmd traces its commands itself.
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(getEnv.__bind__)(lambda env: _traced(env, msg, maybe("", showKey, topKey(env)), io))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traced)  #175 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #184 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def _traced(env: Env, msg: str, key: str, io: IO[_coconut_typevar_A_5]) -> Action[_coconut_typevar_A_5]:  #184 (line in Coconut source)
    _coconut_where_opts_0 = env.shared.opts  #192 (line in Coconut source)


    if TYPE_CHECKING:  #185 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(modifyLocal(  #189 (line in Coconut source)
            lambda local: local._replace(traces=(*local.traces, Trace(msg, start, end)))  #190 (line in Coconut source)
            ).__fmap__(lambda _: x)) for  #191 (line in Coconut source)
            [x, start, end] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #189 (line in Coconut source)
    else:  #185 (line in Coconut source)
        @_coconut_tco  #185 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #185 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #185 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #185 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_sentinel  #185 (line in Coconut source)
                x = _coconut_sentinel  #185 (line in Coconut source)
                start = _coconut_sentinel  #185 (line in Coconut source)
                end = _coconut_sentinel  #185 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, start, end))', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #185 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 3)):  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, start, end))', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #185 (line in Coconut source)
            _coconut_match_set_name_start = _coconut_match_temp_0[1]  #185 (line in Coconut source)
            _coconut_match_set_name_end = _coconut_match_temp_0[2]  #185 (line in Coconut source)
            if _coconut_match_kwargs:  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((x, start, end))', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)
            x = _coconut_match_set_name_x  #185 (line in Coconut source)
            start = _coconut_match_set_name_start  #185 (line in Coconut source)
            end = _coconut_match_set_name_end  #185 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #185 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, start, end))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #185 (line in Coconut source)
            return _coconut_tail_call_of(modifyLocal(  #189 (line in Coconut source)
                lambda local: local._replace(traces=(*local.traces, Trace(msg, start, end)))  #190 (line in Coconut source)
                ).__fmap__)(lambda _: x)  #191 (line in Coconut source)

    return _coconut_tail_call_of(putInfo(f"# {msg} (for {key})").__bind__(lambda _: withEnv(  #185 (line in Coconut source)
        lambda _: _timed_io(env.shared.time, (finally_)(_coconut_where_opts_0.shakeTrace(key, msg, True).__bind__(lambda _: io), _coconut_where_opts_0.shakeTrace(  #186 (line in Coconut source)
            key, msg, False))))).  #187 (line in Coconut source)
        __bind__)(((lambda _coconut_lambda_arg_0: ([(modifyLocal(  #189 (line in Coconut source)
        lambda local: local._replace(traces=(*local.traces, Trace(msg, start, end)))  #190 (line in Coconut source)
        ).__fmap__(lambda _: x)) for  #191 (line in Coconut source)
        [x, start, end] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_traced)  #184 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def _timed_io(time: _coconut.typing.Callable[[], float], io: IO[_coconut_typevar_A_6]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_6, float, float])]:  #195 (line in Coconut source)
    return _coconut_tail_call_of(IO(time).__bind__)(lambda start: io.__fmap__(lambda x: (x, start, time())))  #196 (line in Coconut source)


# Exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed_io)  #195 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #202 (line in Coconut source)

@_coconut_tco  # (if the whole build stops, free is run at its end)  #208 (line in Coconut source)
def actionBracketEx(  #202 (line in Coconut source)
    on_success: bool,  #203 (line in Coconut source)
    alloc: IO[_coconut_typevar_A_7],  #204 (line in Coconut source)
    free: _coconut.typing.Callable[[_coconut_typevar_A_7], IO[T.Any]],  #205 (line in Coconut source)
    act: _coconut.typing.Callable[[_coconut_typevar_A_7], Action[_coconut_typevar_B_0]]  #206 (line in Coconut source)
    ) -> Action[_coconut_typevar_B_0]:  #207 (line in Coconut source)

    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #209 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #209 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #209 (line in Coconut source)
            x = _coconut_sentinel  #209 (line in Coconut source)
            key = _coconut_sentinel  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, key))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[0]  #209 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, key))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #209 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_match_temp_1[1]  #209 (line in Coconut source)
        if _coconut_match_kwargs:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, key))', _coconut_match_args, _coconut_match_kwargs)  #209 (line in Coconut source)
        x = _coconut_match_set_name_x  #209 (line in Coconut source)
        key = _coconut_match_set_name_key  #209 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #209 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, key))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
        return _coconut_tail_call_of((bind))(catchAction(act(x), lambda exc: (seqM)(withEnv(const(release(key))), throwAction(exc))),  #214 (line in Coconut source)
                (lambda y: (fmap)(  #216 (line in Coconut source)
                    const(y),  #217 (line in Coconut source)
                withEnv(const(release(key) if on_success else unprotect(key))))))  #216 (line in Coconut source)

    return _coconut_tail_call_of((bind))(withEnv(lambda env: mask(lambda _: (bind)(alloc,  #209 (line in Coconut source)
        (lambda x: (fmap)(lambda key: (x, key), runInternalState(register(free(x)), env.shared.cleanup)))))), (_coconut_lambda_1))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionBracketEx)  #202 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #223 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #223 (line in Coconut source)

@_coconut_tco  #230 (line in Coconut source)
def actionBracket(  #223 (line in Coconut source)
    alloc: IO[_coconut_typevar_A_8],  #224 (line in Coconut source)
    free: _coconut.typing.Callable[[_coconut_typevar_A_8], IO[T.Any]],  #225 (line in Coconut source)
    act: _coconut.typing.Callable[[_coconut_typevar_A_8], Action[_coconut_typevar_B_1]]  #226 (line in Coconut source)
    ) -> Action[_coconut_typevar_B_1]:  #227 (line in Coconut source)
    """
    actionBracket :: IO a -> (a -> IO b) -> (a -> Action c) -> Action c
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(actionBracketEx)(True, alloc, free, act)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionBracket)  #223 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #234 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def actionFinally(act: Action[_coconut_typevar_A_9], io: IO[T.Any]) -> Action[_coconut_typevar_A_9]:  #234 (line in Coconut source)
    """
    actionFinally :: Action a -> IO b -> Action a
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(actionBracket)(pure(()), const(io), const(act))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionFinally)  #234 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #241 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def actionOnException(act: Action[_coconut_typevar_A_10], io: IO[T.Any]) -> Action[_coconut_typevar_A_10]:  #241 (line in Coconut source)
    """
    actionOnException :: Action a -> IO b -> Action a
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(actionBracketEx)(False, pure(()), const(io), const(act))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionOnException)  #241 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def actionCatch(  #248 (line in Coconut source)
    act: Action[_coconut_typevar_A_11],  #249 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], Action[_coconut_typevar_A_11]],  #250 (line in Coconut source)
    exc_type: type[BaseException]=Exception  #251 (line in Coconut source)
    ) -> Action[_coconut_typevar_A_11]:  #252 (line in Coconut source)
    """
    actionCatch :: Exception e => Action a -> (e -> Action a) -> Action a
    -- catches exceptions of act itself, but not of what it needs, whose
    --  rules have failed for good
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(catchAction)(act, lambda exc: (  #258 (line in Coconut source)
        handler(exc)  #259 (line in Coconut source)
        if (isinstance)(exc, exc_type) and not (isinstance)(exc, ShakeException)  #260 (line in Coconut source)
        else throwAction(exc)))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionCatch)  #248 (line in Coconut source)


if TYPE_CHECKING:  #265 (line in Coconut source)
    _coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def actionRetry(n: int, act: Action[_coconut_typevar_A_12]) -> Action[_coconut_typevar_A_12]:  #265 (line in Coconut source)
        """
    actionRetry :: Int -> Action a -> Action a
    -- up to n tries
    """  #265 (line in Coconut source)

        if n <= 0:  #271 (line in Coconut source)
            return throwAction(  #271 (line in Coconut source)
                userError(f"actionRetry first argument must be positive, got {n}"))  #272 (line in Coconut source)
        if n == 1:  #274 (line in Coconut source)
            return act  #274 (line in Coconut source)
        return catchAction(act, lambda _: actionRetry(n - 1, act))  #275 (line in Coconut source)


# Waiting:


else:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    @_coconut_match_params('0 n, act', {"n": 'int'})  #265 (line in Coconut source)
    def actionRetry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)
        """
    actionRetry :: Int -> Action a -> Action a
    -- up to n tries
    """  #265 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #265 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #265 (line in Coconut source)
        if not _coconut_match_check_0:  #271 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #271 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_0 = True  #271 (line in Coconut source)
            if _coconut_match_check_0:  #271 (line in Coconut source)
                n = _coconut_match_set_name_n  #271 (line in Coconut source)
                if n <= 0:  #271 (line in Coconut source)

                    return _coconut_tail_call_of(throwAction)(  #271 (line in Coconut source)
                        userError(f"actionRetry first argument must be positive, got {n}"))  #272 (line in Coconut source)
                else:  #271 (line in Coconut source)
                    _coconut_match_check_0 = False  #271 (line in Coconut source)

        if not _coconut_match_check_0:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("act" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #274 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("act")  #274 (line in Coconut source)
                    _coconut_match_set_name_act = _coconut_match_temp_2  #274 (line in Coconut source)
                    if not _coconut_match_kwargs:  #274 (line in Coconut source)
                        _coconut_match_check_0 = True  #274 (line in Coconut source)
            if _coconut_match_check_0:  #274 (line in Coconut source)
                act = _coconut_match_set_name_act  #274 (line in Coconut source)

                return act  #274 (line in Coconut source)

        if not _coconut_match_check_0:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("act" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #275 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("act")  #275 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_3  #275 (line in Coconut source)
                _coconut_match_set_name_act = _coconut_match_temp_4  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_0 = True  #275 (line in Coconut source)
            if _coconut_match_check_0:  #275 (line in Coconut source)
                n = _coconut_match_set_name_n  #275 (line in Coconut source)
                act = _coconut_match_set_name_act  #275 (line in Coconut source)

                return _coconut_tail_call_of(catchAction)(act, lambda _: actionRetry(n - 1, act))  #275 (line in Coconut source)






        if _coconut_match_check_0 is False:  #265 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def actionRetry[A]', _coconut_match_args, _coconut_match_kwargs)  #265 (line in Coconut source)




_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #281 (line in Coconut source)
if TYPE_CHECKING:  #281 (line in Coconut source)
    class _coconut_data_fields_Fence(_coconut.typing.Tuple['IORef[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_13]):  #281 (line in Coconut source)
        __match_args__ = ('state',)  #281 (line in Coconut source)
        def __new__(cls, state: 'IORef[T.Any]') -> 'Fence[_coconut.typing.Any]':  #281 (line in Coconut source)
            raise _coconut.NotImplementedError()  #281 (line in Coconut source)
        @_coconut.property  #281 (line in Coconut source)
        def state(self) -> 'IORef[T.Any]':  #281 (line in Coconut source)
            raise _coconut.NotImplementedError()  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    class _coconut_data_fields_Fence(_coconut.NamedTuple("Fence", [("state", 'IORef[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_13]):  #281 (line in Coconut source)
        __slots__ = ()  #281 (line in Coconut source)
class Fence(_coconut_data_fields_Fence[_coconut_typevar_A_13], _coconut.typing.Generic[_coconut_typevar_A_13]):  #281 (line in Coconut source)
    """Something to wait for: what has to go on once there's a result, or the result."""  #282 (line in Coconut source)


    __slots__ = ()  #281 (line in Coconut source)
    _coconut_is_data = True  #281 (line in Coconut source)
    __match_args__ = ('state',)  #281 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #281 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #281 (line in Coconut source)
    def __eq__(self, other):  #281 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #281 (line in Coconut source)
    def __hash__(self):  #281 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #281 (line in Coconut source)
    if not TYPE_CHECKING:  #281 (line in Coconut source)
        state: IORef[T.Any]  #281 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #281 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #281 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #281 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #281 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #281 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state,) = _coconut.data_field_getters(1)  #281 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #281 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state',))  #281 (line in Coconut source)

_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #285 (line in Coconut source)

@_coconut_tco  #285 (line in Coconut source)
def newFence() -> IO[Fence[_coconut_typevar_A_14]]:  #285 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(Fence, newIORef(((), nothing)))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newFence)  #285 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def signalFence(fence: Fence[T.Any], result: Either[BaseException, T.Any]) -> IO[Unit]:  #288 (line in Coconut source)
    if TYPE_CHECKING:  #289 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((((), Just(result)), waiting)) for [waiting, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #289 (line in Coconut source)
    else:  #289 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #289 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_sentinel  #289 (line in Coconut source)
                waiting = _coconut_sentinel  #289 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #289 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #289 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #289 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((waiting, _))', _coconut_match_args, _coconut_match_kwargs)  #289 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #289 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #289 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((waiting, _))', _coconut_match_args, _coconut_match_kwargs)  #289 (line in Coconut source)
            _coconut_match_set_name_waiting = _coconut_match_temp_5[0]  #289 (line in Coconut source)
            if _coconut_match_kwargs:  #289 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((waiting, _))', _coconut_match_args, _coconut_match_kwargs)  #289 (line in Coconut source)
            waiting = _coconut_match_set_name_waiting  #289 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #289 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((waiting, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #289 (line in Coconut source)
            return (((), Just(result)), waiting)  #289 (line in Coconut source)

    return _coconut_tail_call_of((bind))(atomicModifyIORef(fence.state, (((lambda _coconut_lambda_arg_0: ([((((), Just(result)), waiting)) for [waiting, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2))), _coconut_lambda_partial(mapM_,  #289 (line in Coconut source)
        lambda go_on: go_on(result)))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signalFence)  #288 (line in Coconut source)


def _requeue(  #294 (line in Coconut source)
    env: Env,  #295 (line in Coconut source)
    resume: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]) -> (  #296 (line in Coconut source)
    _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]):  #297 (line in Coconut source)
    return lambda result: addPool(  #298 (line in Coconut source)
        PoolResume if result else PoolException, env.shared.pool, resume(result))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_requeue)  #294 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def waitFence(fence: Fence[_coconut_typevar_A_15]) -> Action[_coconut_typevar_A_15]:  #303 (line in Coconut source)
    """The fence's result, for which nothing else has to wait."""  #304 (line in Coconut source)
    return _coconut_tail_call_of(capture)(  #305 (line in Coconut source)
        lambda env, resume:  #306 (line in Coconut source)
        (bind)(  #308 (line in Coconut source)
        atomicModifyIORef(  #306 (line in Coconut source)
            fence.state, _coconut_partial(_joining, _requeue(env, resume))),  #307 (line in Coconut source)
        ident))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitFence)  #303 (line in Coconut source)


if TYPE_CHECKING:  #312 (line in Coconut source)
    def _joining(go_on: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]], state: T.Any) -> (_coconut.typing.Tuple[T.Any, IO[Unit]]):  #312 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #312 (line in Coconut source)
            if _coconut.isinstance(state, _coconut.tuple) and _coconut.len(state) == 2:  #312 (line in Coconut source)
                pass  #312 (line in Coconut source)
            else:  #312 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(state, state if not _coconut.isinstance(state, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #312 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.abc.Sequence) and not _coconut.isinstance(state, (_coconut.str, _coconut.bytes)) and _coconut.len(state) == 2 and _coconut.bool():  #317 (line in Coconut source)
            _coconut_case_item_0 = state[1]  # pyright: ignore[reportGeneralTypeIssues]  #317 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #317 (line in Coconut source)
            result = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #317 (line in Coconut source)
            _coconut_case_state_0 = state  #317 (line in Coconut source)
            return (_coconut_case_state_0, go_on(result))  #317 (line in Coconut source)
        if _coconut.isinstance(state, _coconut.abc.Sequence) and not _coconut.isinstance(state, (_coconut.str, _coconut.bytes)) and _coconut.len(state) == 2:  #318 (line in Coconut source)
            none = _coconut_sentinel  #318 (line in Coconut source)
            waiting = state[0]  # pyright: ignore[reportGeneralTypeIssues]  #318 (line in Coconut source)
            return (((*waiting, go_on), none), pure(()))  #318 (line in Coconut source)


        raise _coconut.NotImplementedError  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    @_coconut_match_params('0 go_on, state', {"go_on": '_coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]', "state": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, IO[Unit]])'})  #312 (line in Coconut source)
    def _joining(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #312 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #312 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #312 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #312 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #312 (line in Coconut source)
        if not _coconut_match_check_1:  #317 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #317 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("go_on" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)):  #317 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("go_on")  #317 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #317 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #317 (line in Coconut source)
                    _coconut_match_set_name_go_on = _coconut_match_temp_6  #317 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_7  #317 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7[1]  #317 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Just):  #317 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #317 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_9[0]  #317 (line in Coconut source)
                            if not _coconut_match_kwargs:  #317 (line in Coconut source)
                                _coconut_match_check_1 = True  #317 (line in Coconut source)
            if _coconut_match_check_1:  #317 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #317 (line in Coconut source)
                state = _coconut_match_set_name_state  #317 (line in Coconut source)
                result = _coconut_match_set_name_result  #317 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #317 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(go_on, (_, Just(result)) as state)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #317 (line in Coconut source)

                return (state, go_on(result))  #317 (line in Coconut source)

        if not _coconut_match_check_1:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("go_on" not in _coconut_match_kwargs):  #318 (line in Coconut source)
                _coconut_match_set_name_go_on = _coconut_match_args[0]  #318 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #318 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #318 (line in Coconut source)
                    _coconut_match_set_name_waiting = _coconut_match_temp_10[0]  #318 (line in Coconut source)
                    _coconut_match_set_name_none = _coconut_match_temp_10[1]  #318 (line in Coconut source)
                    if not _coconut_match_kwargs:  #318 (line in Coconut source)
                        _coconut_match_check_1 = True  #318 (line in Coconut source)
            if _coconut_match_check_1:  #318 (line in Coconut source)
                go_on = _coconut_match_set_name_go_on  #318 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #318 (line in Coconut source)
                none = _coconut_match_set_name_none  #318 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #318 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(go_on, (waiting, none))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #318 (line in Coconut source)

                return (((*waiting, go_on), none), pure(()))  #318 (line in Coconut source)



        if _coconut_match_check_1 is False:  #312 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _joining', _coconut_match_args, _coconut_match_kwargs)  #312 (line in Coconut source)




@_coconut_tco  #321 (line in Coconut source)
def requeue(priority: PoolPriority) -> Action[Unit]:  #321 (line in Coconut source)
    """Lets other jobs on the pool go first, if they're more urgent."""  #322 (line in Coconut source)
    return _coconut_tail_call_of(timed)(  #323 (line in Coconut source)
        capture(lambda env, resume: addPool(priority, env.shared.pool, resume(Right(())))))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requeue)  #321 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def reschedule(priority: float) -> Action[Unit]:  #328 (line in Coconut source)
    """
    reschedule :: Double -> Action ()
    -- lets everything else go first, except for what's rescheduled with a
    --  lower priority. For an action that takes long, but that nothing else
    --  waits for.
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(requeue)(PoolDeprioritize(-priority))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reschedule)  #328 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #338 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def unsafeExtraThread(act: Action[_coconut_typevar_A_16]) -> Action[_coconut_typevar_A_16]:  #338 (line in Coconut source)
    """
    unsafeExtraThread :: Action a -> Action a
    -- runs act, which doesn't count towards shakeThreads, for something that
    --  mostly waits
    """  #343 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withEnv(lambda env: increasePool(env.shared.pool)), (lambda stop: ((bind)(  #344 (line in Coconut source)
        tryAction(blockApply("Within unsafeExtraThread", act)),  #345 (line in Coconut source)
            (lambda result: (seqM)((seqM)(withEnv(const(stop)), requeue(PoolResume)), either(  #347 (line in Coconut source)
                throwAction, pure, result)))))))  #348 (line in Coconut source)


# Running many actions at once:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeExtraThread)  #338 (line in Coconut source)


class _Parts(_coconut.NamedTuple("_Parts", [("left", 'int'), ("results", 'T.Any'), ("failed", 'bool')])):  #357 (line in Coconut source)
    """How many haven't finished, and what the others gave."""  #358 (line in Coconut source)


    __slots__ = ()  #357 (line in Coconut source)
    _coconut_is_data = True  #357 (line in Coconut source)
    __match_args__ = ('left', 'results', 'failed')  #357 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #357 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #357 (line in Coconut source)
    def __eq__(self, other):  #357 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #357 (line in Coconut source)
    def __hash__(self):  #357 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #357 (line in Coconut source)
    if not TYPE_CHECKING:  #357 (line in Coconut source)
        left: int  #357 (line in Coconut source)
        results: T.Any  #357 (line in Coconut source)
        failed: bool  #357 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #357 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #357 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #357 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #357 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #357 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, results, failed,) = _coconut.data_field_getters(3)  #357 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #357 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'results', 'failed'))  #357 (line in Coconut source)

_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #366 (line in Coconut source)
def parallel(acts: _coconut.typing.Iterable[Action[_coconut_typevar_A_17]]) -> Action[T.List[_coconut_typevar_A_17]]:  #361 (line in Coconut source)
    """
    parallel :: [Action a] -> Action [a]
    -- runs actions at the same time, if there are enough threads. Needing many
    --  things at once with need or apply is better where it's possible.
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(_parallel)(list(acts))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #361 (line in Coconut source)


if TYPE_CHECKING:  #370 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    def _parallel(acts: T.List[Action[T.Any]]) -> Action[T.List[T.Any]]:  #370 (line in Coconut source)

        if _coconut.isinstance(acts, _coconut.abc.Sequence) and _coconut.len(acts) == 0:  #372 (line in Coconut source)
            return pure([])  #372 (line in Coconut source)
        if _coconut.isinstance(acts, _coconut.abc.Sequence) and _coconut.len(acts) == 1:  #373 (line in Coconut source)
            _coconut_case_act_0 = acts[0]  # pyright: ignore[reportGeneralTypeIssues]  #373 (line in Coconut source)
            return (fmap)(lambda x: [x,], _coconut_case_act_0)  #373 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                env = parts = resume = _coconut.typing.cast(_coconut.typing.Any, None)  #374 (line in Coconut source)
            else:  #374 (line in Coconut source)
                try: env = _coconut_lambda_locals_0['env'] if 'env' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #374 (line in Coconut source)
                except _coconut.NameError: pass  #374 (line in Coconut source)
                try: parts = _coconut_lambda_locals_0['parts'] if 'parts' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #374 (line in Coconut source)
                except _coconut.NameError: pass  #374 (line in Coconut source)
                try: resume = _coconut_lambda_locals_0['resume'] if 'resume' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #374 (line in Coconut source)
                except _coconut.NameError: pass  #374 (line in Coconut source)
            if TYPE_CHECKING:  #374 (line in Coconut source)
                _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #378 (line in Coconut source)
            else:  #374 (line in Coconut source)
                @_coconut_tco  #374 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #374 (line in Coconut source)
                def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)
                    if TYPE_CHECKING:  #374 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #374 (line in Coconut source)
                        _coconut_match_set_name_act = _coconut_sentinel  #374 (line in Coconut source)
                        i = _coconut_sentinel  #374 (line in Coconut source)
                        act = _coconut_sentinel  #374 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #374 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((i, act))', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #374 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #374 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((i, act))', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_11[0]  #374 (line in Coconut source)
                    _coconut_match_set_name_act = _coconut_match_temp_11[1]  #374 (line in Coconut source)
                    if _coconut_match_kwargs:  #374 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((i, act))', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
                    i = _coconut_match_set_name_i  #374 (line in Coconut source)
                    act = _coconut_match_set_name_act  #374 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #374 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, act))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #374 (line in Coconut source)
                    return _coconut_tail_call_of(_start_part)(env, parts, i, act, _requeue(env, resume))  #378 (line in Coconut source)

            return _coconut_lambda_3  #374 (line in Coconut source)
        return (bind)(  #374 (line in Coconut source)
            timed(capture(lambda env, resume: (bind)(newIORef(_Parts(len(acts), frozendict(), False)),  #376 (line in Coconut source)
            (lambda parts: mapM_(  #377 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: env, lambda: parts, lambda: resume, ))))),  #378 (line in Coconut source)
                enumerate(acts)))))),  #379 (line in Coconut source)
            (lambda results:  #381 (line in Coconut source)
            ((seqM)(  #383 (line in Coconut source)
            modifyLocal(lambda root: mergeLocals(root, [results[i][1] for i in range(len(acts))])),  #382 (line in Coconut source)
            pure([results[i][0] for i in range(len(acts))])))))  #383 (line in Coconut source)


else:  #370 (line in Coconut source)
    @_coconut_tco  #370 (line in Coconut source)
    @_coconut_match_params('0 acts', {"acts": 'T.List[Action[T.Any]]', "return": 'Action[T.List[T.Any]]'})  #370 (line in Coconut source)
    def _parallel(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #370 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #370 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #370 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #370 (line in Coconut source)
        if not _coconut_match_check_2:  #372 (line in Coconut source)
            if _coconut_match_args_len == 1:  #372 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #372 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 0):  #372 (line in Coconut source)
                    if not _coconut_match_kwargs:  #372 (line in Coconut source)
                        _coconut_match_check_2 = True  #372 (line in Coconut source)
            if _coconut_match_check_2:  #372 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #372 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #372 (line in Coconut source)

                return _coconut_tail_call_of(pure)([])  #372 (line in Coconut source)

        if not _coconut_match_check_2:  #373 (line in Coconut source)
            if _coconut_match_args_len == 1:  #373 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #373 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 1):  #373 (line in Coconut source)
                    _coconut_match_set_name_act = _coconut_match_temp_13[0]  #373 (line in Coconut source)
                    if not _coconut_match_kwargs:  #373 (line in Coconut source)
                        _coconut_match_check_2 = True  #373 (line in Coconut source)
            if _coconut_match_check_2:  #373 (line in Coconut source)
                act = _coconut_match_set_name_act  #373 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #373 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([act])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #373 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda x: [x,], act)  #373 (line in Coconut source)

        if not _coconut_match_check_2:  #374 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("acts" in _coconut_match_kwargs)):  #374 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("acts")  #374 (line in Coconut source)
                _coconut_match_set_name_acts = _coconut_match_temp_14  #374 (line in Coconut source)
                if not _coconut_match_kwargs:  #374 (line in Coconut source)
                    _coconut_match_check_2 = True  #374 (line in Coconut source)
            if _coconut_match_check_2:  #374 (line in Coconut source)
                acts = _coconut_match_set_name_acts  #374 (line in Coconut source)

                def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #374 (line in Coconut source)
                    if TYPE_CHECKING:  #374 (line in Coconut source)
                        env = parts = resume = _coconut.typing.cast(_coconut.typing.Any, None)  #374 (line in Coconut source)
                    else:  #374 (line in Coconut source)
                        try: env = _coconut_lambda_locals_0['env'] if 'env' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #374 (line in Coconut source)
                        except _coconut.NameError: pass  #374 (line in Coconut source)
                        try: parts = _coconut_lambda_locals_0['parts'] if 'parts' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #374 (line in Coconut source)
                        except _coconut.NameError: pass  #374 (line in Coconut source)
                        try: resume = _coconut_lambda_locals_0['resume'] if 'resume' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[2]()  #374 (line in Coconut source)
                        except _coconut.NameError: pass  #374 (line in Coconut source)
                    if TYPE_CHECKING:  #374 (line in Coconut source)
                        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #378 (line in Coconut source)
                    else:  #374 (line in Coconut source)
                        @_coconut_tco  #374 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #374 (line in Coconut source)
                        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)
                            if TYPE_CHECKING:  #374 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_sentinel  #374 (line in Coconut source)
                                _coconut_match_set_name_act = _coconut_sentinel  #374 (line in Coconut source)
                                i = _coconut_sentinel  #374 (line in Coconut source)
                                act = _coconut_sentinel  #374 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #374 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((i, act))', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_args[0]  #374 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #374 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((i, act))', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_match_temp_11[0]  #374 (line in Coconut source)
                            _coconut_match_set_name_act = _coconut_match_temp_11[1]  #374 (line in Coconut source)
                            if _coconut_match_kwargs:  #374 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((i, act))', _coconut_match_args, _coconut_match_kwargs)  #374 (line in Coconut source)
                            i = _coconut_match_set_name_i  #374 (line in Coconut source)
                            act = _coconut_match_set_name_act  #374 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #374 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, act))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #374 (line in Coconut source)
                            return _coconut_tail_call_of(_start_part)(env, parts, i, act, _requeue(env, resume))  #378 (line in Coconut source)

                    return _coconut_lambda_3  #374 (line in Coconut source)
                return _coconut_tail_call_of((bind))(  #381 (line in Coconut source)
                    timed(capture(lambda env, resume: (bind)(newIORef(_Parts(len(acts), frozendict(), False)),  #376 (line in Coconut source)
                    (lambda parts: mapM_(  #377 (line in Coconut source)
                        (((lambda _coconut_lambda_arg_0: ([(_start_part(env, parts, i, act, _requeue(env, resume))) for [i, act] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: env, lambda: parts, lambda: resume, ))))),  #378 (line in Coconut source)
                        enumerate(acts)))))),  #379 (line in Coconut source)
                    (lambda results:  #381 (line in Coconut source)
                    ((seqM)(  #383 (line in Coconut source)
                    modifyLocal(lambda root: mergeLocals(root, [results[i][1] for i in range(len(acts))])),  #382 (line in Coconut source)
                    pure([results[i][0] for i in range(len(acts))])))))  #383 (line in Coconut source)



        if _coconut_match_check_2 is False:  #370 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parallel', _coconut_match_args, _coconut_match_kwargs)  #370 (line in Coconut source)




@_coconut_tco  #387 (line in Coconut source)
def _start_part(  #387 (line in Coconut source)
    env: Env,  #388 (line in Coconut source)
    parts: IORef[_Parts],  #389 (line in Coconut source)
    i: int,  #390 (line in Coconut source)
    act: Action[T.Any],  #391 (line in Coconut source)
    done: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]  #392 (line in Coconut source)
    ) -> IO[Unit]:  #393 (line in Coconut source)
    return _coconut_tail_call_of(addPool)(PoolResume, env.shared.pool, (bind)(readIORef(parts),  #394 (line in Coconut source)
        (lambda state: pure(()) if state.failed  #395 (line in Coconut source)
        else runAction(newLocal(env), measured(act), lambda result:  #396 (line in Coconut source)
            ((bind)(atomicModifyIORef(parts, _coconut_partial(_part_done, i, result, done)), ident))))))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_part)  #387 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #402 (line in Coconut source)

@_coconut_tco  #406 (line in Coconut source)
def measured(act: Action[_coconut_typevar_A_18]) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_18, Local])]:  #402 (line in Coconut source)
    """
    act's result, and what it did, with a negative discount for its own time:
    something else that waited for it, which discounted all of that, adds this.
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of((bind))(withEnv(lambda env: IO(env.shared.time)),  #407 (line in Coconut source)
        (lambda start: (bind)(act, (lambda x: (bind)(getEnv, (lambda env: getLocal(  #408 (line in Coconut source)
            lambda local: (  #409 (line in Coconut source)
                x, local._replace(discount=local.discount - (env.shared.time() - start))))))))))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(measured)  #402 (line in Coconut source)


if TYPE_CHECKING:  #416 (line in Coconut source)
    def _part_done(i: int, result: Either[BaseException, T.Any], done: _coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]], parts: _Parts) -> (_coconut.typing.Tuple[_Parts, IO[Unit]]):  #416 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #416 (line in Coconut source)
            if _coconut.isinstance(parts, _Parts):  #416 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = parts[2]  #416 (line in Coconut source)
                if _coconut_exhaustiveness_field_0 is True:  #416 (line in Coconut source)
                    pass  #416 (line in Coconut source)
                else:  #416 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #416 (line in Coconut source)
                    if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #416 (line in Coconut source)
                        pass  #416 (line in Coconut source)
                    else:  #416 (line in Coconut source)
                        _coconut.match_must_be_total(result)  #416 (line in Coconut source)
            else:  #416 (line in Coconut source)
                _coconut.match_unhandled(parts)  #416 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #416 (line in Coconut source)
                    pass  #416 (line in Coconut source)
                else:  #416 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #416 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #427 (line in Coconut source)
        if _coconut.isinstance(parts, _Parts) and _coconut.isinstance(parts.failed, _coconut.bool) and parts.failed is True:  #423 (line in Coconut source)
            _coconut_case_parts_0 = parts  #423 (line in Coconut source)
            return (_coconut_case_parts_0, pure(()))  #423 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #424 (line in Coconut source)
            failure = result  #425 (line in Coconut source)
            return (parts._replace(failed=True), done(failure))  #425 (line in Coconut source)
        _coconut_case_item_1 = result  #427 (line in Coconut source)
        if _coconut.isinstance(parts, _Parts) and _coconut.bool():  #427 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #427 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #427 (line in Coconut source)
            left = parts.left  #427 (line in Coconut source)
            results = parts.results  #427 (line in Coconut source)
            _coconut_where_now_0 = results | {i: x}  #431 (line in Coconut source)


            return (  #428 (line in Coconut source)
                _Parts(left - 1, _coconut_where_now_0, False), done(Right(_coconut_where_now_0)) if left == 1 else pure(()))  #429 (line in Coconut source)

        raise _coconut.NotImplementedError  #416 (line in Coconut source)
else:  #416 (line in Coconut source)
    @_coconut_match_params('2 i, result, done, parts', {"i": 'int', "result": 'Either[BaseException, T.Any]', "done": '_coconut.typing.Callable[[Either[BaseException, T.Any]], IO[Unit]]', "parts": '_Parts', "return": '(_coconut.typing.Tuple[_Parts, IO[Unit]])'})  #416 (line in Coconut source)
    def _part_done(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #416 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #416 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #416 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #416 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #416 (line in Coconut source)
        if not _coconut_match_check_3:  #423 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #423 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("parts" in _coconut_match_kwargs)):  #423 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("parts")  #423 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _Parts):  #423 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_15  #423 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Parts and _coconut.len(_coconut_match_temp_15) == 3 else _coconut_match_data_fields(_coconut_match_temp_15, _Parts, '_Parts', 3)  #423 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[2] is True):  #423 (line in Coconut source)
                        if not _coconut_match_kwargs:  #423 (line in Coconut source)
                            _coconut_match_check_3 = True  #423 (line in Coconut source)
            if _coconut_match_check_3:  #423 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #423 (line in Coconut source)

                return (parts, pure(()))  #423 (line in Coconut source)

        if not _coconut_match_check_3:  #424 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #424 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("failure" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("parts" in _coconut_match_kwargs)):  #424 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("failure")  #424 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #424 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("parts")  #424 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Left):  #424 (line in Coconut source)
                    _coconut_match_set_name_failure = _coconut_match_temp_17  #424 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #424 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_18  #424 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_19  #424 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #424 (line in Coconut source)
                        if not _coconut_match_kwargs:  #424 (line in Coconut source)
                            _coconut_match_check_3 = True  #424 (line in Coconut source)
            if _coconut_match_check_3:  #424 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #424 (line in Coconut source)
                done = _coconut_match_set_name_done  #424 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #424 (line in Coconut source)

                return (parts._replace(failed=True), done(failure))  #425 (line in Coconut source)

        if not _coconut_match_check_3:  #427 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #427 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("i" not in _coconut_match_kwargs) and ("done" not in _coconut_match_kwargs):  #427 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_args[0]  #427 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #427 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[2]  #427 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3]  #427 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_21, Right)) and (_coconut.isinstance(_coconut_match_temp_22, _Parts)):  #427 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, Right, 'Right', 1)  # type: _coconut_matched_fields  #427 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Parts and _coconut.len(_coconut_match_temp_22) == 3 else _coconut_match_data_fields(_coconut_match_temp_22, _Parts, '_Parts', 3)  #427 (line in Coconut source)
                    if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #427 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_23[0]  #427 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_24[0]  #427 (line in Coconut source)
                        _coconut_match_set_name_results = _coconut_match_temp_24[1]  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_3 = True  #427 (line in Coconut source)
            if _coconut_match_check_3:  #427 (line in Coconut source)
                i = _coconut_match_set_name_i  #427 (line in Coconut source)
                x = _coconut_match_set_name_x  #427 (line in Coconut source)
                done = _coconut_match_set_name_done  #427 (line in Coconut source)
                left = _coconut_match_set_name_left  #427 (line in Coconut source)
                results = _coconut_match_set_name_results  #427 (line in Coconut source)

                _coconut_where_now_0 = results | {i: x}  #431 (line in Coconut source)


                return (_Parts(left - 1, _coconut_where_now_0, False), done(Right(_coconut_where_now_0)) if left == 1 else pure(()))  #429 (line in Coconut source)


        if _coconut_match_check_3 is False:  #416 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _part_done', _coconut_match_args, _coconut_match_kwargs)  #416 (line in Coconut source)




_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #434 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #434 (line in Coconut source)

@_coconut_tco  #437 (line in Coconut source)
def forP(xs: _coconut.typing.Iterable[_coconut_typevar_A_19], func: _coconut.typing.Callable[[_coconut_typevar_A_19], Action[_coconut_typevar_B_2]]) -> Action[T.List[_coconut_typevar_B_2]]:  #434 (line in Coconut source)
    """
    forP :: [a] -> (a -> Action b) -> Action [b]
    """  #437 (line in Coconut source)
    return _coconut_tail_call_of(parallel)(map(func, xs))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forP)  #434 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #441 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #441 (line in Coconut source)

@_coconut_tco  #444 (line in Coconut source)
def par(left: Action[_coconut_typevar_A_20], right: Action[_coconut_typevar_B_3]) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_B_3])]:  #441 (line in Coconut source)
    """
    par :: Action a -> Action b -> Action (a, b)
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(tuple, parallel(T.cast(T.List[Action[T.Any]], [left, right])))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(par)  #441 (line in Coconut source)


class _Batched(_coconut.NamedTuple("_Batched", [("item", 'T.Any'), ("env", 'Env'), ("fence", 'Fence[T.Any]')])):  #448 (line in Coconut source)
    """Something in a batch that hasn't started."""  #449 (line in Coconut source)


    __slots__ = ()  #448 (line in Coconut source)
    _coconut_is_data = True  #448 (line in Coconut source)
    __match_args__ = ('item', 'env', 'fence')  #448 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #448 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #448 (line in Coconut source)
    def __eq__(self, other):  #448 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #448 (line in Coconut source)
    def __hash__(self):  #448 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #448 (line in Coconut source)
    if not TYPE_CHECKING:  #448 (line in Coconut source)
        item: T.Any  #448 (line in Coconut source)
        env: Env  #448 (line in Coconut source)
        fence: Fence[T.Any]  #448 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #448 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #448 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #448 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #448 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #448 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (item, env, fence,) = _coconut.data_field_getters(3)  #448 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #448 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('item', 'env', 'fence'))  #448 (line in Coconut source)

_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #452 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #452 (line in Coconut source)

@_coconut_tco  #462 (line in Coconut source)
def batch(  #452 (line in Coconut source)
    most: int,  #453 (line in Coconut source)
    pred: _coconut.typing.Callable[[_coconut.typing.Callable[[_coconut_typevar_A_21], Action[T.Any]]], Rules[T.Any]],  #454 (line in Coconut source)
    one: _coconut.typing.Callable[[_coconut_typevar_A_21], Action[_coconut_typevar_B_4]],  #455 (line in Coconut source)
    many: _coconut.typing.Callable[[T.List[_coconut_typevar_B_4]], Action[T.Any]]  #456 (line in Coconut source)
    ) -> Rules[Unit]:  #457 (line in Coconut source)
    """
    batch :: Int -> ((a -> Action ()) -> Rules ()) -> (a -> Action b) -> ([b] -> Action ()) -> Rules ()
    -- rules for up to most things at once: pred adds a rule given what to do,
    --  one is run for each, and many with what one gave for some of them
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(_batch)(most, pred, one, many)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(batch)  #452 (line in Coconut source)


if TYPE_CHECKING:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    def _batch(most: int, pred: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Action[T.Any]]], Rules[T.Any]], one: _coconut.typing.Callable[[T.Any], Action[T.Any]], many: _coconut.typing.Callable[[T.Any], Action[T.Any]]) -> Rules[Unit]:  #466 (line in Coconut source)

        if most <= 0:  #473 (line in Coconut source)
            return error(  #473 (line in Coconut source)
                f"Can't call batchable with <= 0, you used {most}")  #474 (line in Coconut source)
        if most == 1:  #476 (line in Coconut source)
            return pred(lambda x: (bind)(one(x), (lambda y: many([y,]))))  #476 (line in Coconut source)
        return (bind)(rulesIO(newIORef(())),  #477 (line in Coconut source)
            (lambda todo: pred(lambda x: (bind)(one(x), _coconut_partial(_batch_item, most, todo, many)))))  #478 (line in Coconut source)


else:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    @_coconut_match_params('0 most, pred, one, many', {"most": 'int', "pred": '_coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Action[T.Any]]], Rules[T.Any]]', "one": '_coconut.typing.Callable[[T.Any], Action[T.Any]]', "many": '_coconut.typing.Callable[[T.Any], Action[T.Any]]', "return": 'Rules[Unit]'})  #466 (line in Coconut source)
    def _batch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #466 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #466 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #466 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #466 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #466 (line in Coconut source)
        if not _coconut_match_check_4:  #473 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("most" not in _coconut_match_kwargs):  #473 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_args[0]  #473 (line in Coconut source)
                if not _coconut_match_kwargs:  #473 (line in Coconut source)
                    _coconut_match_check_4 = True  #473 (line in Coconut source)
            if _coconut_match_check_4:  #473 (line in Coconut source)
                most = _coconut_match_set_name_most  #473 (line in Coconut source)
                if most <= 0:  #473 (line in Coconut source)

                    return _coconut_tail_call_of(error)(  #473 (line in Coconut source)
                        f"Can't call batchable with <= 0, you used {most}")  #474 (line in Coconut source)
                else:  #473 (line in Coconut source)
                    _coconut_match_check_4 = False  #473 (line in Coconut source)

        if not _coconut_match_check_4:  #476 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #476 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("many" in _coconut_match_kwargs)):  #476 (line in Coconut source)
                if _coconut_match_args[0] == 1:  #476 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pred")  #476 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("one")  #476 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("many")  #476 (line in Coconut source)
                    _coconut_match_set_name_pred = _coconut_match_temp_25  #476 (line in Coconut source)
                    _coconut_match_set_name_one = _coconut_match_temp_26  #476 (line in Coconut source)
                    _coconut_match_set_name_many = _coconut_match_temp_27  #476 (line in Coconut source)
                    if not _coconut_match_kwargs:  #476 (line in Coconut source)
                        _coconut_match_check_4 = True  #476 (line in Coconut source)
            if _coconut_match_check_4:  #476 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #476 (line in Coconut source)
                one = _coconut_match_set_name_one  #476 (line in Coconut source)
                many = _coconut_match_set_name_many  #476 (line in Coconut source)

                return _coconut_tail_call_of(pred)(lambda x: (bind)(one(x), (lambda y: many([y,]))))  #476 (line in Coconut source)

        if not _coconut_match_check_4:  #477 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #477 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("most" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("one" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("many" in _coconut_match_kwargs)):  #477 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("most")  #477 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pred")  #477 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("one")  #477 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("many")  #477 (line in Coconut source)
                _coconut_match_set_name_most = _coconut_match_temp_28  #477 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_29  #477 (line in Coconut source)
                _coconut_match_set_name_one = _coconut_match_temp_30  #477 (line in Coconut source)
                _coconut_match_set_name_many = _coconut_match_temp_31  #477 (line in Coconut source)
                if not _coconut_match_kwargs:  #477 (line in Coconut source)
                    _coconut_match_check_4 = True  #477 (line in Coconut source)
            if _coconut_match_check_4:  #477 (line in Coconut source)
                most = _coconut_match_set_name_most  #477 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #477 (line in Coconut source)
                one = _coconut_match_set_name_one  #477 (line in Coconut source)
                many = _coconut_match_set_name_many  #477 (line in Coconut source)

                return _coconut_tail_call_of((bind))(rulesIO(newIORef(())),  #477 (line in Coconut source)
                    (lambda todo: pred(lambda x: (bind)(one(x), _coconut_partial(_batch_item, most, todo, many)))))  #478 (line in Coconut source)



        if _coconut_match_check_4 is False:  #466 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _batch', _coconut_match_args, _coconut_match_kwargs)  #466 (line in Coconut source)




_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #482 (line in Coconut source)

@_coconut_tco  #483 (line in Coconut source)
def rulesIO(io: IO[_coconut_typevar_A_22]) -> Rules[_coconut_typevar_A_22]:  #482 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda _: io)  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rulesIO)  #482 (line in Coconut source)


if TYPE_CHECKING:  #486 (line in Coconut source)
    _Todo = _coconut.TypeAliasType("_Todo", 'IORef[T.Tuple[_Batched, ...]]')  # type: _coconut.typing.TypeAlias  #486 (line in Coconut source)
else:  #486 (line in Coconut source)
    _Todo = _coconut_type_alias('_Todo', 'IORef[T.Tuple[_Batched, ...]]', _coconut.globals())  #486 (line in Coconut source)



@_coconut_tco  #489 (line in Coconut source)
def _batch_item(  #489 (line in Coconut source)
    most: int,  #490 (line in Coconut source)
    todo: _Todo,  #491 (line in Coconut source)
    many: _coconut.typing.Callable[[T.Any], Action[T.Any]],  #492 (line in Coconut source)
    item: T.Any  #493 (line in Coconut source)
    ) -> Action[Unit]:  #494 (line in Coconut source)
    # (the first one starts a batch, but only once there's nothing else to do)
    return _coconut_tail_call_of((bind))(timed((bind)(withEnv(lambda env:  #496 (line in Coconut source)
        (bind)(  #498 (line in Coconut source)
        newFence(), (lambda fence:  #496 (line in Coconut source)
        (seqM)((bind)(  #498 (line in Coconut source)
        atomicModifyIORef(  #496 (line in Coconut source)
        todo, lambda waiting: ((*waiting, _Batched(item, env, fence)), len(waiting) + 1)),  #497 (line in Coconut source)
        (lambda size: _start_batch(most, todo, many, env, size == most, size == 1))), pure(fence))))), waitFence)),  #498 (line in Coconut source)
        (lambda local: modifyLocal(lambda root: mergeLocals(root, [local,]))))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_batch_item)  #489 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def _start_batch(  #503 (line in Coconut source)
    most: int,  #504 (line in Coconut source)
    todo: _Todo,  #505 (line in Coconut source)
    many: _coconut.typing.Callable[[T.Any], Action[T.Any]],  #506 (line in Coconut source)
    env: Env,  #507 (line in Coconut source)
    full: bool,  #508 (line in Coconut source)
    some: bool  #509 (line in Coconut source)
    ) -> IO[Unit]:  #510 (line in Coconut source)
    if full or some:  #517 (line in Coconut source)
        return _coconut_tail_call_of(addPool)(  #512 (line in Coconut source)
                PoolResume if full else PoolBatch,  #513 (line in Coconut source)
                env.shared.pool,  #514 (line in Coconut source)
                _run_batch(most, todo, many))  #515 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_batch)  #503 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def _run_batch(most: int, todo: _Todo, many: _coconut.typing.Callable[[T.Any], Action[T.Any]]) -> IO[Unit]:  #522 (line in Coconut source)
    @_coconut_tco  #523 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #523 (line in Coconut source)
    def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #523 (line in Coconut source)
        if TYPE_CHECKING:  #523 (line in Coconut source)
            _coconut_match_set_name_now = _coconut_sentinel  #523 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #523 (line in Coconut source)
            now = _coconut_sentinel  #523 (line in Coconut source)
            left = _coconut_sentinel  #523 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #524 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #523 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #523 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((now, left))', _coconut_match_args, _coconut_match_kwargs)  #523 (line in Coconut source)
        _coconut_match_temp_32 = _coconut_match_args[0]  #523 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2)):  #523 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((now, left))', _coconut_match_args, _coconut_match_kwargs)  #523 (line in Coconut source)
        _coconut_match_set_name_now = _coconut_match_temp_32[0]  #523 (line in Coconut source)
        _coconut_match_set_name_left = _coconut_match_temp_32[1]  #523 (line in Coconut source)
        if _coconut_match_kwargs:  #523 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((now, left))', _coconut_match_args, _coconut_match_kwargs)  #523 (line in Coconut source)
        now = _coconut_match_set_name_now  #523 (line in Coconut source)
        left = _coconut_match_set_name_left  #523 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #523 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((now, left))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #523 (line in Coconut source)
        if not now:  #524 (line in Coconut source)
            return _coconut_tail_call_of(pure)(())  #524 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(_start_batch(most, todo, many, now[0].env, left >= most, left >= 1), runAction(  #525 (line in Coconut source)
                newLocal(now[0].env),  #526 (line in Coconut source)
                measured(many([batched.item for batched in now])),  #527 (line in Coconut source)
                lambda result: mapM_((  #528 (line in Coconut source)
                        lambda batched: signalFence(  #530 (line in Coconut source)
                            batched.fence, _shared_result(len(now), result))),  #531 (line in Coconut source)
                    now)))  #534 (line in Coconut source)

    return _coconut_tail_call_of((bind))(atomicModifyIORef(todo, lambda waiting: (waiting[most:], (waiting[:most], len(waiting[most:])))), (_coconut_lambda_4))  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_batch)  #522 (line in Coconut source)


if TYPE_CHECKING:  #540 (line in Coconut source)
    @_coconut_tco  #540 (line in Coconut source)
    def _shared_result(size: int, result: Either[BaseException, (_coconut.typing.Tuple[T.Any, Local])]) -> Either[BaseException, Local]:  #540 (line in Coconut source)
        # (each of them took an equal part of the time)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #546 (line in Coconut source)
        if _coconut.isinstance(result, Right) and _coconut.bool():  #546 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #546 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #546 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #546 (line in Coconut source)
            local = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #546 (line in Coconut source)
            return Right(local._replace(discount=local.discount / size))  #546 (line in Coconut source)
        failure = result  #547 (line in Coconut source)
        return T.cast(T.Any, failure)  #547 (line in Coconut source)


else:  #540 (line in Coconut source)
    @_coconut_tco  #540 (line in Coconut source)
    @_coconut_match_params('2 size, result', {"size": 'int', "result": 'Either[BaseException, (_coconut.typing.Tuple[T.Any, Local])]', "return": 'Either[BaseException, Local]'})  #540 (line in Coconut source)
    def _shared_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #540 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #540 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #540 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #540 (line in Coconut source)
        if not _coconut_match_check_5:  #546 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("size" not in _coconut_match_kwargs):  #546 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_args[0]  #546 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #546 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Right):  #546 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Right, 'Right', 1)  # type: _coconut_matched_fields  #546 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #546 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_34[0]  #546 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_35) == 2):  #546 (line in Coconut source)
                            _coconut_match_set_name_local = _coconut_match_temp_35[1]  #546 (line in Coconut source)
                            if not _coconut_match_kwargs:  #546 (line in Coconut source)
                                _coconut_match_check_5 = True  #546 (line in Coconut source)
            if _coconut_match_check_5:  #546 (line in Coconut source)
                size = _coconut_match_set_name_size  #546 (line in Coconut source)
                local = _coconut_match_set_name_local  #546 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #546 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(size, Right((_, local)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #546 (line in Coconut source)

                return _coconut_tail_call_of(Right)(local._replace(discount=local.discount / size))  #546 (line in Coconut source)

        if not _coconut_match_check_5:  #547 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("failure" in _coconut_match_kwargs)):  #547 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("failure")  #547 (line in Coconut source)
                _coconut_match_set_name_failure = _coconut_match_temp_36  #547 (line in Coconut source)
                if not _coconut_match_kwargs:  #547 (line in Coconut source)
                    _coconut_match_check_5 = True  #547 (line in Coconut source)
            if _coconut_match_check_5:  #547 (line in Coconut source)
                failure = _coconut_match_set_name_failure  #547 (line in Coconut source)

                return T.cast(T.Any, failure)  #547 (line in Coconut source)



        if _coconut_match_check_5 is False:  #540 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shared_result', _coconut_match_args, _coconut_match_kwargs)  #540 (line in Coconut source)




_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #550 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #550 (line in Coconut source)

@_coconut_tco  #553 (line in Coconut source)
def newCacheIO(act: _coconut.typing.Callable[[_coconut_typevar_K_0], Action[_coconut_typevar_V_0]]) -> IO[_coconut.typing.Callable[[_coconut_typevar_K_0], Action[_coconut_typevar_V_0]]]:  #550 (line in Coconut source)
    """
    newCacheIO :: (Eq k, Hashable k) => (k -> Action v) -> IO (k -> Action v)
    """  #553 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #554 (line in Coconut source)
        if TYPE_CHECKING:  #554 (line in Coconut source)
            cache = key = _coconut.typing.cast(_coconut.typing.Any, None)  #554 (line in Coconut source)
        else:  #554 (line in Coconut source)
            try: cache = _coconut_lambda_locals_1['cache'] if 'cache' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #554 (line in Coconut source)
            except _coconut.NameError: pass  #554 (line in Coconut source)
            try: key = _coconut_lambda_locals_1['key'] if 'key' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #554 (line in Coconut source)
            except _coconut.NameError: pass  #554 (line in Coconut source)
        @_coconut_tco  #554 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #554 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #554 (line in Coconut source)
            if TYPE_CHECKING:  #554 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #554 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_sentinel  #554 (line in Coconut source)
                first = _coconut_sentinel  #554 (line in Coconut source)
                fence = _coconut_sentinel  #554 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #556 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #554 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #554 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((first, fence))', _coconut_match_args, _coconut_match_kwargs)  #554 (line in Coconut source)
            _coconut_match_temp_37 = _coconut_match_args[0]  #554 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_37) == 2)):  #554 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((first, fence))', _coconut_match_args, _coconut_match_kwargs)  #554 (line in Coconut source)
            _coconut_match_set_name_first = _coconut_match_temp_37[0]  #554 (line in Coconut source)
            _coconut_match_set_name_fence = _coconut_match_temp_37[1]  #554 (line in Coconut source)
            if _coconut_match_kwargs:  #554 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((first, fence))', _coconut_match_args, _coconut_match_kwargs)  #554 (line in Coconut source)
            first = _coconut_match_set_name_first  #554 (line in Coconut source)
            fence = _coconut_match_set_name_fence  #554 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #554 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((first, fence))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #554 (line in Coconut source)
            if first:  #556 (line in Coconut source)
                return _coconut_tail_call_of(_fill_cache)(act(key), fence)  #556 (line in Coconut source)
            return _coconut_tail_call_of((bind))(timed(waitFence(fence)), _add_cached)  #556 (line in Coconut source)

        return _coconut_lambda_5  #554 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda cache: lambda key: (bind)(withEnv(lambda _:  #554 (line in Coconut source)
        (bind)(  #556 (line in Coconut source)
        newFence(),  #554 (line in Coconut source)
        (lambda fence: atomicModifyIORef(cache, _coconut_partial(_cached, key, fence))))), (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: cache,  #555 (line in Coconut source)
        lambda: key, ))))),  #556 (line in Coconut source)
        newIORef(frozendict()))  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCacheIO)  #550 (line in Coconut source)


if TYPE_CHECKING:  #559 (line in Coconut source)
    def _cached(key: T.Any, fence: Fence[T.Any], cache: frozendict[T.Any, Fence[T.Any]]) -> (_coconut.typing.Tuple[frozendict, (_coconut.typing.Tuple[bool, Fence[T.Any]])]):  #559 (line in Coconut source)

        _coconut_case_key_0 = key  #565 (line in Coconut source)
        if _coconut_case_key_0 in cache:  #565 (line in Coconut source)
            return (cache, (False, cache[_coconut_case_key_0]))  #565 (line in Coconut source)
        return (cache | {key: fence}, (True, fence))  #566 (line in Coconut source)


else:  #559 (line in Coconut source)
    @_coconut_match_params('0 key, fence, cache', {"key": 'T.Any', "fence": 'Fence[T.Any]', "cache": 'frozendict[T.Any, Fence[T.Any]]', "return": '(_coconut.typing.Tuple[frozendict, (_coconut.typing.Tuple[bool, Fence[T.Any]])])'})  #559 (line in Coconut source)
    def _cached(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #559 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #559 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #559 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #559 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #559 (line in Coconut source)
        if not _coconut_match_check_6:  #565 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #565 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("key" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("cache" in _coconut_match_kwargs)):  #565 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #565 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cache")  #565 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_temp_38  #565 (line in Coconut source)
                if not _coconut_match_kwargs:  #565 (line in Coconut source)
                    _coconut_match_check_6 = True  #565 (line in Coconut source)
            if _coconut_match_check_6:  #565 (line in Coconut source)
                key = _coconut_match_set_name_key  #565 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #565 (line in Coconut source)
                if key in cache:  #565 (line in Coconut source)

                    return (cache, (False, cache[key]))  #565 (line in Coconut source)
                else:  #565 (line in Coconut source)
                    _coconut_match_check_6 = False  #565 (line in Coconut source)

        if not _coconut_match_check_6:  #566 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #566 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("fence" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("cache" in _coconut_match_kwargs)):  #566 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #566 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fence")  #566 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("cache")  #566 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_39  #566 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_temp_40  #566 (line in Coconut source)
                _coconut_match_set_name_cache = _coconut_match_temp_41  #566 (line in Coconut source)
                if not _coconut_match_kwargs:  #566 (line in Coconut source)
                    _coconut_match_check_6 = True  #566 (line in Coconut source)
            if _coconut_match_check_6:  #566 (line in Coconut source)
                key = _coconut_match_set_name_key  #566 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #566 (line in Coconut source)
                cache = _coconut_match_set_name_cache  #566 (line in Coconut source)

                return (cache | {key: fence}, (True, fence))  #566 (line in Coconut source)



        if _coconut_match_check_6 is False:  #559 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cached', _coconut_match_args, _coconut_match_kwargs)  #559 (line in Coconut source)




@_coconut_tco  #569 (line in Coconut source)
def _fill_cache(act: Action[T.Any], fence: Fence[T.Any]) -> Action[T.Any]:  #569 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLocal(ident), (lambda before: ((bind)(  #570 (line in Coconut source)
        (seqM)(  #572 (line in Coconut source)
        modifyLocal(_coconut.operator.methodcaller("_replace", depends=())),  #571 (line in Coconut source)
        tryAction(act)),  #572 (line in Coconut source)
        (lambda result:  #573 (line in Coconut source)
        (seqM)(  #578 (line in Coconut source)
        (bind)(getLocal(((lambda _coconut_obj: _coconut_obj.depends) if TYPE_CHECKING else _coconut.operator.attrgetter("depends"))), (lambda depends:  #573 (line in Coconut source)
            ((seqM)(  #577 (line in Coconut source)
            modifyLocal(  #574 (line in Coconut source)
                lambda local: mergeDepends(local._replace(depends=before.depends), depends)),  #575 (line in Coconut source)
            withEnv(lambda _: signalFence(fence, (fmap)(lambda x: (x, depends), result))))))),  #577 (line in Coconut source)
        either(throwAction, pure, result)))))))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fill_cache)  #569 (line in Coconut source)


if TYPE_CHECKING:  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    def _add_cached(result: (_coconut.typing.Tuple[T.Any, T.Any])) -> Action[T.Any]:  #582 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #582 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.tuple) and _coconut.len(result) == 2:  #582 (line in Coconut source)
                pass  #582 (line in Coconut source)
            else:  #582 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(result, result if not _coconut.isinstance(result, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #582 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.abc.Sequence) and _coconut.len(result) == 2:  #584 (line in Coconut source)
            x = result[0]  # pyright: ignore[reportGeneralTypeIssues]  #584 (line in Coconut source)
            depends = result[1]  # pyright: ignore[reportGeneralTypeIssues]  #584 (line in Coconut source)
            return (seqM)(modifyLocal(lambda local: mergeDepends(local, depends)), pure(  #584 (line in Coconut source)
                x))  #585 (line in Coconut source)


        raise _coconut.NotImplementedError  #582 (line in Coconut source)
else:  #582 (line in Coconut source)
    @_coconut_tco  #582 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": '(_coconut.typing.Tuple[T.Any, T.Any])', "return": 'Action[T.Any]'})  #582 (line in Coconut source)
    def _add_cached(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #582 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #582 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #582 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #582 (line in Coconut source)
        if not _coconut_match_check_7:  #584 (line in Coconut source)
            if _coconut_match_args_len == 1:  #584 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #584 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2):  #584 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_42[0]  #584 (line in Coconut source)
                    _coconut_match_set_name_depends = _coconut_match_temp_42[1]  #584 (line in Coconut source)
                    if not _coconut_match_kwargs:  #584 (line in Coconut source)
                        _coconut_match_check_7 = True  #584 (line in Coconut source)
            if _coconut_match_check_7:  #584 (line in Coconut source)
                x = _coconut_match_set_name_x  #584 (line in Coconut source)
                depends = _coconut_match_set_name_depends  #584 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #584 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, depends))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #584 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(modifyLocal(lambda local: mergeDepends(local, depends)), pure(  #584 (line in Coconut source)
                    x))  #585 (line in Coconut source)



        if _coconut_match_check_7 is False:  #582 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_cached', _coconut_match_args, _coconut_match_kwargs)  #582 (line in Coconut source)




@_coconut_tco  #589 (line in Coconut source)
def mergeDepends(local: Local, depends: T.Any) -> Local:  #589 (line in Coconut source)
    return _coconut_tail_call_of(local._replace)(  #590 (line in Coconut source)
        depends=reduce(lambda rest, group: (group, rest), _in_order(depends), local.depends))  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeDepends)  #589 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #595 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #595 (line in Coconut source)

@_coconut_tco  #600 (line in Coconut source)
def newCache(act: _coconut.typing.Callable[[_coconut_typevar_K_1], Action[_coconut_typevar_V_1]]) -> Rules[_coconut.typing.Callable[[_coconut_typevar_K_1], Action[_coconut_typevar_V_1]]]:  #595 (line in Coconut source)
    """
    newCache :: (Eq k, Hashable k) => (k -> Action v) -> Rules (k -> Action v)
    -- a function that runs act only once for each key in a build, and shares
    --  what it needed, for something like parsing a file
    """  #600 (line in Coconut source)
    return _coconut_tail_call_of(rulesIO)(newCacheIO(act))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCache)  #595 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #604 (line in Coconut source)

@_coconut_tco  #608 (line in Coconut source)
def orderOnlyAction(act: Action[_coconut_typevar_A_23]) -> Action[_coconut_typevar_A_23]:  #604 (line in Coconut source)
    """
    orderOnlyAction :: Action a -> Action a
    -- act, without depending on what it needs
    """  #608 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getLocal(((lambda _coconut_obj: _coconut_obj.depends) if TYPE_CHECKING else _coconut.operator.attrgetter("depends"))),  #609 (line in Coconut source)
        (lambda before: (bind)(act,  #610 (line in Coconut source)
            (lambda x: (fmap)(const(x), modifyLocal(_coconut.operator.methodcaller("_replace", depends=before)))))))  #611 (line in Coconut source)


# Lint's checks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orderOnlyAction)  #604 (line in Coconut source)


@_coconut_tco  #619 (line in Coconut source)
def _if_linting(act: Action[Unit]) -> Action[Unit]:  #619 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions,  #620 (line in Coconut source)
        (lambda opts: act if (isinstance)(opts.shakeLint, Just) else pure(())))  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_if_linting)  #619 (line in Coconut source)


def needed_by(local: Local) -> T.Set[T.Any]:  #625 (line in Coconut source)
    return {entry.key for group in _in_order(local.depends) for entry in group}  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(needed_by)  #625 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def lintTrackRead(keys: _coconut.typing.Iterable[T.Any]) -> Action[Unit]:  #630 (line in Coconut source)
    """
    lintTrackRead :: ShakeValue key => [key] -> Action ()
    -- says that a rule has used the values of keys, which it should need
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(_if_linting)(_track(tuple(keys), lambda local, used: local._replace(reads=local.reads + tuple(  #635 (line in Coconut source)
        (key for key in used if key not in needed_by(local))))))  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintTrackRead)  #630 (line in Coconut source)


@_coconut_tco  #640 (line in Coconut source)
def lintTrackWrite(keys: _coconut.typing.Iterable[T.Any]) -> Action[Unit]:  #640 (line in Coconut source)
    """
    lintTrackWrite :: ShakeValue key => [key] -> Action ()
    -- says that a rule has changed the values of keys, which no other should
    """  #644 (line in Coconut source)
    return _coconut_tail_call_of(_if_linting)(  #645 (line in Coconut source)
        _track(tuple(keys), lambda local, used: local._replace(writes=local.writes + used)))  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintTrackWrite)  #640 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def _track(  #650 (line in Coconut source)
    keys: T.Tuple[T.Any, ...],  #651 (line in Coconut source)
    add: _coconut.typing.Callable[[Local, T.Tuple[T.Any, ...]], Local]  #652 (line in Coconut source)
    ) -> Action[Unit]:  #653 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv, (lambda env: modifyLocal(lambda local: add(local, tuple(  #654 (line in Coconut source)
        (key for key in keys if Just(key) != topKey(env) and not _allowed(local, key)))))))  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_track)  #650 (line in Coconut source)


def _allowed(local: Local, key: T.Any) -> bool:  #659 (line in Coconut source)
    return any(  #659 (line in Coconut source)
        (allow(key) for allow in local.allows))  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allowed)  #659 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def lintTrackAllow(allow: _coconut.typing.Callable[[T.Any], bool]) -> Action[Unit]:  #664 (line in Coconut source)
    """
    lintTrackAllow :: ShakeValue key => (key -> Bool) -> Action ()
    -- lets the rule use and change the keys for which allow is true (allow
    --  gets keys of every type)
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(_if_linting)(modifyLocal(lambda local: local._replace(allows=(*local.allows, allow))))  #670 (line in Coconut source)


#: lintTrackFinished :: Action ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintTrackAllow)  #664 (line in Coconut source)


lintTrackFinished: Action[Unit] = (bind)(getEnv, (lambda env: (bind)(getLocal(ident)  #674 (line in Coconut source)
    , (lambda local: (bind)(withEnv(lambda _: IO(lambda: _check_tracked(env, local))),  #675 (line in Coconut source)
        (lambda unexpected: withEnv(  #676 (line in Coconut source)
            lambda _: atomicModifyIORef(  #677 (line in Coconut source)
                env.shared.absent, lambda absent: (absent + unexpected, ())))))))))  #678 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #674 (line in Coconut source)


def _check_tracked(env: Env, local: Local) -> T.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), ...]:  #685 (line in Coconut source)
    depends = needed_by(local)  #686 (line in Coconut source)
    used = {key for key in local.reads if not _allowed(local, key)}  #687 (line in Coconut source)
    _check_used(  #688 (line in Coconut source)
        "used but not depended upon", [key for key in used if key not in depends])  #689 (line in Coconut source)
    # (something that was built by a rule has to be needed before it's used)
    entries = env.shared.database.entries  #692 (line in Coconut source)
    _check_used(  #693 (line in Coconut source)
        "depended upon after being used",  #694 (line in Coconut source)
        [key for key in used if T.cast(T.Any, statusOf(entries[key])).result.depends])  #695 (line in Coconut source)
    top = topKey(env)  #697 (line in Coconut source)
    return tuple(  #698 (line in Coconut source)
        ((maybe(key, ident, top), key)  #699 (line in Coconut source)
        for key in set(local.writes)  #700 (line in Coconut source)
        if not _allowed(local, key)))  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_tracked)  #685 (line in Coconut source)


def _check_used(problem: str, keys: T.List[T.Any]) -> (_coconut.typing.Tuple[()]):  #705 (line in Coconut source)
    if keys:  #706 (line in Coconut source)
        raise errorStructured(  #707 (line in Coconut source)
            f"Lint checking error - {('value was' if len(keys) == 1 else f'{len(keys)} values were')} {problem}",  #708 (line in Coconut source)
            [("Used", Just(showKey(key))) for key in keys],  #709 (line in Coconut source)
            "")  #710 (line in Coconut source)
    return ()  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_used)  #705 (line in Coconut source)


@_coconut_tco  #715 (line in Coconut source)
def lintCurrentDirectory(wanted: str, when_: str) -> IO[Unit]:  #715 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getCurrentDirectory, (lambda now: pure(()) if now == wanted else throwIO(errorStructured(  #716 (line in Coconut source)
        "Lint checking error - current directory has changed",  #717 (line in Coconut source)
        [("When", Just(when_)), ("Wanted", Just(wanted)), ("Got", Just(now))],  #718 (line in Coconut source)
        ""))))  #719 (line in Coconut source)


# What a rule says about itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lintCurrentDirectory)  #715 (line in Coconut source)


@_coconut_tco  #726 (line in Coconut source)
def _produces(checked: bool, paths: _coconut.typing.Sequence[str]) -> Action[Unit]:  #726 (line in Coconut source)
    return _coconut_tail_call_of(modifyLocal)(  #727 (line in Coconut source)
        lambda local: local._replace(  #728 (line in Coconut source)
            produces=local.produces + tuple(((checked, path) for path in paths))))  #729 (line in Coconut source)


#: producesChecked :: [FilePath] -> Action ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_produces)  #726 (line in Coconut source)


producesChecked: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], Action[Unit]] = _coconut_partial(_produces, True)  #735 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #735 (line in Coconut source)

#: producesUnchecked :: [FilePath] -> Action ()
producesUnchecked: _coconut.typing.Callable[[_coconut.typing.Sequence[str]], Action[Unit]] = _coconut_partial(_produces, False)  #738 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #738 (line in Coconut source)


#: producesCheck :: Action ()
producesCheck: Action[Unit] = (bind)(getLocal(((lambda _coconut_obj: _coconut_obj.produces) if TYPE_CHECKING else _coconut.operator.attrgetter("produces"))), (lambda produces: withEnv(lambda _: IO(  #742 (line in Coconut source)
    lambda: _check_files(  #743 (line in Coconut source)
        [path for checked, path in produces if checked and not _os.path.isfile(path)])))))  #744 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #742 (line in Coconut source)


def _check_files(missing: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[()]):  #749 (line in Coconut source)
    if missing:  #750 (line in Coconut source)
        raise errorStructured(  #751 (line in Coconut source)
            "Files declared by 'produces' not produced",  #752 (line in Coconut source)
            [(f"File {i}", Just(path)) for i, path in enumerate(missing, 1)],  #753 (line in Coconut source)
            "")  #754 (line in Coconut source)
    return ()  #756 (line in Coconut source)


# Resources:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_files)  #749 (line in Coconut source)


class Resource(_coconut.NamedTuple("Resource", [("name", 'str'), ("order", 'int'), ("acquire", '_coconut.typing.Callable[[Env, int], IO[Maybe[Fence[Unit]]]]'), ("release", '_coconut.typing.Callable[[Env, int], IO[Unit]]')])):  #762 (line in Coconut source)
    """
    data Resource
    -- something of which there is only so much, or that can only be used so
    --  often (see newResource and newThrottle)
    """  #772 (line in Coconut source)
    __slots__ = ()  #762 (line in Coconut source)
    _coconut_is_data = True  #762 (line in Coconut source)
    __match_args__ = ('name', 'order', 'acquire', 'release')  #762 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #762 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #762 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #762 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #762 (line in Coconut source)
    if not TYPE_CHECKING:  #762 (line in Coconut source)
        name: str  #762 (line in Coconut source)
        order: int  #762 (line in Coconut source)
        acquire: _coconut.typing.Callable[[Env, int], IO[Maybe[Fence[Unit]]]]  #762 (line in Coconut source)
        release: _coconut.typing.Callable[[Env, int], IO[Unit]]  #762 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #762 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #762 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #762 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #762 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, order, acquire, release,) = _coconut.data_field_getters(4)  #762 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #762 (line in Coconut source)

    def __repr__(self) -> str:  #773 (line in Coconut source)
        return self.name  #773 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #775 (line in Coconut source)
        return ((isinstance)(other, Resource) and self.order == other.order)  #776 (line in Coconut source)


    def __hash__(self) -> int:  #779 (line in Coconut source)
        return self.order  #779 (line in Coconut source)


    #: (what tells resources apart, and the order in which they're acquired)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'order', 'acquire', 'release'))  #779 (line in Coconut source)

_resource_numbers = iter(count(1))  #783 (line in Coconut source)


def _check_quantity(shown: str, limit: int, wanted: int) -> (_coconut.typing.Tuple[()]):  #786 (line in Coconut source)
    if wanted < 0:  #787 (line in Coconut source)
        raise userError(  #788 (line in Coconut source)
            f"You cannot acquire a negative quantity of {shown}, requested {wanted}")  #789 (line in Coconut source)
    if wanted > limit:  #791 (line in Coconut source)
        raise userError(  #792 (line in Coconut source)
            f"You cannot acquire more than {limit} of {shown}, requested {wanted}")  #793 (line in Coconut source)
    return ()  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_quantity)  #786 (line in Coconut source)


def _check_limit(kind: str, name: str, limit: int) -> (_coconut.typing.Tuple[()]):  #798 (line in Coconut source)
    if limit < 0:  #799 (line in Coconut source)
        raise userError(  #800 (line in Coconut source)
            f"You cannot create a {kind} named {name} with a negative quantity, you used {limit}")  #801 (line in Coconut source)
    return ()  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_limit)  #798 (line in Coconut source)


class _Finite(_coconut.NamedTuple("_Finite", [("available", 'int'), ("waiting", 'T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]')])):  #806 (line in Coconut source)
    """How much of a resource is left, and what waits for some of it."""  #807 (line in Coconut source)


    __slots__ = ()  #806 (line in Coconut source)
    _coconut_is_data = True  #806 (line in Coconut source)
    __match_args__ = ('available', 'waiting')  #806 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #806 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #806 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #806 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #806 (line in Coconut source)
    def __eq__(self, other):  #806 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #806 (line in Coconut source)
    def __hash__(self):  #806 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #806 (line in Coconut source)
    if not TYPE_CHECKING:  #806 (line in Coconut source)
        available: int  #806 (line in Coconut source)
        waiting: T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]  #806 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #806 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #806 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #806 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #806 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #806 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (available, waiting,) = _coconut.data_field_getters(2)  #806 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #806 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('available', 'waiting'))  #806 (line in Coconut source)

@_coconut_tco  #810 (line in Coconut source)
def newResourceIO(name: str, limit: int) -> IO[Resource]:  #810 (line in Coconut source)
    """
    newResourceIO :: String -> Int -> IO Resource
    """  #813 (line in Coconut source)
    _coconut_where_shown_0 = f"Resource {name}"  #829 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(  #814 (line in Coconut source)
        lambda state: Resource(  #815 (line in Coconut source)
            _coconut_where_shown_0,  #816 (line in Coconut source)
            -next(_resource_numbers),  #817 (line in Coconut source)
            lambda _, wanted: (bind)((seqM)(IO(lambda: _check_quantity(_coconut_where_shown_0, limit, wanted)), newFence()),  #818 (line in Coconut source)
                (lambda fence: atomicModifyIORef(state, _coconut_partial(_take, wanted, fence)))),  #819 (line in Coconut source)
            lambda _, given:  #821 (line in Coconut source)
            (bind)(  #826 (line in Coconut source)
            atomicModifyIORef(  #821 (line in Coconut source)
                state,  #822 (line in Coconut source)
                lambda finite: _hand_out(  #823 (line in Coconut source)
                    finite._replace(available=finite.available + given), pure(()))),  #824 (line in Coconut source)
            ident)),  #826 (line in Coconut source)
        (seqM)(IO(lambda: _check_limit("resource", name, limit)), newIORef(_Finite(limit, ()))))  #814 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newResourceIO)  #810 (line in Coconut source)


if TYPE_CHECKING:  #832 (line in Coconut source)
    def _take(wanted: int, fence: Fence[Unit], finite: _Finite) -> (_coconut.typing.Tuple[_Finite, Maybe[Fence[Unit]]]):  #832 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #832 (line in Coconut source)
            if _coconut.isinstance(finite, _Finite):  #832 (line in Coconut source)
                pass  #832 (line in Coconut source)
            else:  #832 (line in Coconut source)
                _coconut.match_must_be_total(finite)  #832 (line in Coconut source)
        if _coconut.isinstance(finite, _Finite):  #838 (line in Coconut source)
            _coconut_case_available_0 = finite.available  #838 (line in Coconut source)
            _coconut_case_waiting_0 = finite.waiting  #838 (line in Coconut source)
            if wanted <= _coconut_case_available_0:  #838 (line in Coconut source)
                return (_Finite(_coconut_case_available_0 - wanted, _coconut_case_waiting_0), nothing)  #839 (line in Coconut source)
        if _coconut.isinstance(finite, _Finite):  #841 (line in Coconut source)
            _coconut_case_available_1 = finite.available  #841 (line in Coconut source)
            _coconut_case_waiting_1 = finite.waiting  #841 (line in Coconut source)
            return (_Finite(_coconut_case_available_1, (*_coconut_case_waiting_1, (wanted, fence))), Just(fence))  #841 (line in Coconut source)


        raise _coconut.NotImplementedError  #832 (line in Coconut source)
else:  #832 (line in Coconut source)
    @_coconut_match_params('3 wanted, fence, finite', {"wanted": 'int', "fence": 'Fence[Unit]', "finite": '_Finite', "return": '(_coconut.typing.Tuple[_Finite, Maybe[Fence[Unit]]])'})  #832 (line in Coconut source)
    def _take(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #832 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #832 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #832 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #832 (line in Coconut source)
        if not _coconut_match_check_8:  #838 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("wanted" not in _coconut_match_kwargs):  #838 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #838 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2]  #838 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, _Finite):  #838 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is _Finite and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, _Finite, '_Finite', 2)  #838 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #838 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_44[0]  #838 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_44[1]  #838 (line in Coconut source)
                        if not _coconut_match_kwargs:  #838 (line in Coconut source)
                            _coconut_match_check_8 = True  #838 (line in Coconut source)
            if _coconut_match_check_8:  #838 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #838 (line in Coconut source)
                available = _coconut_match_set_name_available  #838 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #838 (line in Coconut source)
                if wanted <= available:  #838 (line in Coconut source)

                    return (_Finite(available - wanted, waiting), nothing)  #839 (line in Coconut source)
                else:  #838 (line in Coconut source)
                    _coconut_match_check_8 = False  #838 (line in Coconut source)

        if not _coconut_match_check_8:  #840 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("wanted" not in _coconut_match_kwargs) and ("fence" not in _coconut_match_kwargs):  #840 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #840 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_args[1]  #840 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2]  #840 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, _Finite):  #840 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is _Finite and _coconut.len(_coconut_match_temp_45) == 2 else _coconut_match_data_fields(_coconut_match_temp_45, _Finite, '_Finite', 2)  #840 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #840 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_46[0]  #840 (line in Coconut source)
                        _coconut_match_set_name_waiting = _coconut_match_temp_46[1]  #840 (line in Coconut source)
                        if not _coconut_match_kwargs:  #840 (line in Coconut source)
                            _coconut_match_check_8 = True  #840 (line in Coconut source)
            if _coconut_match_check_8:  #840 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #840 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #840 (line in Coconut source)
                available = _coconut_match_set_name_available  #840 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #840 (line in Coconut source)

                return (_Finite(available, (*waiting, (wanted, fence))), Just(fence))  #841 (line in Coconut source)



        if _coconut_match_check_8 is False:  #832 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take', _coconut_match_args, _coconut_match_kwargs)  #832 (line in Coconut source)




@_coconut_tco  #845 (line in Coconut source)
def _hand_out(finite: _Finite, done: IO[Unit]) -> (_coconut.typing.Tuple[_Finite, IO[Unit]]):  #845 (line in Coconut source)
    """Gives what's available to whatever is waiting and can use it."""  #846 (line in Coconut source)
    while True:  #845 (line in Coconut source)
        first = next((  #847 (line in Coconut source)
                i  #849 (line in Coconut source)
                for i, (wanted, _) in enumerate(finite.waiting)  #850 (line in Coconut source)
                if wanted <= finite.available),  #851 (line in Coconut source)
            None)  #853 (line in Coconut source)
        if first is None:  #855 (line in Coconut source)
            return (finite, done)  #856 (line in Coconut source)
        wanted, fence = finite.waiting[first]  #857 (line in Coconut source)
        try:  #858 (line in Coconut source)
            _coconut_tre_check_0 = _hand_out is _coconut_recursive_func_0  #858 (line in Coconut source)
        except _coconut.NameError:  #858 (line in Coconut source)
            _coconut_tre_check_0 = False  #858 (line in Coconut source)
        if _coconut_tre_check_0:  #858 (line in Coconut source)
            (finite, done,) = (  #858 (line in Coconut source)
                _Finite(  #859 (line in Coconut source)
                    finite.available - wanted,  #860 (line in Coconut source)
                    finite.waiting[:first] + finite.waiting[first + 1:]),  #861 (line in Coconut source)
                (seqM)(done, signalFence(fence, Right(()))),)  #863 (line in Coconut source)
            continue  #858 (line in Coconut source)
        else:  #858 (line in Coconut source)
            return _coconut_tail_call_of(_hand_out)(  #858 (line in Coconut source)
                _Finite(  #859 (line in Coconut source)
                    finite.available - wanted,  #860 (line in Coconut source)
                    finite.waiting[:first] + finite.waiting[first + 1:]),  #861 (line in Coconut source)
                (seqM)(done, signalFence(fence, Right(()))))  #863 (line in Coconut source)
        return None  #845 (line in Coconut source)


_coconut_recursive_func_0 = _hand_out  #845 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hand_out)  #845 (line in Coconut source)


class _Throttled(_coconut.NamedTuple("_Throttled", [("available", 'int'), ("waiting", 'T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]'), ("stop", 'IO[Unit]')])):  #867 (line in Coconut source)
    """Like _Finite, but in order, and with how to say that the pool can finish."""  #872 (line in Coconut source)


    __slots__ = ()  #867 (line in Coconut source)
    _coconut_is_data = True  #867 (line in Coconut source)
    __match_args__ = ('available', 'waiting', 'stop')  #867 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #867 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #867 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #867 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #867 (line in Coconut source)
    def __eq__(self, other):  #867 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #867 (line in Coconut source)
    def __hash__(self):  #867 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #867 (line in Coconut source)
    if not TYPE_CHECKING:  #867 (line in Coconut source)
        available: int  #867 (line in Coconut source)
        waiting: T.Tuple[(_coconut.typing.Tuple[int, Fence[Unit]]), ...]  #867 (line in Coconut source)
        stop: IO[Unit]  #867 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #867 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #867 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #867 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #867 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #867 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (available, waiting, stop,) = _coconut.data_field_getters(3)  #867 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #867 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('available', 'waiting', 'stop'))  #867 (line in Coconut source)

@_coconut_tco  #875 (line in Coconut source)
def newThrottleIO(name: str, limit: int, period: float) -> IO[Resource]:  #875 (line in Coconut source)
    """
    newThrottleIO :: String -> Int -> Double -> IO Resource
    """  #878 (line in Coconut source)
    _coconut_where_shown_1 = f"Throttle {name}"  #895 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(  #879 (line in Coconut source)
        lambda state: Resource(  #880 (line in Coconut source)
            _coconut_where_shown_1,  #881 (line in Coconut source)
            next(_resource_numbers),  #882 (line in Coconut source)
            lambda env, wanted: (bind)((seqM)(IO(lambda: _check_quantity(_coconut_where_shown_1, limit, wanted)), newFence()),  #883 (line in Coconut source)
                (lambda fence: (bind)(keepAlivePool(env.shared.pool),  #884 (line in Coconut source)
                    (lambda stop:  #885 (line in Coconut source)
                    (bind)(  #887 (line in Coconut source)
                    atomicModifyIORef(  #885 (line in Coconut source)
                        state, _coconut_partial(_take_throttled, wanted, fence, stop)),  #886 (line in Coconut source)
                    ident))))),  #887 (line in Coconut source)
            lambda _, given:  #890 (line in Coconut source)
            (fmap)(const(()),  #892 (line in Coconut source)
            forkIO(  #890 (line in Coconut source)
            (bind)(  #892 (line in Coconut source)
            (seqM)(sleep(period), atomicModifyIORef(  #890 (line in Coconut source)
                state, lambda throttled: _let_through(throttled, given, pure(())))),  #891 (line in Coconut source)
            ident)))),  #892 (line in Coconut source)
        (seqM)(IO(lambda: _check_limit("throttle", name, limit)), newIORef(_Throttled(limit, (), pure(())))))  #879 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(newThrottleIO)  #875 (line in Coconut source)


if TYPE_CHECKING:  #898 (line in Coconut source)
    def _take_throttled(wanted: int, fence: Fence[Unit], stop: IO[Unit], throttled: _Throttled) -> (_coconut.typing.Tuple[_Throttled, IO[Maybe[Fence[Unit]]]]):  #898 (line in Coconut source)
        # (while anything is waiting, only a timer will go on with it)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) == 0 and _coconut.bool():  #906 (line in Coconut source)
            _coconut_case_available_2 = throttled.available  #906 (line in Coconut source)
            old = throttled.stop  #906 (line in Coconut source)
            if wanted <= _coconut_case_available_2:  #906 (line in Coconut source)
                return (_Throttled(_coconut_case_available_2 - wanted, (), old), (fmap)(const(nothing), stop))  #907 (line in Coconut source)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) == 0 and _coconut.bool():  #908 (line in Coconut source)
            _coconut_case_available_3 = throttled.available  #908 (line in Coconut source)
            return (_Throttled(0, ((wanted - _coconut_case_available_3, fence),), stop), pure(Just(fence)))  #909 (line in Coconut source)
        return (  #910 (line in Coconut source)
            throttled._replace(waiting=(*throttled.waiting, (wanted, fence))),  #911 (line in Coconut source)
            (fmap)(const(Just(fence)), stop))  #912 (line in Coconut source)


else:  #898 (line in Coconut source)
    @_coconut_match_params('0 wanted, fence, stop, throttled', {"wanted": 'int', "fence": 'Fence[Unit]', "stop": 'IO[Unit]', "throttled": '_Throttled', "return": '(_coconut.typing.Tuple[_Throttled, IO[Maybe[Fence[Unit]]]])'})  #898 (line in Coconut source)
    def _take_throttled(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #898 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #898 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #898 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #898 (line in Coconut source)
        if not _coconut_match_check_9:  #906 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("wanted" not in _coconut_match_kwargs) and ("stop" not in _coconut_match_kwargs):  #906 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #906 (line in Coconut source)
                _coconut_match_set_name_stop = _coconut_match_args[2]  #906 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[3]  #906 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, _Throttled):  #906 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is _Throttled and _coconut.len(_coconut_match_temp_47) == 3 else _coconut_match_data_fields(_coconut_match_temp_47, _Throttled, '_Throttled', 3)  #906 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #906 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_48[0]  #906 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48[1]  #906 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_48[2]  #906 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 0):  #906 (line in Coconut source)
                            if not _coconut_match_kwargs:  #906 (line in Coconut source)
                                _coconut_match_check_9 = True  #906 (line in Coconut source)
            if _coconut_match_check_9:  #906 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #906 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #906 (line in Coconut source)
                available = _coconut_match_set_name_available  #906 (line in Coconut source)
                old = _coconut_match_set_name_old  #906 (line in Coconut source)
                if wanted <= available:  #906 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #906 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(wanted, _, stop, _Throttled(available, (), old) if wanted <= available)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #906 (line in Coconut source)

                    return (_Throttled(available - wanted, (), old), (fmap)(const(nothing), stop))  #907 (line in Coconut source)
                else:  #906 (line in Coconut source)
                    _coconut_match_check_9 = False  #906 (line in Coconut source)

        if not _coconut_match_check_9:  #908 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("wanted" not in _coconut_match_kwargs) and ("fence" not in _coconut_match_kwargs) and ("stop" not in _coconut_match_kwargs):  #908 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_args[0]  #908 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_args[1]  #908 (line in Coconut source)
                _coconut_match_set_name_stop = _coconut_match_args[2]  #908 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[3]  #908 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, _Throttled):  #908 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is _Throttled and _coconut.len(_coconut_match_temp_50) == 3 else _coconut_match_data_fields(_coconut_match_temp_50, _Throttled, '_Throttled', 3)  #908 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #908 (line in Coconut source)
                        _coconut_match_set_name_available = _coconut_match_temp_51[0]  #908 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_temp_51[1]  #908 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 0):  #908 (line in Coconut source)
                            if not _coconut_match_kwargs:  #908 (line in Coconut source)
                                _coconut_match_check_9 = True  #908 (line in Coconut source)
            if _coconut_match_check_9:  #908 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #908 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #908 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #908 (line in Coconut source)
                available = _coconut_match_set_name_available  #908 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #908 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(wanted, fence, stop, _Throttled(available, (), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #908 (line in Coconut source)

                return (_Throttled(0, ((wanted - available, fence),), stop), pure(Just(fence)))  #909 (line in Coconut source)

        if not _coconut_match_check_9:  #910 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("wanted" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("fence" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("stop" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("throttled" in _coconut_match_kwargs)):  #910 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wanted")  #910 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("fence")  #910 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("stop")  #910 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("throttled")  #910 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_53  #910 (line in Coconut source)
                _coconut_match_set_name_fence = _coconut_match_temp_54  #910 (line in Coconut source)
                _coconut_match_set_name_stop = _coconut_match_temp_55  #910 (line in Coconut source)
                _coconut_match_set_name_throttled = _coconut_match_temp_56  #910 (line in Coconut source)
                if not _coconut_match_kwargs:  #910 (line in Coconut source)
                    _coconut_match_check_9 = True  #910 (line in Coconut source)
            if _coconut_match_check_9:  #910 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #910 (line in Coconut source)
                fence = _coconut_match_set_name_fence  #910 (line in Coconut source)
                stop = _coconut_match_set_name_stop  #910 (line in Coconut source)
                throttled = _coconut_match_set_name_throttled  #910 (line in Coconut source)

                return (throttled._replace(waiting=(*throttled.waiting, (wanted, fence))),  #911 (line in Coconut source)
                    (fmap)(const(Just(fence)), stop))  #912 (line in Coconut source)



        if _coconut_match_check_9 is False:  #898 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take_throttled', _coconut_match_args, _coconut_match_kwargs)  #898 (line in Coconut source)




if TYPE_CHECKING:  #916 (line in Coconut source)
    @_coconut_tco  #916 (line in Coconut source)
    def _let_through(throttled: _Throttled, given: int, done: IO[Unit]) -> (_coconut.typing.Tuple[_Throttled, IO[Unit]]):  #916 (line in Coconut source)

        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) == 0 and _coconut.bool():  #918 (line in Coconut source)
            available = throttled.available  #918 (line in Coconut source)
            _coconut_case_stop_0 = throttled.stop  #918 (line in Coconut source)
            return (_Throttled(available + given, (), pure(())), (seqM)(done, _coconut_case_stop_0))  #919 (line in Coconut source)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) >= 1 and _coconut.bool():  #921 (line in Coconut source)
            _coconut_case_item_3 = throttled.waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #920 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #920 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #920 (line in Coconut source)
            _coconut_case_wanted_0 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #920 (line in Coconut source)
            _coconut_case_fence_0 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #920 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.tuple(throttled.waiting)[1:]  #921 (line in Coconut source)
            _coconut_case_stop_1 = throttled.stop  #921 (line in Coconut source)
            if given >= _coconut_case_wanted_0:  #923 (line in Coconut source)
                return _let_through(  #925 (line in Coconut source)
                    _Throttled(0, _coconut_case_rest_0, _coconut_case_stop_1),  #926 (line in Coconut source)
                    given -  #927 (line in Coconut source)
                    _coconut_case_wanted_0, (seqM)(done, signalFence(_coconut_case_fence_0, Right(()))))  #928 (line in Coconut source)
        if _coconut.isinstance(throttled, _Throttled) and _coconut.isinstance(throttled.waiting, _coconut.abc.Sequence) and not _coconut.isinstance(throttled.waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(throttled.waiting) >= 1 and _coconut.bool():  #930 (line in Coconut source)
            _coconut_case_item_4 = throttled.waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #930 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #930 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #930 (line in Coconut source)
            _coconut_case_wanted_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #930 (line in Coconut source)
            _coconut_case_fence_1 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #930 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.tuple(throttled.waiting)[1:]  #930 (line in Coconut source)
            _coconut_case_stop_2 = throttled.stop  #930 (line in Coconut source)
            return (_Throttled(0, ((_coconut_case_wanted_1 - given, _coconut_case_fence_1), *_coconut_case_rest_1), _coconut_case_stop_2), done)  #931 (line in Coconut source)


        raise _coconut.NotImplementedError  #916 (line in Coconut source)
else:  #916 (line in Coconut source)
    @_coconut_tco  #916 (line in Coconut source)
    @_coconut_match_params('1 throttled, given, done', {"throttled": '_Throttled', "given": 'int', "done": 'IO[Unit]', "return": '(_coconut.typing.Tuple[_Throttled, IO[Unit]])'})  #916 (line in Coconut source)
    def _let_through(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #916 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #916 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #916 (line in Coconut source)
        while True:  #916 (line in Coconut source)
            _coconut_match_check_10 = False  # type: _coconut.bool  #916 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #916 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #916 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #916 (line in Coconut source)
            if not _coconut_match_check_10:  #918 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #918 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("given" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #918 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #918 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("given")  #918 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #918 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_57, _Throttled):  #918 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is _Throttled and _coconut.len(_coconut_match_temp_57) == 3 else _coconut_match_data_fields(_coconut_match_temp_57, _Throttled, '_Throttled', 3)  #918 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_match_temp_58  #918 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_59  #918 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #918 (line in Coconut source)
                            _coconut_match_set_name_available = _coconut_match_temp_60[0]  #918 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_match_temp_60[1]  #918 (line in Coconut source)
                            _coconut_match_set_name_stop = _coconut_match_temp_60[2]  #918 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 0):  #918 (line in Coconut source)
                                if not _coconut_match_kwargs:  #918 (line in Coconut source)
                                    _coconut_match_check_10 = True  #918 (line in Coconut source)
                if _coconut_match_check_10:  #918 (line in Coconut source)
                    available = _coconut_match_set_name_available  #918 (line in Coconut source)
                    stop = _coconut_match_set_name_stop  #918 (line in Coconut source)
                    given = _coconut_match_set_name_given  #918 (line in Coconut source)
                    done = _coconut_match_set_name_done  #918 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #918 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Throttled(available, (), stop), given, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #918 (line in Coconut source)

                    return (_Throttled(available + given, (), pure(())), (seqM)(done, stop))  #919 (line in Coconut source)

            if not _coconut_match_check_10:  #920 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #920 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("given" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #920 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #920 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("given")  #920 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #920 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_62, _Throttled):  #920 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is _Throttled and _coconut.len(_coconut_match_temp_62) == 3 else _coconut_match_data_fields(_coconut_match_temp_62, _Throttled, '_Throttled', 3)  #920 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_match_temp_63  #920 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_64  #920 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #920 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_match_temp_65[1]  #920 (line in Coconut source)
                            _coconut_match_set_name_stop = _coconut_match_temp_65[2]  #920 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list) or _coconut.isinstance(_coconut_match_temp_66, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_66) >= 1):  #920 (line in Coconut source)
                                _coconut_match_temp_67 = _coconut_match_temp_66[0]  #920 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_67) == 2):  #920 (line in Coconut source)
                                    _coconut_match_set_name_wanted = _coconut_match_temp_67[0]  #920 (line in Coconut source)
                                    _coconut_match_set_name_fence = _coconut_match_temp_67[1]  #920 (line in Coconut source)
                                    _coconut_match_temp_68 = _coconut.tuple(_coconut_match_temp_66)[1:]  #920 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_68  #920 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #920 (line in Coconut source)
                                        _coconut_match_check_10 = True  #920 (line in Coconut source)
                if _coconut_match_check_10:  #920 (line in Coconut source)
                    wanted = _coconut_match_set_name_wanted  #920 (line in Coconut source)
                    fence = _coconut_match_set_name_fence  #920 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #920 (line in Coconut source)
                    stop = _coconut_match_set_name_stop  #920 (line in Coconut source)
                    given = _coconut_match_set_name_given  #920 (line in Coconut source)
                    done = _coconut_match_set_name_done  #920 (line in Coconut source)
                    if given >= wanted:  #923 (line in Coconut source)
                        if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_66, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types)):  #920 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Throttled(_, ((wanted, fence),) + rest, stop), given, done if given >= wanted)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #920 (line in Coconut source)

                        try:  #925 (line in Coconut source)
                            _coconut_tre_check_0 = _let_through is _coconut_recursive_func_1  #925 (line in Coconut source)
                        except _coconut.NameError:  #925 (line in Coconut source)
                            _coconut_tre_check_0 = False  #925 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #925 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(  #925 (line in Coconut source)
                                _Throttled(0, rest, stop),  #926 (line in Coconut source)
                                given - wanted,  #927 (line in Coconut source)
                                (seqM)(done, signalFence(fence, Right(()))))  #928 (line in Coconut source)
                            continue  #925 (line in Coconut source)
                        else:  #925 (line in Coconut source)
                            return _coconut_tail_call_of(_let_through)(  #925 (line in Coconut source)
                                _Throttled(0, rest, stop),  #926 (line in Coconut source)
                                given - wanted,  #927 (line in Coconut source)
                                (seqM)(done, signalFence(fence, Right(()))))  #928 (line in Coconut source)

                    else:  #923 (line in Coconut source)
                        _coconut_match_check_10 = False  #920 (line in Coconut source)

            if not _coconut_match_check_10:  #930 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #930 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("given" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #930 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #930 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("given")  #930 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #930 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, _Throttled):  #930 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_69 if _coconut_type(_coconut_match_temp_69) is _Throttled and _coconut.len(_coconut_match_temp_69) == 3 else _coconut_match_data_fields(_coconut_match_temp_69, _Throttled, '_Throttled', 3)  #930 (line in Coconut source)
                        _coconut_match_set_name_given = _coconut_match_temp_70  #930 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_71  #930 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #930 (line in Coconut source)
                            _coconut_match_temp_73 = _coconut_match_temp_72[1]  #930 (line in Coconut source)
                            _coconut_match_set_name_stop = _coconut_match_temp_72[2]  #930 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_73) >= 1):  #930 (line in Coconut source)
                                _coconut_match_temp_74 = _coconut_match_temp_73[0]  #930 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_74) == 2):  #930 (line in Coconut source)
                                    _coconut_match_set_name_wanted = _coconut_match_temp_74[0]  #930 (line in Coconut source)
                                    _coconut_match_set_name_fence = _coconut_match_temp_74[1]  #930 (line in Coconut source)
                                    _coconut_match_temp_75 = _coconut.tuple(_coconut_match_temp_73)[1:]  #930 (line in Coconut source)
                                    _coconut_match_set_name_rest = _coconut_match_temp_75  #930 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #930 (line in Coconut source)
                                        _coconut_match_check_10 = True  #930 (line in Coconut source)
                if _coconut_match_check_10:  #930 (line in Coconut source)
                    wanted = _coconut_match_set_name_wanted  #930 (line in Coconut source)
                    fence = _coconut_match_set_name_fence  #930 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #930 (line in Coconut source)
                    stop = _coconut_match_set_name_stop  #930 (line in Coconut source)
                    given = _coconut_match_set_name_given  #930 (line in Coconut source)
                    done = _coconut_match_set_name_done  #930 (line in Coconut source)
                    if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #930 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Throttled(_, ((wanted, fence),) + rest, stop), given, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #930 (line in Coconut source)

                    return (_Throttled(0, ((wanted - given, fence), *rest), stop), done)  #931 (line in Coconut source)



            if _coconut_match_check_10 is False:  #916 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _let_through', _coconut_match_args, _coconut_match_kwargs)  #916 (line in Coconut source)
            return None  #916 (line in Coconut source)

    _coconut_recursive_func_1 = _let_through  #916 (line in Coconut source)



@_coconut_tco  #934 (line in Coconut source)
def newResource(name: str, limit: int) -> Rules[Resource]:  #934 (line in Coconut source)
    """
    newResource :: String -> Int -> Rules Resource
    -- limit of something, such as a program that can only run limit times at
    --  once, or megabytes of memory
    """  #939 (line in Coconut source)
    return _coconut_tail_call_of(rulesIO)(newResourceIO(name, limit))  #940 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newResource)  #934 (line in Coconut source)


@_coconut_tco  #943 (line in Coconut source)
def newThrottle(name: str, limit: int, period: float) -> Rules[Resource]:  #943 (line in Coconut source)
    """
    newThrottle :: String -> Int -> Double -> Rules Resource
    -- something that can only be used limit times every period seconds
    """  #947 (line in Coconut source)
    return _coconut_tail_call_of(rulesIO)(newThrottleIO(name, limit, period))  #948 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newThrottle)  #943 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #951 (line in Coconut source)

@_coconut_tco  #955 (line in Coconut source)
def withResource(resource: Resource, quantity: int, act: Action[_coconut_typevar_A_24]) -> Action[_coconut_typevar_A_24]:  #951 (line in Coconut source)
    """
    withResource :: Resource -> Int -> Action a -> Action a
    -- act, which can't need anything, once there's enough of resource
    """  #955 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((bind)(withEnv(lambda env: resource.acquire(env, quantity)), _coconut_partial(maybe, pure(()), _coconut_base_compose(waitFence, (timed, 0, False)))), getEnv.__bind__(  #956 (line in Coconut source)
        lambda env: actionFinally(  #957 (line in Coconut source)
            blockApply(f"Within withResource using {resource}", act),  #958 (line in Coconut source)
            resource.release(env, quantity))))  #959 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResource)  #951 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #964 (line in Coconut source)

def withResources(resources: _coconut.typing.Sequence[(_coconut.typing.Tuple[Resource, int])], act: Action[_coconut_typevar_A_25]) -> Action[_coconut_typevar_A_25]:  #964 (line in Coconut source)
    """
    withResources :: [(Resource, Int)] -> Action a -> Action a
    -- acquires them in an order that can't make two actions wait for each other
    """  #968 (line in Coconut source)
    _coconut_where_needed_0 = collectby(_coconut.operator.itemgetter((0)), resources, value_func=_coconut.operator.itemgetter((1)))  #974 (line in Coconut source)
    _coconut_where_in_order_0 = sorted(_coconut_where_needed_0, key=((lambda _coconut_obj: _coconut_obj.order) if TYPE_CHECKING else _coconut.operator.attrgetter("order")), reverse=True)  #975 (line in Coconut source)


    return reduce(  #969 (line in Coconut source)
        lambda inner, resource: withResource(resource, sum(_coconut_where_needed_0[resource]), inner),  #970 (line in Coconut source)
        _coconut_where_in_order_0,  #971 (line in Coconut source)
        act)  #972 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResources)  #964 (line in Coconut source)


__all__ = [  #978 (line in Coconut source)
    "getShakeOptions",  #979 (line in Coconut source)
    "getProgress",  #980 (line in Coconut source)
    "runAfter",  #981 (line in Coconut source)
    "getVerbosity",  #982 (line in Coconut source)
    "putWhen",  #983 (line in Coconut source)
    "putVerbose",  #984 (line in Coconut source)
    "putInfo",  #985 (line in Coconut source)
    "putWarn",  #986 (line in Coconut source)
    "putError",  #987 (line in Coconut source)
    "withVerbosity",  #988 (line in Coconut source)
    "quietly",  #989 (line in Coconut source)
    "blockApply",  #990 (line in Coconut source)
    "unsafeAllowApply",  #991 (line in Coconut source)
    "traced",  #992 (line in Coconut source)
    "actionBracketEx",  #993 (line in Coconut source)
    "actionBracket",  #994 (line in Coconut source)
    "actionFinally",  #995 (line in Coconut source)
    "actionOnException",  #996 (line in Coconut source)
    "actionCatch",  #997 (line in Coconut source)
    "actionRetry",  #998 (line in Coconut source)
    "Fence",  #999 (line in Coconut source)
    "newFence",  #1000 (line in Coconut source)
    "signalFence",  #1001 (line in Coconut source)
    "waitFence",  #1002 (line in Coconut source)
    "requeue",  #1003 (line in Coconut source)
    "reschedule",  #1004 (line in Coconut source)
    "unsafeExtraThread",  #1005 (line in Coconut source)
    "parallel",  #1006 (line in Coconut source)
    "measured",  #1007 (line in Coconut source)
    "forP",  #1008 (line in Coconut source)
    "par",  #1009 (line in Coconut source)
    "batch",  #1010 (line in Coconut source)
    "rulesIO",  #1011 (line in Coconut source)
    "newCacheIO",  #1012 (line in Coconut source)
    "mergeDepends",  #1013 (line in Coconut source)
    "newCache",  #1014 (line in Coconut source)
    "orderOnlyAction",  #1015 (line in Coconut source)
    "needed_by",  #1016 (line in Coconut source)
    "lintTrackRead",  #1017 (line in Coconut source)
    "lintTrackWrite",  #1018 (line in Coconut source)
    "lintTrackAllow",  #1019 (line in Coconut source)
    "lintTrackFinished",  #1020 (line in Coconut source)
    "lintCurrentDirectory",  #1021 (line in Coconut source)
    "producesChecked",  #1022 (line in Coconut source)
    "producesUnchecked",  #1023 (line in Coconut source)
    "producesCheck",  #1024 (line in Coconut source)
    "Resource",  #1025 (line in Coconut source)
    "newResourceIO",  #1026 (line in Coconut source)
    "newThrottleIO",  #1027 (line in Coconut source)
    "newResource",  #1028 (line in Coconut source)
    "newThrottle",  #1029 (line in Coconut source)
    "withResource",  #1030 (line in Coconut source)
    "withResources"]  #1031 (line in Coconut source)
