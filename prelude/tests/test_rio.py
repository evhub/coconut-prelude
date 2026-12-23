#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x954bf89a

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/tests/test_rio.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for RIO, many of them from rio's own."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



import dataclasses  #3 (line in Coconut source)
import io  #4 (line in Coconut source)
import os  #5 (line in Coconut source)
import re  #6 (line in Coconut source)
import subprocess  #7 (line in Coconut source)
import sys  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)


from prelude import mapM_  #12 (line in Coconut source)
from prelude import mempty  #12 (line in Coconut source)
from prelude import pure  #12 (line in Coconut source)
from prelude import seqM  #12 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import asIO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Monad import when  #16 (line in Coconut source)
from prelude.Control.Monad.State.Class import get  #17 (line in Coconut source)
from prelude.Control.Monad.State.Class import modify  #17 (line in Coconut source)
from prelude.Control.Monad.State.Class import put  #17 (line in Coconut source)
from prelude.Control.Monad.State.Class import state  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #18 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import listen  #19 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import pass_  #19 (line in Coconut source)
from prelude.Control.Monad.Writer.Class import tell  #19 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #20 (line in Coconut source)
from prelude.Data.Monoid import First  #21 (line in Coconut source)
from prelude.RIO import LogFunc  #22 (line in Coconut source)
from prelude.RIO import LogOptions  #22 (line in Coconut source)
from prelude.RIO import RIO  #22 (line in Coconut source)
from prelude.RIO import SomeRef  #22 (line in Coconut source)
from prelude.RIO import LevelDebug  #22 (line in Coconut source)
from prelude.RIO import LevelError  #22 (line in Coconut source)
from prelude.RIO import LevelInfo  #22 (line in Coconut source)
from prelude.RIO import LevelWarn  #22 (line in Coconut source)
from prelude.RIO import asks  #22 (line in Coconut source)
from prelude.RIO import catchAny  #22 (line in Coconut source)
from prelude.RIO import contramapMaybeGLogFunc  #22 (line in Coconut source)
from prelude.RIO import display  #22 (line in Coconut source)
from prelude.RIO import displayBytesUtf8  #22 (line in Coconut source)
from prelude.RIO import displayShow  #22 (line in Coconut source)
from prelude.RIO import field  #22 (line in Coconut source)
from prelude.RIO import foldMapM  #22 (line in Coconut source)
from prelude.RIO import forMaybeA  #22 (line in Coconut source)
from prelude.RIO import forkIO  #22 (line in Coconut source)
from prelude.RIO import fromFirst  #22 (line in Coconut source)
from prelude.RIO import gLogFuncClassic  #22 (line in Coconut source)
from prelude.RIO import gLogFuncL  #22 (line in Coconut source)
from prelude.RIO import glog  #22 (line in Coconut source)
from prelude.RIO import has  #22 (line in Coconut source)
from prelude.RIO import liftRIO  #22 (line in Coconut source)
from prelude.RIO import local  #22 (line in Coconut source)
from prelude.RIO import logDebug  #22 (line in Coconut source)
from prelude.RIO import logError  #22 (line in Coconut source)
from prelude.RIO import logFuncAccentColorsL  #22 (line in Coconut source)
from prelude.RIO import logFuncLogLevelColorsL  #22 (line in Coconut source)
from prelude.RIO import logFuncSecondaryColorL  #22 (line in Coconut source)
from prelude.RIO import logFuncUseColorL  #22 (line in Coconut source)
from prelude.RIO import logGeneric  #22 (line in Coconut source)
from prelude.RIO import logInfo  #22 (line in Coconut source)
from prelude.RIO import logInfoS  #22 (line in Coconut source)
from prelude.RIO import logOptionsHandle  #22 (line in Coconut source)
from prelude.RIO import logOptionsMemory  #22 (line in Coconut source)
from prelude.RIO import logOther  #22 (line in Coconut source)
from prelude.RIO import logOtherS  #22 (line in Coconut source)
from prelude.RIO import logSticky  #22 (line in Coconut source)
from prelude.RIO import logStickyDone  #22 (line in Coconut source)
from prelude.RIO import logWarn  #22 (line in Coconut source)
from prelude.RIO import mapRIO  #22 (line in Coconut source)
from prelude.RIO import mkGLogFunc  #22 (line in Coconut source)
from prelude.RIO import mkLogFunc  #22 (line in Coconut source)
from prelude.RIO import mkSimpleApp  #22 (line in Coconut source)
from prelude.RIO import modifySomeRef  #22 (line in Coconut source)
from prelude.RIO import newEmptyMVar  #22 (line in Coconut source)
from prelude.RIO import newIORef  #22 (line in Coconut source)
from prelude.RIO import newLogFunc  #22 (line in Coconut source)
from prelude.RIO import newSomeRef  #22 (line in Coconut source)
from prelude.RIO import noLogging  #22 (line in Coconut source)
from prelude.RIO import putMVar  #22 (line in Coconut source)
from prelude.RIO import readFileUtf8  #22 (line in Coconut source)
from prelude.RIO import readIORef  #22 (line in Coconut source)
from prelude.RIO import readSomeRef  #22 (line in Coconut source)
from prelude.RIO import runRIO  #22 (line in Coconut source)
from prelude.RIO import runSimpleApp  #22 (line in Coconut source)
from prelude.RIO import setLogAccentColors  #22 (line in Coconut source)
from prelude.RIO import setLogFormat  #22 (line in Coconut source)
from prelude.RIO import setLogLevelColors  #22 (line in Coconut source)
from prelude.RIO import setLogMinLevel  #22 (line in Coconut source)
from prelude.RIO import setLogMinLevelIO  #22 (line in Coconut source)
from prelude.RIO import setLogSecondaryColor  #22 (line in Coconut source)
from prelude.RIO import setLogTerminal  #22 (line in Coconut source)
from prelude.RIO import setLogUseColor  #22 (line in Coconut source)
from prelude.RIO import setLogUseLoc  #22 (line in Coconut source)
from prelude.RIO import setLogUseTime  #22 (line in Coconut source)
from prelude.RIO import setLogVerboseFormat  #22 (line in Coconut source)
from prelude.RIO import setLogVerboseFormatIO  #22 (line in Coconut source)
from prelude.RIO import takeMVar  #22 (line in Coconut source)
from prelude.RIO import throwIO  #22 (line in Coconut source)
from prelude.RIO import traceDisplay  #22 (line in Coconut source)
from prelude.RIO import traceDisplayIO  #22 (line in Coconut source)
from prelude.RIO import traceDisplayStack  #22 (line in Coconut source)
from prelude.RIO import traceShowStack  #22 (line in Coconut source)
from prelude.RIO import view  #22 (line in Coconut source)
from prelude.RIO import withLazyFileUtf8  #22 (line in Coconut source)
from prelude.RIO import withLogFunc  #22 (line in Coconut source)
from prelude.RIO import writeFileUtf8  #22 (line in Coconut source)
from prelude.RIO import writeFileUtf8Builder  #22 (line in Coconut source)
from prelude.RIO import writeIORef  #22 (line in Coconut source)
from prelude.RIO import writeSomeRef  #22 (line in Coconut source)
from prelude.RIO import _coconut_op_U2e_U7e  #22 (line in Coconut source)
from prelude.RIO import _coconut_op_U5e_U2e  #22 (line in Coconut source)
from prelude.RIO.Deque import dequeToList  #108 (line in Coconut source)
from prelude.RIO.Deque import dequeToVector  #108 (line in Coconut source)
from prelude.RIO.Deque import foldlDeque  #108 (line in Coconut source)
from prelude.RIO.Deque import foldrDeque  #108 (line in Coconut source)
from prelude.RIO.Deque import freezeDeque  #108 (line in Coconut source)
from prelude.RIO.Deque import getDequeSize  #108 (line in Coconut source)
from prelude.RIO.Deque import newDeque  #108 (line in Coconut source)
from prelude.RIO.Deque import popBackDeque  #108 (line in Coconut source)
from prelude.RIO.Deque import popFrontDeque  #108 (line in Coconut source)
from prelude.RIO.Deque import pushBackDeque  #108 (line in Coconut source)
from prelude.RIO.Deque import pushFrontDeque  #108 (line in Coconut source)
from prelude.RIO.Process import ExecutableNotFound  #112 (line in Coconut source)
from prelude.RIO.Process import ExecutableNotFoundAt  #112 (line in Coconut source)
from prelude.RIO.Process import PathsInvalidInPath  #112 (line in Coconut source)
from prelude.RIO.Process import ProcessContext  #112 (line in Coconut source)
from prelude.RIO.Process import augmentPath  #112 (line in Coconut source)
from prelude.RIO.Process import augmentPathMap  #112 (line in Coconut source)
from prelude.RIO.Process import doesExecutableExist  #112 (line in Coconut source)
from prelude.RIO.Process import envVarsL  #112 (line in Coconut source)
from prelude.RIO.Process import execSpawn  #112 (line in Coconut source)
from prelude.RIO.Process import exeSearchPathL  #112 (line in Coconut source)
from prelude.RIO.Process import findExecutable  #112 (line in Coconut source)
from prelude.RIO.Process import lookupEnvFromContext  #112 (line in Coconut source)
from prelude.RIO.Process import mkDefaultProcessContext  #112 (line in Coconut source)
from prelude.RIO.Process import mkProcessContext  #112 (line in Coconut source)
from prelude.RIO.Process import proc  #112 (line in Coconut source)
from prelude.RIO.Process import processContextL  #112 (line in Coconut source)
from prelude.RIO.Process import readProcess  #112 (line in Coconut source)
from prelude.RIO.Process import readProcessStdout_  #112 (line in Coconut source)
from prelude.RIO.Process import readProcess_  #112 (line in Coconut source)
from prelude.RIO.Process import resetExeCache  #112 (line in Coconut source)
from prelude.RIO.Process import runProcess_  #112 (line in Coconut source)
from prelude.RIO.Process import showProcessArgDebug  #112 (line in Coconut source)
from prelude.RIO.Process import withModifyEnvVars  #112 (line in Coconut source)
from prelude.RIO.Process import withProcessContextNoLogging  #112 (line in Coconut source)
from prelude.RIO.Process import withProcessWait  #112 (line in Coconut source)
from prelude.RIO.Process import waitExitCode  #112 (line in Coconut source)
from prelude.RIO.Process import withWorkingDir  #112 (line in Coconut source)
from prelude.RIO.Process import workingDirL  #112 (line in Coconut source)
from prelude.RIO.Time import getCurrentTime  #142 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #143 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #143 (line in Coconut source)
from prelude.System.Process.Typed import proc as plain_proc  #144 (line in Coconut source)
from prelude.tests.helpers import raised  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def run(m):  #148 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(asIO(m))  #148 (line in Coconut source)



@_coconut_tco  #151 (line in Coconut source)
def logged(change: _coconut.typing.Callable[[LogOptions], LogOptions], m) -> str:  #151 (line in Coconut source)
    """What m logs, with options that are changed from the ones for tests."""  #152 (line in Coconut source)
    ref, options = run(logOptionsMemory)  #153 (line in Coconut source)
    run(withLogFunc(change(options), lambda log: runRIO(log, m)))  #154 (line in Coconut source)
    return _coconut_tail_call_of(run)(readIORef(ref))  #155 (line in Coconut source)


# Logging:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logged)  #151 (line in Coconut source)


def test_logging():  #161 (line in Coconut source)
    assert logged(ident, (seqM)(logDebug("should not appear"), logInfo("should appear"))) == "should appear\n"  #162 (line in Coconut source)
    assert logged(_coconut_partial(setLogMinLevel, LevelDebug()), (seqM)(logDebug(1.5), logWarn("x"))) == "1.5\nx\n"  #163 (line in Coconut source)
    assert logged(_coconut_partial(setLogFormat, (_coconut_left_section(_coconut.operator.add, "[context] "))), logInfo("formatted")) == "[context] formatted\n"  #164 (line in Coconut source)
    assert logged(ident, logInfoS("tests", "should appear")) == "(tests) should appear\n"  #165 (line in Coconut source)
    verbose = _coconut_partial(setLogVerboseFormat, True)  #166 (line in Coconut source)
    assert logged(verbose, logInfoS("tests", "should appear")) == "[info] (tests) should appear\n"  #167 (line in Coconut source)
    assert logged(verbose, (seqM)(logInfo("yes"), noLogging(logInfo("no")))) == "[info] yes\n"  #168 (line in Coconut source)
    assert logged(verbose, (seqM)(logOther("fatal", "x"), logOtherS("odd", "s", "y"))) == "[fatal] x\n[odd] (s) y\n"  #169 (line in Coconut source)
    assert logged(verbose, (seqM)(logGeneric("", LevelError(), "x"), logError("y"))) == "[error] x\n[error] y\n"  #170 (line in Coconut source)



def test_sticky():  #173 (line in Coconut source)
    @do  #174 (line in Coconut source)
    async def messages() -> RIO[LogFunc, Unit]:  #175 (line in Coconut source)
        await logSticky("ABC")  #176 (line in Coconut source)
        await logDebug("should not appear")  #177 (line in Coconut source)
        await logInfo("should appear")  #178 (line in Coconut source)
        return logStickyDone("XYZ")  #179 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(messages, None, lambda: {"RIO": lambda: RIO, "LogFunc": lambda: LogFunc, "Unit": lambda: Unit})  #174 (line in Coconut source)


    erased = "\b\b\b   \b\b\b"  #181 (line in Coconut source)
    assert logged(ident, messages()) == f"ABC{erased}should appear\nABC{erased}XYZ\n"  #182 (line in Coconut source)
    assert logged(ident, (seqM)(logSticky("ö"), logStickyDone("."))) == "ö\b \b.\n"  #183 (line in Coconut source)
    assert logged(ident, (seqM)(logSticky("\x1b[31mABC\x1b[0m"), logStickyDone("."))) == f"\x1b[31mABC\x1b[0m{erased}.\n"  #184 (line in Coconut source)
# one that's left at the end gets a newline
    assert logged(ident, logSticky("ABC")) == "ABC\n"  #186 (line in Coconut source)
# and without a terminal, they're like any others
    assert logged(_coconut_partial(setLogTerminal, False), messages()) == "ABC\nshould appear\nXYZ\n"  #188 (line in Coconut source)



def test_options_that_change():  #191 (line in Coconut source)
    @do  #192 (line in Coconut source)
    async def levels() -> IO[str]:  #193 (line in Coconut source)
        ref, options = await logOptionsMemory  #194 (line in Coconut source)
        level = await newIORef(LevelDebug())  #195 (line in Coconut source)
        verbose = await newIORef(True)  #196 (line in Coconut source)
        await withLogFunc(  #197 (line in Coconut source)
            (setLogVerboseFormatIO)(asIO(readIORef(verbose)), (setLogMinLevelIO)(asIO(readIORef(level)), options)),  #198 (line in Coconut source)
            lambda log: runRIO(log, (seqM)((seqM)(  #199 (line in Coconut source)
                (seqM)((seqM)(  #200 (line in Coconut source)
            logDebug("yes"), writeIORef(level, LevelInfo())), logDebug("no")),  #199 (line in Coconut source)
                writeIORef(verbose, False)), logInfo("yes"))))  #200 (line in Coconut source)
        return readIORef(ref)  #202 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(levels, None, lambda: {"IO": lambda: IO, "str": lambda: str})  #192 (line in Coconut source)


    assert unIO(levels()) == "[debug] yes\nyes\n"  #204 (line in Coconut source)



def test_colors_times_and_places():  #207 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def decorated(options: LogOptions) -> LogOptions:  #208 (line in Coconut source)
        return _coconut_tail_call_of((setLogVerboseFormat))(True,  #209 (line in Coconut source)
            (setLogUseTime)(True,  #213 (line in Coconut source)
            (setLogUseLoc)(True,  #212 (line in Coconut source)
            (setLogUseColor)(True, options))))  #211 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorated, None, lambda: {"LogOptions": lambda: LogOptions})  #208 (line in Coconut source)


    out = logged(decorated, logWarn("careful"))  #217 (line in Coconut source)
    time = r"\d{4}-\d\d-\d\d \d\d:\d\d:\d\d\.\d{6}: "  #218 (line in Coconut source)
    place = r"\n@\([^\n]*test_rio\.(coco|py):\d+\)"  #219 (line in Coconut source)
    assert re.fullmatch(  #220 (line in Coconut source)
        fr"\x1b\[90m{time}\x1b\[33m\[warn\] \x1b\[0mcareful\x1b\[90m{place}\x1b\[0m\n", out  #221 (line in Coconut source)
        ) is not None, out  #222 (line in Coconut source)

    changed = (  #224 (line in Coconut source)
        _coconut_base_compose(decorated,  #225 (line in Coconut source)
        (_coconut_partial(setLogUseTime, False), 0, False),  #226 (line in Coconut source)
        (_coconut_partial(setLogUseLoc, False), 0, False),  #227 (line in Coconut source)
        (_coconut_lambda_partial(setLogLevelColors, lambda level: "<warn>" if level == LevelWarn() else "<other>"), 0, False),  #228 (line in Coconut source)
        (_coconut_partial(setLogSecondaryColor, "<second>"), 0, False),  #229 (line in Coconut source)
        (_coconut_partial(setLogAccentColors, "<{}>".format), 0, False)))  #230 (line in Coconut source)
    assert logged(changed, (seqM)(logWarn("careful"), logInfo("x"))) == (  #232 (line in Coconut source)
        "<warn>[warn] \x1b[0mcareful\x1b[0m\n<other>[info] \x1b[0mx\x1b[0m\n")  #233 (line in Coconut source)

    @do  #236 (line in Coconut source)
    async def colors() -> RIO[LogFunc, Unit]:  #237 (line in Coconut source)
        use = await view(logFuncUseColorL)  #238 (line in Coconut source)
        level = await view(logFuncLogLevelColorsL)  #239 (line in Coconut source)
        second = await view(logFuncSecondaryColorL)  #240 (line in Coconut source)
        accents = await view(logFuncAccentColorsL)  #241 (line in Coconut source)
        return logInfo(f"{use} {level(LevelInfo())} {second} {accents(3)}")  #242 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(colors, None, lambda: {"RIO": lambda: RIO, "LogFunc": lambda: LogFunc, "Unit": lambda: Unit})  #236 (line in Coconut source)


    assert "True <other> <second> <3>" in logged(changed, colors())  #244 (line in Coconut source)
    assert run(runRIO(mkLogFunc(lambda *_: pure(())), view(logFuncUseColorL))) is False  #245 (line in Coconut source)



class NotATerminal(io.TextIOWrapper):  #248 (line in Coconut source)
    pass  #249 (line in Coconut source)


def test_handles():  #252 (line in Coconut source)
    out = NotATerminal(io.BytesIO(), encoding="ascii")  #253 (line in Coconut source)

    @do  #255 (line in Coconut source)
    async def main() -> IO[Unit]:  #256 (line in Coconut source)
        options = await logOptionsHandle(out, False)  #257 (line in Coconut source)
        return withLogFunc(options, lambda log: runRIO(log, (seqM)(logInfo("‘quoted’"), logSticky("x"))))  #258 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(main, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #255 (line in Coconut source)


    unIO(main())  #260 (line in Coconut source)
    assert out.buffer.getvalue() == b"`quoted'\nx\n"  # type: ignore  #261 (line in Coconut source)
    out.close()  #262 (line in Coconut source)
    assert (isinstance)(raised(lambda: run(logOptionsHandle(out, False))), OSError)  #263 (line in Coconut source)

    verbose_out = io.StringIO()  #265 (line in Coconut source)
    log, done = run(newLogFunc(run(logOptionsHandle(verbose_out, True))))  #266 (line in Coconut source)
    run((seqM)(runRIO(log, logDebug("x")), done))  #267 (line in Coconut source)
    assert re.match(r"\d{4}-.*: \[debug\] x\n@\(.*test_rio", verbose_out.getvalue()) is not None  #268 (line in Coconut source)



def test_log_funcs_are_monoids():  #271 (line in Coconut source)
    seen: list = []  #272 (line in Coconut source)

    @_coconut_tco  #274 (line in Coconut source)
    def to_list(name: str) -> LogFunc:  #274 (line in Coconut source)
        return _coconut_tail_call_of(mkLogFunc)(lambda stack, src, level, msg: IO(lambda: seen.append((name, src, level, msg)) or ()))  #275 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(to_list, None, lambda: {"str": lambda: str, "LogFunc": lambda: LogFunc})  #274 (line in Coconut source)


    both = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(to_list("a"), mempty), to_list("b"))  #277 (line in Coconut source)
    run(runRIO(both, logInfoS("s", "x")))  #278 (line in Coconut source)
    assert seen == [("a", "s", LevelInfo(), "x"), ("b", "s", LevelInfo(), "x")]  #279 (line in Coconut source)



class _coconut_union_Event(_coconut.union_base):  #282 (line in Coconut source)
    __slots__ = ()  #282 (line in Coconut source)
    if TYPE_CHECKING:  #282 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Started], _coconut.typing.Type[Failed]], ...]]'  #282 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Event]]'  #282 (line in Coconut source)
    else:  #282 (line in Coconut source)
        _coconut_union_variants = ('Started', 'Failed')  #282 (line in Coconut source)

    if TYPE_CHECKING:  #287 (line in Coconut source)
        def __display__(self: Event) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #287 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #287 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: Event) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #287 (line in Coconut source)
            if _coconut.isinstance(self, Started) or _coconut.isinstance(self, Failed):  #287 (line in Coconut source)
                pass  #287 (line in Coconut source)
            else:  #287 (line in Coconut source)
                _coconut.match_must_be_total(self)  #287 (line in Coconut source)

    else:  #287 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'str'}, classdict=_coconut.locals())  #287 (line in Coconut source)
        def __display__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #287 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #287 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #287 (line in Coconut source)
            if TYPE_CHECKING:  #287 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #287 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
            if not _coconut_match_check_0:  #289 (line in Coconut source)
                if TYPE_CHECKING:  #289 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #289 (line in Coconut source)
                    name = _coconut_sentinel  #289 (line in Coconut source)
                if _coconut_match_args_len == 1:  #289 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #289 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Started):  #289 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Started and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Started, 'Started', 1)  #289 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #289 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_1[0]  #289 (line in Coconut source)
                            if not _coconut_match_kwargs:  #289 (line in Coconut source)
                                _coconut_match_check_0 = True  #289 (line in Coconut source)
                if _coconut_match_check_0:  #289 (line in Coconut source)
                    name = _coconut_match_set_name_name  #289 (line in Coconut source)

                    return f"started {name}"  #289 (line in Coconut source)

            if not _coconut_match_check_0:  #290 (line in Coconut source)
                if TYPE_CHECKING:  #290 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #290 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #290 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut_sentinel  #290 (line in Coconut source)
                    name = _coconut_sentinel  #290 (line in Coconut source)
                    code = _coconut_sentinel  #290 (line in Coconut source)
                if _coconut_match_args_len == 1:  #290 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #290 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Failed):  #290 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Failed and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, Failed, 'Failed', 2)  #290 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #290 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_3[0]  #290 (line in Coconut source)
                            _coconut_match_set_name_code = _coconut_match_temp_3[1]  #290 (line in Coconut source)
                            if not _coconut_match_kwargs:  #290 (line in Coconut source)
                                _coconut_match_check_0 = True  #290 (line in Coconut source)
                if _coconut_match_check_0:  #290 (line in Coconut source)
                    name = _coconut_match_set_name_name  #290 (line in Coconut source)
                    code = _coconut_match_set_name_code  #290 (line in Coconut source)

                    return f"{name} failed: {code}"  #290 (line in Coconut source)


            if _coconut_match_check_0 is False:  #287 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __display__:', _coconut_match_args, _coconut_match_kwargs)  #287 (line in Coconut source)




    @_coconut_tco  #292 (line in Coconut source)
    def __getLogLevel__(self: Event):  # pyright: ignore[reportGeneralTypeIssues]  #292 (line in Coconut source)
        if (isinstance)(self, Failed):  #292 (line in Coconut source)
            return _coconut_tail_call_of(LevelError)()  #292 (line in Coconut source)
        return _coconut_tail_call_of(LevelInfo)()  #292 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #282 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Event'))(_coconut_union_Event)  #282 (line in Coconut source)
class Started(_coconut_union_Event, _coconut.typing.NamedTuple("Started", [("name", 'str')]), _coconut.union_variant):  #283 (line in Coconut source)
    __slots__ = ()  #283 (line in Coconut source)
    _coconut_is_data = True  #283 (line in Coconut source)
    __match_args__ = ('name',)  #283 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #283 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #283 (line in Coconut source)
    def __eq__(self, other):  #283 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #283 (line in Coconut source)
    def __hash__(self):  #283 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #283 (line in Coconut source)
    if not TYPE_CHECKING:  #283 (line in Coconut source)
        name: str  #283 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #283 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #283 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #283 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #283 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #283 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #283 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #283 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #283 (line in Coconut source)
class Failed(_coconut_union_Event, _coconut.typing.NamedTuple("Failed", [("name", 'str'), ("code", 'int')]), _coconut.union_variant):  #284 (line in Coconut source)
    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ('name', 'code')  #284 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        name: str  #284 (line in Coconut source)
        code: int  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #284 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, code,) = _coconut.data_field_getters(2)  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'code'))  #284 (line in Coconut source)

if TYPE_CHECKING:  #282 (line in Coconut source)
    Event = Started | Failed  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    _coconut_union_Event.__union_variants__ = (Started, Failed)  #282 (line in Coconut source)
    _coconut_union_Event.__union__ = _coconut_union_Event  #282 (line in Coconut source)
    Event = _coconut_union_Event  #282 (line in Coconut source)

def test_messages_of_any_type():  #295 (line in Coconut source)
    seen: list = []  #296 (line in Coconut source)
    events = mkGLogFunc(lambda stack, event: IO(lambda: seen.append(event) or ()))  #297 (line in Coconut source)
    only_failures = contramapMaybeGLogFunc(lambda e: Just(e.code) if (isinstance)(e, Failed) else nothing, events)  #298 (line in Coconut source)
    run(runRIO((_coconut_op_U3c_U3e)(only_failures, events), (seqM)(glog(Started("x")), glog(Failed("x", 3)))))  #299 (line in Coconut source)
    assert seen == [Started("x"), 3, Failed("x", 3)]  #300 (line in Coconut source)
    run(runRIO(contramap(len, events), glog("four")))  #301 (line in Coconut source)
    assert seen[-1] == 4, _coconut_assert_msg('seen[-1] == 4', 'seen[-1]', seen[-1])  #302 (line in Coconut source)

    ref, options = run(logOptionsMemory)  #304 (line in Coconut source)
    run(withLogFunc(setLogVerboseFormat(True, options), lambda log: runRIO(  #305 (line in Coconut source)
        gLogFuncClassic(log), (seqM)(glog(Started("x")), glog(Failed("x", 3))))))  #306 (line in Coconut source)
    assert run(readIORef(ref)) == "[info] started x\n[error] x failed: 3\n"  #308 (line in Coconut source)
    assert view(gLogFuncL, events) is events  #309 (line in Coconut source)


# Environments:



class Config(_coconut.typing.NamedTuple("Config", [("name", 'str'), ("depth", 'int')])):  #315 (line in Coconut source)
    __slots__ = ()  #315 (line in Coconut source)
    _coconut_is_data = True  #315 (line in Coconut source)
    __match_args__ = ('name', 'depth')  #315 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #315 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #315 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #315 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #315 (line in Coconut source)
    def __eq__(self, other):  #315 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #315 (line in Coconut source)
    def __hash__(self):  #315 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #315 (line in Coconut source)
    if not TYPE_CHECKING:  #315 (line in Coconut source)
        name: str  #315 (line in Coconut source)
        depth: int  #315 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #315 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #315 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #315 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #315 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #315 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, depth,) = _coconut.data_field_getters(2)  #315 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #315 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'depth'))  #315 (line in Coconut source)

class App(_coconut.typing.NamedTuple("App", [("log", 'LogFunc'), ("config", 'Config')])):  #317 (line in Coconut source)
    __slots__ = ()  #317 (line in Coconut source)
    _coconut_is_data = True  #317 (line in Coconut source)
    __match_args__ = ('log', 'config')  #317 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #317 (line in Coconut source)
    def __eq__(self, other):  #317 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #317 (line in Coconut source)
    def __hash__(self):  #317 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #317 (line in Coconut source)
    if not TYPE_CHECKING:  #317 (line in Coconut source)
        log: LogFunc  #317 (line in Coconut source)
        config: Config  #317 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #317 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #317 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #317 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #317 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #317 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (log, config,) = _coconut.data_field_getters(2)  #317 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #317 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('log', 'config'))  #317 (line in Coconut source)

class Nested(_coconut.typing.NamedTuple("Nested", [("app", 'App'), ("n", 'int')])):  #319 (line in Coconut source)
    __slots__ = ()  #319 (line in Coconut source)
    _coconut_is_data = True  #319 (line in Coconut source)
    __match_args__ = ('app', 'n')  #319 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #319 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #319 (line in Coconut source)
    def __eq__(self, other):  #319 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #319 (line in Coconut source)
    def __hash__(self):  #319 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #319 (line in Coconut source)
    if not TYPE_CHECKING:  #319 (line in Coconut source)
        app: App  #319 (line in Coconut source)
        n: int  #319 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #319 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #319 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #319 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #319 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #319 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (app, n,) = _coconut.data_field_getters(2)  #319 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #319 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('app', 'n'))  #319 (line in Coconut source)

class Two(_coconut.typing.NamedTuple("Two", [("first", 'Config'), ("second", 'Config')])):  #321 (line in Coconut source)
    __slots__ = ()  #321 (line in Coconut source)
    _coconut_is_data = True  #321 (line in Coconut source)
    __match_args__ = ('first', 'second')  #321 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #321 (line in Coconut source)
    def __eq__(self, other):  #321 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #321 (line in Coconut source)
    def __hash__(self):  #321 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #321 (line in Coconut source)
    if not TYPE_CHECKING:  #321 (line in Coconut source)
        first: Config  #321 (line in Coconut source)
        second: Config  #321 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #321 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #321 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #321 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #321 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #321 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #321 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #321 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #321 (line in Coconut source)


class Chosen(_coconut.typing.NamedTuple("Chosen", [("first", 'Config'), ("second", 'Config')])):  #324 (line in Coconut source)
    __slots__ = ()  #324 (line in Coconut source)
    _coconut_is_data = True  #324 (line in Coconut source)
    __match_args__ = ('first', 'second')  #324 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #324 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #324 (line in Coconut source)
    def __eq__(self, other):  #324 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #324 (line in Coconut source)
    def __hash__(self):  #324 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #324 (line in Coconut source)
    if not TYPE_CHECKING:  #324 (line in Coconut source)
        first: Config  #324 (line in Coconut source)
        second: Config  #324 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #324 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #324 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #324 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #324 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #324 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #324 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #324 (line in Coconut source)

    @staticmethod  #325 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def __configL__():  #326 (line in Coconut source)
        return _coconut_tail_call_of(field)("second")  #326 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #326 (line in Coconut source)

class WithChosen(_coconut.typing.NamedTuple("WithChosen", [("n", 'int'), ("chosen", 'Chosen')])):  #329 (line in Coconut source)
    __slots__ = ()  #329 (line in Coconut source)
    _coconut_is_data = True  #329 (line in Coconut source)
    __match_args__ = ('n', 'chosen')  #329 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #329 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #329 (line in Coconut source)
    def __eq__(self, other):  #329 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #329 (line in Coconut source)
    def __hash__(self):  #329 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #329 (line in Coconut source)
    if not TYPE_CHECKING:  #329 (line in Coconut source)
        n: int  #329 (line in Coconut source)
        chosen: Chosen  #329 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #329 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #329 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #329 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #329 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #329 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n, chosen,) = _coconut.data_field_getters(2)  #329 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #329 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n', 'chosen'))  #329 (line in Coconut source)


@dataclasses.dataclass(frozen=True)  #332 (line in Coconut source)
class Plain():  #333 (line in Coconut source)
    config: Config  #334 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #334 (line in Coconut source)

configL = has(Config, "HasConfig", "__configL__")  #337 (line in Coconut source)


def test_has():  #340 (line in Coconut source)
    config = Config("x", 1)  #341 (line in Coconut source)
    silent = LogFunc.__mempty__()  #342 (line in Coconut source)
    environments = [config, App(silent, config), Nested(App(silent, config), 3), Plain(config),  #343 (line in Coconut source)
        Chosen(Config("y", 2), config), WithChosen(3, Chosen(Config("y", 2), config))]  #344 (line in Coconut source)
    assert [(_coconut_op_U5e_U2e)(env, configL) for env in environments] == [config,] * 6  #345 (line in Coconut source)
    other = Config("z", 5)  #346 (line in Coconut source)
    assert [(_coconut_op_U5e_U2e)((((_coconut_op_U2e_U7e)(configL, other))(env)), configL) for env in environments] == [other,] * 6  #347 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(configL, other))(Nested(App(silent, config), 3))) == Nested(App(silent, other), 3)  #348 (line in Coconut source)
    assert (((_coconut_op_U2e_U7e)(configL, other))(WithChosen(3, Chosen(config, config)))) == WithChosen(3, Chosen(config, other))  #349 (line in Coconut source)
    assert "HasConfig" in str(raised(lambda: view(configL, (1, 2))))  #350 (line in Coconut source)
    assert "__configL__" in str(raised(lambda: view(configL, Two(config, config))))  #351 (line in Coconut source)



def config_of(app: App) -> Config:  #354 (line in Coconut source)
    return app.config  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(config_of)  #354 (line in Coconut source)


def test_rio():  #357 (line in Coconut source)
    app = App(LogFunc.__mempty__(), Config("x", 1))  #358 (line in Coconut source)

    @do  #360 (line in Coconut source)
    async def work(n: int) -> RIO[App, str]:  #361 (line in Coconut source)
        name = await asks(((lambda _coconut_obj: _coconut_obj.config.name) if TYPE_CHECKING else _coconut.operator.attrgetter("config.name")))  #362 (line in Coconut source)
        depth = await mapRIO(config_of, asks(((lambda _coconut_obj: _coconut_obj.depth) if TYPE_CHECKING else _coconut.operator.attrgetter("depth"))))  #363 (line in Coconut source)
        deeper = await local((_coconut_op_U2e_U7e)(configL, Config("y", 9)), view(configL))  #364 (line in Coconut source)
        await logInfo(name)  #365 (line in Coconut source)
        return pure(f"{name}{depth + n}{deeper.name}")  #366 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(work, None, lambda: {"int": lambda: int, "RIO": lambda: RIO, "App": lambda: App, "str": lambda: str})  #360 (line in Coconut source)


    assert unIO(runRIO(app, work(3))) == "x4y"  #368 (line in Coconut source)
    assert unIO(runRIO(app, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(work(3), work(4)), mempty))) == "x4yx5y"  #369 (line in Coconut source)

    @do  #371 (line in Coconut source)
    async def in_state() -> StateT[int, RIO, str]:  #372 (line in Coconut source)
        await modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #373 (line in Coconut source)
        s = await get  #374 (line in Coconut source)
        result = await liftRIO(work(s))  #375 (line in Coconut source)
        return pure(result)  #376 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(in_state, None, lambda: {"StateT": lambda: StateT, "int": lambda: int, "RIO": lambda: RIO, "str": lambda: str})  #371 (line in Coconut source)


    assert unIO(runRIO(app, runStateT(in_state(), 5))) == ("x7y", 6)  #378 (line in Coconut source)

    @do  #380 (line in Coconut source)
    async def unlifted() -> RIO[App, (_coconut.typing.Tuple[str, str])]:  #381 (line in Coconut source)
        var = await newEmptyMVar  #382 (line in Coconut source)
        await forkIO(work(1).__bind__(_coconut_partial(putMVar, var)))  #383 (line in Coconut source)
        from_thread = await takeMVar(var)  #384 (line in Coconut source)
        caught = await catchAny((seqM)(throwIO(ValueError("no")), work(1)), lambda e: work(len(str(e))))  #385 (line in Coconut source)
        return pure((from_thread, caught))  #386 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlifted, None, lambda: {"RIO": lambda: RIO, "App": lambda: App, "_coconut": lambda: _coconut, "str": lambda: str})  #380 (line in Coconut source)


    assert unIO(runRIO(app, unlifted())) == ("x2y", "x3y")  #388 (line in Coconut source)

# long loops don't overflow the stack
    @do  #391 (line in Coconut source)
    async def counting(ref, n: int) -> RIO[App, Unit]:  #392 (line in Coconut source)
        await modifySomeRef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))  #393 (line in Coconut source)
        return when(n > 1, counting(ref, n - 1))  #394 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(counting, None, lambda: {"int": lambda: int, "RIO": lambda: RIO, "App": lambda: App, "Unit": lambda: Unit})  #391 (line in Coconut source)


    counter = run(newSomeRef(0))  #396 (line in Coconut source)
    unIO(runRIO(app, counting(counter, 20000)))  #397 (line in Coconut source)
    assert run(readSomeRef(counter)) == 20000  #398 (line in Coconut source)



def test_writer():  #401 (line in Coconut source)
    ref = run(newSomeRef(""))  #402 (line in Coconut source)
    unIO(runRIO(ref, (seqM)(tell("hello\n"), tell("world\n"))))  #403 (line in Coconut source)
    assert run(readSomeRef(ref)) == "hello\nworld\n"  #404 (line in Coconut source)

    ref2 = run(newSomeRef(""))  #406 (line in Coconut source)
    assert unIO(runRIO(ref2, listen((seqM)(tell("hello\n"), tell("world\n"))))) == ((), "hello\nworld\n")  #407 (line in Coconut source)
    assert run(readSomeRef(ref2)) == ""  #408 (line in Coconut source)

    ref3 = run(newSomeRef(""))  #410 (line in Coconut source)

    @do  #412 (line in Coconut source)
    async def shouted() -> RIO[SomeRef[str], (_coconut.typing.Tuple[int, _coconut.typing.Callable[[str], str]])]:  #413 (line in Coconut source)
        await tell("hello\n")  #414 (line in Coconut source)
        return pure((3, (_coconut_complex_partial(_coconut.operator.add, {1: "!"}, 2, ()))))  #415 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouted, None, lambda: {"RIO": lambda: RIO, "SomeRef": lambda: SomeRef, "str": lambda: str, "_coconut": lambda: _coconut, "int": lambda: int})  #412 (line in Coconut source)


    assert unIO(runRIO(ref3, pass_(shouted()))) == 3  #417 (line in Coconut source)
    assert run(readSomeRef(ref3)) == "hello\n!"  #418 (line in Coconut source)



class StateAndOutput(_coconut.typing.NamedTuple("StateAndOutput", [("n", 'SomeRef[int]'), ("out", 'SomeRef[T.List[int]]')])):  #421 (line in Coconut source)
    __slots__ = ()  #421 (line in Coconut source)
    _coconut_is_data = True  #421 (line in Coconut source)
    __match_args__ = ('n', 'out')  #421 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #421 (line in Coconut source)
    def __eq__(self, other):  #421 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #421 (line in Coconut source)
    def __hash__(self):  #421 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        n: SomeRef[int]  #421 (line in Coconut source)
        out: SomeRef[T.List[int]]  #421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #421 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #421 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #421 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n, out,) = _coconut.data_field_getters(2)  #421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #421 (line in Coconut source)

    @staticmethod  #422 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def __stateRefL__():  #423 (line in Coconut source)
        return _coconut_tail_call_of(field)("n")  #423 (line in Coconut source)


    @staticmethod  #425 (line in Coconut source)
    @_coconut_tco  #426 (line in Coconut source)
    def __writeRefL__():  #426 (line in Coconut source)
        return _coconut_tail_call_of(field)("out")  #426 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n', 'out'))  #426 (line in Coconut source)

def test_state():  #429 (line in Coconut source)
    ref = run(newSomeRef(""))  #430 (line in Coconut source)
    assert unIO(runRIO(ref, (seqM)(put("hello world"), get))) == "hello world"  #431 (line in Coconut source)
    assert unIO(runRIO(ref, state(lambda s: (len(s), "Hello World!")))) == 11  #432 (line in Coconut source)
    assert run(readSomeRef(ref)) == "Hello World!"  #433 (line in Coconut source)
    run(writeSomeRef(ref, "x"))  #434 (line in Coconut source)
    assert run(readSomeRef(ref)) == "x"  #435 (line in Coconut source)

    @do  #437 (line in Coconut source)
    async def both() -> RIO[StateAndOutput, int]:  #438 (line in Coconut source)
        n = await get  #439 (line in Coconut source)
        await tell([n,])  #440 (line in Coconut source)
        await put(n * 2)  #441 (line in Coconut source)
        after = await get  #442 (line in Coconut source)
        return pure(after)  #443 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both, None, lambda: {"RIO": lambda: RIO, "StateAndOutput": lambda: StateAndOutput, "int": lambda: int})  #437 (line in Coconut source)


    env = StateAndOutput(run(newSomeRef(3)), run(newSomeRef([1,])))  #445 (line in Coconut source)
    assert unIO(runRIO(env, both())) == 6  #446 (line in Coconut source)
    assert run(readSomeRef(env.out)) == [1, 3]  #447 (line in Coconut source)


# Small things:



def test_display():  #453 (line in Coconut source)
    assert [display(x) for x in ["x", 3, 1.5, ValueError("no"), Started("y")]] == ["x", "3", "1.5", "no", "started y"]  #454 (line in Coconut source)
    assert display(plain_proc("ls", ["a b",])) == 'Raw command: ls "a b"\n'  #455 (line in Coconut source)
    assert displayShow("x") == '"x"'  #456 (line in Coconut source)
    assert displayBytesUtf8(b"\xc3\xb6\xff") == "ö�"  #457 (line in Coconut source)
    assert (isinstance)(raised(lambda: display([1,])), TypeError)  #458 (line in Coconut source)



def test_extra(tmp_path):  #461 (line in Coconut source)
    assert fromFirst(3, First(nothing)) == 3  #462 (line in Coconut source)
    assert fromFirst(3, First(Just(4))) == 4  #463 (line in Coconut source)
    assert unIO(foldMapM(lambda x: IO.__pure__([x, x]), [1, 2])) == [1, 1, 2, 2]  #464 (line in Coconut source)
    assert unIO(forMaybeA([1, 2, 3], lambda x: IO.__pure__(Just(x * 2) if x != 2 else nothing))) == [2, 6]  #465 (line in Coconut source)
    path = str(tmp_path / "x")  #466 (line in Coconut source)
    assert run((seqM)(writeFileUtf8(path, "ö"), readFileUtf8(path))) == "ö"  #467 (line in Coconut source)
    assert run((seqM)(writeFileUtf8Builder(path, "öö"), withLazyFileUtf8(path, _coconut_base_compose(len, (pure, 0, False))))) == 2  #468 (line in Coconut source)
    assert run(getCurrentTime) <= run(getCurrentTime)  #469 (line in Coconut source)



def test_trace(capsys):  #472 (line in Coconut source)
    assert traceDisplay(3, 4) == 4  #473 (line in Coconut source)
    run(traceDisplayIO("x"))  #474 (line in Coconut source)
    assert capsys.readouterr().err == "3\nx\n"  #475 (line in Coconut source)
    assert traceDisplayStack("x", 1) + traceShowStack("y", 2) == 3  #476 (line in Coconut source)
    err = capsys.readouterr().err  #477 (line in Coconut source)
    stack = "\nCallStack (from HasCallStack):\n  test_trace, called at "  #478 (line in Coconut source)
    assert err.startswith("x" + stack) and '\n"y"' + stack in err  #479 (line in Coconut source)


# Deques:



def test_deque():  #485 (line in Coconut source)
    @do  #486 (line in Coconut source)
    async def main() -> IO[list]:  #487 (line in Coconut source)
        dq = await newDeque  #488 (line in Coconut source)
        empty_ = await popFrontDeque(dq)  #489 (line in Coconut source)
        await mapM_(_coconut_partial(pushBackDeque, dq), range(50))  #490 (line in Coconut source)
        await mapM_(_coconut_partial(pushFrontDeque, dq), range(50, 100))  #491 (line in Coconut source)
        front = await popFrontDeque(dq)  #492 (line in Coconut source)
        back = await popBackDeque(dq)  #493 (line in Coconut source)
        n = await getDequeSize(dq)  #494 (line in Coconut source)
        left = await foldlDeque(lambda acc, x: pure([*acc, x]), [], dq)  #495 (line in Coconut source)
        right = await foldrDeque(lambda x, acc: pure([x, *acc]), [], dq)  #496 (line in Coconut source)
        items = await dequeToList(dq)  #497 (line in Coconut source)
        frozen = await freezeDeque(dq)  #498 (line in Coconut source)
        vector = await dequeToVector(dq)  #499 (line in Coconut source)
        return pure([empty_, front, back, n, left == right == items == list(frozen) == list(vector), items])  #500 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(main, None, lambda: {"IO": lambda: IO, "list": lambda: list})  #486 (line in Coconut source)


    expected = [*range(98, 49, -1), *range(49)]  #502 (line in Coconut source)
    assert unIO(main()) == [nothing, Just(99), Just(49), 98, True, expected]  #503 (line in Coconut source)


# Processes:



@_coconut_tco  #509 (line in Coconut source)
def with_context(m):  #509 (line in Coconut source)
    return _coconut_tail_call_of(run)(withProcessContextNoLogging(m))  #509 (line in Coconut source)



def test_processes(tmp_path):  #512 (line in Coconut source)
    run(runSimpleApp((seqM)(logDebug("logging allowed"), proc("true", [], runProcess_))))  #513 (line in Coconut source)
    assert with_context(proc("echo", ["hello",], readProcess_)) == (b"hello\n", b"")  #514 (line in Coconut source)
    directory = str(tmp_path / "made" / "here")  #515 (line in Coconut source)
    assert with_context(withWorkingDir(directory, proc("pwd", ["-P",], readProcessStdout_))).decode().strip() == (  #516 (line in Coconut source)
        os.path.realpath(directory))  #517 (line in Coconut source)
    in_env = withModifyEnvVars(  #519 (line in Coconut source)
        lambda env: {**env, "GREETING": "hi"}, proc("sh", ["-c", "echo $GREETING; exit 3"], readProcess))  #520 (line in Coconut source)
    assert with_context(in_env) == (ExitFailure(3), b"hi\n", b"")  #522 (line in Coconut source)
    assert with_context(withModifyEnvVars(lambda env: {**env, "A": "b"}, lookupEnvFromContext("A"))) == Just("b")  #523 (line in Coconut source)
    assert with_context(lookupEnvFromContext("SURELY_NOT_SET")) == nothing  #524 (line in Coconut source)
    waited = proc("sh", ["-c", "exit 4"], lambda pc: withProcessWait(pc, waitExitCode))  #525 (line in Coconut source)
    assert with_context(waited) == ExitFailure(4)  #526 (line in Coconut source)



def test_process_logs(tmp_path):  #529 (line in Coconut source)
    ref, options = run(logOptionsMemory)  #530 (line in Coconut source)
    echo = proc("echo", ["a b", ""], readProcess_)  #531 (line in Coconut source)
    run(withLogFunc(setLogMinLevel(LevelDebug(), options), lambda log: mkSimpleApp(log).__bind__(lambda app: runRIO(  #532 (line in Coconut source)
        app, withWorkingDir(str(tmp_path), echo)))))  #533 (line in Coconut source)
    command = r'\S*/echo "a b" ""'  #535 (line in Coconut source)
    pattern = fr"Run process within {re.escape(str(tmp_path))}: {command}\nProcess finished in \d+ms: {command}\n"  #536 (line in Coconut source)
    assert re.fullmatch(pattern, run(readIORef(ref))) is not None  #537 (line in Coconut source)



def test_finding_programs(tmp_path):  #540 (line in Coconut source)
    program = tmp_path / "program"  #541 (line in Coconut source)
    program.write_text("#!/bin/sh\necho mine\n")  #542 (line in Coconut source)
    pc: ProcessContext = run(mkProcessContext({"PATH": f"/nowhere:{tmp_path}"}))  #543 (line in Coconut source)
    @_coconut_tco  #544 (line in Coconut source)
    def within(m):  #544 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(runRIO(pc, m))  #544 (line in Coconut source)

    not_found = Left(ExecutableNotFound("program", ("/nowhere", str(tmp_path))))  #545 (line in Coconut source)
    assert within(findExecutable("program")) == not_found  #546 (line in Coconut source)
    program.chmod(0o755)  #547 (line in Coconut source)
# it remembers what it couldn't find
    assert within(findExecutable("program")) == not_found  #549 (line in Coconut source)
    assert within((seqM)(resetExeCache, findExecutable("program"))) == Right(str(program))  #550 (line in Coconut source)
    assert within(doesExecutableExist("program")) is True  #551 (line in Coconut source)
    assert within(doesExecutableExist("ls")) is False  #552 (line in Coconut source)
    assert within(findExecutable(str(program))) == Right(str(program))  #553 (line in Coconut source)
    assert within(findExecutable("./no-such")) == Left(ExecutableNotFoundAt("./no-such"))  #554 (line in Coconut source)
    assert str(not_found.x).startswith("Executable named program not found on path: [\"/nowhere\"")  #555 (line in Coconut source)
    assert within(view(exeSearchPathL)) == ("/nowhere", str(tmp_path))  #556 (line in Coconut source)
    assert within(view(envVarsL)) == {"PATH": f"/nowhere:{tmp_path}"}  #557 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)((((_coconut_op_U2e_U7e)(workingDirL, Just("/")))(pc)), workingDirL) == Just("/")  #558 (line in Coconut source)
    assert ((_coconut_op_U5e_U2e)(run(mkSimpleApp(LogFunc.__mempty__(), pc)), processContextL)) == pc  #559 (line in Coconut source)
    assert "PATH" in ((_coconut_op_U5e_U2e)(run(mkDefaultProcessContext), envVarsL))  #560 (line in Coconut source)
    missing = raised(lambda: with_context(proc("no-such-program", [], runProcess_)))  #561 (line in Coconut source)
    assert (isinstance)(missing, ExecutableNotFound)  #562 (line in Coconut source)



def test_paths():  #565 (line in Coconut source)
    assert augmentPath(["/a/", "/b"], Just("/c:/d")) == Right("/a:/b:/c:/d")  #566 (line in Coconut source)
    assert augmentPath(["/a",], nothing) == Right("/a")  #567 (line in Coconut source)
    assert augmentPath(["/a:b", "/c"], nothing) == Left(PathsInvalidInPath(["/a:b",]))  #568 (line in Coconut source)
    assert augmentPathMap(["/a",], {"PATH": "/b", "X": "y"}) == Right({"PATH": "/a:/b", "X": "y"})  #569 (line in Coconut source)
    assert [showProcessArgDebug(s) for s in ["x", "", "a b", 'a"b']] == ["x", '""', '"a b"', '"a\\"b"']  #570 (line in Coconut source)



def test_exec():  #573 (line in Coconut source)
    code = raised(lambda: with_context(execSpawn("sh", ["-c", "exit 5"])))  #574 (line in Coconut source)
    assert (isinstance)(code, SystemExit) and code.code == 5  #575 (line in Coconut source)
    program = """
from prelude.RIO import runSimpleApp
from prelude.RIO.Process import exec, withModifyEnvVars, withWorkingDir
from prelude.base.io import unIO, asIO
print("before")
m = exec("sh", ["-c", "echo $X $PWD; exit 6"])
unIO(asIO(runSimpleApp(withWorkingDir("/", withModifyEnvVars(lambda env: {**env, "X": "y"}, m)))))
print("after")
"""  #584 (line in Coconut source)
    done = subprocess.run([sys.executable, "-c", program], capture_output=True, text=True)  #585 (line in Coconut source)
    assert (done.returncode, done.stdout) == (6, "before\ny /\n"), done.stderr  #586 (line in Coconut source)



def test_exit_codes():  #589 (line in Coconut source)
    from prelude.RIO import exitFailure  #590 (line in Coconut source)
    from prelude.RIO import exitSuccess  #590 (line in Coconut source)
    from prelude.RIO import exitWith  #590 (line in Coconut source)
    codes = [  #591 (line in Coconut source)
        getattr(raised(lambda: with_context(m)), "code") for m in [exitFailure, exitSuccess, exitWith(ExitFailure(9))]]  #592 (line in Coconut source)
    assert codes == [1, 0, 9]  #594 (line in Coconut source)
    assert with_context(proc("true", [], readProcess))[0] == ExitSuccess()  #595 (line in Coconut source)
