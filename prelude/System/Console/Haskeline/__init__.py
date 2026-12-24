#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5dde5267

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.Haskeline: reading lines that the user can edit, with a
history and completion (the haskeline package).

    @do
    async def repl() -> InputT[IO, Unit]:
        line = await getInputLine("% ")
        match line:
            case Nothing() | Just("quit"):
                return pure(())
            case Just(text):
                await outputStrLn("Input was: " + text)
                return repl()

    unsafePerformIO(runInputT(defaultSettings, repl()))

InputT is a monad transformer, so the lines can be read in any monad over
IO, and so can what's done with them: await lift(modify(.+1)). The user's
preferences, such as vi's keys, come from ~/.haskeline (see Prefs).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #22 (line in Coconut source)

from prelude.base.classes import bind  #24 (line in Coconut source)
from prelude.base.classes import liftIO  #24 (line in Coconut source)
from prelude.base.classes import pure  #24 (line in Coconut source)
from prelude.base.do_notation import do  #25 (line in Coconut source)
from prelude.base.io import IO as _IO  # (System.Console.Haskeline.IO hides an IO here)  #26 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Nothing  #27 (line in Coconut source)
from prelude.base.types import Unit  #27 (line in Coconut source)
from prelude.base.types import maybe  #27 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket  #28 (line in Coconut source)
from prelude.Control.Monad.Catch import handle  #28 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #29 (line in Coconut source)
from prelude.Data.IORef import readIORef  #29 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #29 (line in Coconut source)
from prelude.System.IO import hGetChar  #30 (line in Coconut source)
from prelude.System.IO import hGetEcho  #30 (line in Coconut source)
from prelude.System.IO import hGetLine  #30 (line in Coconut source)
from prelude.System.IO import hIsEOF  #30 (line in Coconut source)
from prelude.System.IO import hIsTerminalDevice  #30 (line in Coconut source)
from prelude.System.IO import hLookAhead  #30 (line in Coconut source)
from prelude.System.IO import hReady  #30 (line in Coconut source)
from prelude.System.IO import hSetEcho  #30 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import CmdM  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import Editor  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import KeyMap  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import Result  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import change  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import clearScreenCmd  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import doAfter  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import failCmd  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import finish  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import histLog  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import keyChoiceCmd  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import keyMap  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import useChar  #40 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import Completion  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import CompletionFunc  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeFilename  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeQuotedWord  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWord  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWord_  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWordWithPrev  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWordWithPrev_  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import fallbackCompletion  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import filenameWordBreakChars  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import listFiles  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import noCompletion  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import simpleCompletion  # NOQA (re-exported)  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Emacs import emacsCommands  #70 (line in Coconut source)
from prelude.System.Console.Haskeline.History import History  #71 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistory  #71 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistoryRemovingAllDupes  #71 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistoryUnlessConsecutiveDupe  #71 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import Behavior  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import Env  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import InputT  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import Settings  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import asInputT  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import defaultBehavior  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import defaultSettings  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import inputT  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import mapInputT  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import preferTerm  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputT  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputTBehavior  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputTBehaviorWithPrefs  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputTWithPrefs  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import setComplete  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useFile  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useFileHandle  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useTermHandles  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useTermHandlesWith  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import withInterrupt  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import withRunInBase  # NOQA (re-exported)  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Backspace  #100 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import ctrlChar  #100 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleChar  #100 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleKey  #100 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Graphemes  #106 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import InsertMode  #106 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import LineState  #106 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Password  #106 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import addPasswordChar  #106 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import deletePasswordChar  #106 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import emptyIM  #106 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import insertChar  #106 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import insertString  #106 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import lineChars  #106 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import stringToGraphemes  #106 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import AlwaysAdd  # NOQA (re-exported)  #119 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import IgnoreConsecutive  # NOQA (re-exported)  #119 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Prefs  # NOQA (re-exported)  #119 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Vi as _Vi  # NOQA (re-exported)  #119 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import defaultPrefs  # NOQA (re-exported)  #119 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import readPrefs  # NOQA (re-exported)  #119 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Done  #127 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Interrupt  #127 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Terminal  #127 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Waiting  #127 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import drawLineDiff  #127 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import runCommand  #127 (line in Coconut source)
from prelude.System.Console.Haskeline.Vi import emptyViState  #135 (line in Coconut source)
from prelude.System.Console.Haskeline.Vi import viCommands  #135 (line in Coconut source)


# Output:


@_coconut_tco  #141 (line in Coconut source)
def outputStr(text: str) -> InputT[T.Any, Unit]:  #141 (line in Coconut source)
    """
    outputStr :: MonadIO m => String -> InputT m ()
    -- print something where the lines are being read
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(inputT)(lambda env: liftIO(env.term.putStrOut(text)))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputStr)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def outputStrLn(text: str) -> InputT[T.Any, Unit]:  #149 (line in Coconut source)
    """
    outputStrLn :: MonadIO m => String -> InputT m ()
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(outputStr)(text + "\n")  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputStrLn)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _external_print(env: Env) -> (_coconut.typing.Callable[[str], _IO[Unit]]):  #156 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #157 (line in Coconut source)
        env.term.putStrOut,  #158 (line in Coconut source)
        lambda terminal: (lambda text: _IO(lambda: terminal.printAbove(text))),  #159 (line in Coconut source)
        env.term.terminal)  #160 (line in Coconut source)


#: getExternalPrint :: MonadIO m => InputT m (String -> IO ())
#: -- a function that other threads can print with while a line is being
#: --  edited: what it prints goes above the line
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_external_print)  #156 (line in Coconut source)


getExternalPrint: InputT[T.Any, _coconut.typing.Callable[[str], _IO[Unit]]] = inputT(_coconut_base_compose(_external_print, (pure, 0, False)))  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)

#: haveTerminalUI :: Monad m => InputT m Bool
#: -- is it a terminal, rather than a file, that the lines come from?
haveTerminalUI: InputT[T.Any, bool] = inputT(  #171 (line in Coconut source)
    lambda env: pure((isinstance)(env.term.terminal, Just)))  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #171 (line in Coconut source)


# History:


#: getHistory :: MonadIO m => InputT m History
getHistory: InputT[T.Any, History] = inputT(lambda env: liftIO(readIORef(env.history)))  #180 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def putHistory(history: History) -> InputT[T.Any, Unit]:  #183 (line in Coconut source)
    """
    putHistory :: MonadIO m => History -> InputT m ()
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(inputT)(lambda env: liftIO(writeIORef(env.history, history)))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putHistory)  #183 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def modifyHistory(func: _coconut.typing.Callable[[History], History]) -> InputT[T.Any, Unit]:  #190 (line in Coconut source)
    """
    modifyHistory :: MonadIO m => (History -> History) -> InputT m ()
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(inputT)(lambda env: liftIO(modifyIORef(env.history, func)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyHistory)  #190 (line in Coconut source)


if TYPE_CHECKING:  #197 (line in Coconut source)
    def _adder(prefs: Prefs) -> (_coconut.typing.Callable[[str, History], History]):  #197 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, AlwaysAdd, 'AlwaysAdd', 0)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, IgnoreConsecutive, 'IgnoreConsecutive', 0)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        if _coconut.isinstance(prefs, Prefs) and _coconut.bool():  #199 (line in Coconut source)
            return addHistory  #199 (line in Coconut source)
        if _coconut.isinstance(prefs, Prefs) and _coconut.bool():  #201 (line in Coconut source)
            return addHistoryUnlessConsecutiveDupe  #202 (line in Coconut source)
        return addHistoryRemovingAllDupes  #203 (line in Coconut source)


else:  #197 (line in Coconut source)
    @_coconut_match_params('1 prefs', {"prefs": 'Prefs', "return": '(_coconut.typing.Callable[[str, History], History])'})  #197 (line in Coconut source)
    def _adder(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        if not _coconut_match_check_0:  #199 (line in Coconut source)
            if _coconut_match_args_len == 1:  #199 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Prefs):  #199 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Prefs, 'Prefs', 0, ('historyDuplicates',), dubstar=True)  #199 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #199 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_0, 'historyDuplicates', _coconut_sentinel)  #199 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.dict((_coconut_match_temp_4, _coconut.getattr(obj, _coconut_match_temp_4)) for obj, obj_args in ((_coconut_match_temp_0, _coconut.getattr(_coconut_match_temp_0 if _coconut_is_data_type(Prefs) else Prefs, '__match_args__', ())),) for _coconut_match_temp_4 in obj_args[0:] if _coconut_match_temp_4 not in ('historyDuplicates',))  #199 (line in Coconut source)
                        if (_coconut_match_temp_2 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_2, AlwaysAdd)):  #199 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_2, AlwaysAdd, 'AlwaysAdd', 0)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #199 (line in Coconut source)
                                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                                    _coconut_match_check_0 = True  #199 (line in Coconut source)
            if _coconut_match_check_0:  #199 (line in Coconut source)

                return addHistory  #199 (line in Coconut source)

        if not _coconut_match_check_0:  #200 (line in Coconut source)
            if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Prefs):  #200 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Prefs, 'Prefs', 0, ('historyDuplicates',), dubstar=True)  #200 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #200 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_6, 'historyDuplicates', _coconut_sentinel)  #200 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.dict((_coconut_match_temp_10, _coconut.getattr(obj, _coconut_match_temp_10)) for obj, obj_args in ((_coconut_match_temp_6, _coconut.getattr(_coconut_match_temp_6 if _coconut_is_data_type(  #200 (line in Coconut source)
                            Prefs) else Prefs, '__match_args__', ())),) for _coconut_match_temp_10 in obj_args[0:] if _coconut_match_temp_10 not in ('historyDuplicates',))  #201 (line in Coconut source)
                        if (_coconut_match_temp_8 is not _coconut_sentinel) and (  #200 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_8, IgnoreConsecutive)):  #201 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, IgnoreConsecutive, 'IgnoreConsecutive', 0)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #200 (line in Coconut source)
                                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                    _coconut_match_check_0 = True  #200 (line in Coconut source)
            if _coconut_match_check_0:  #200 (line in Coconut source)

                return addHistoryUnlessConsecutiveDupe  #202 (line in Coconut source)

        if not _coconut_match_check_0:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_0 = True  #203 (line in Coconut source)
            if _coconut_match_check_0:  #203 (line in Coconut source)

                return addHistoryRemovingAllDupes  #203 (line in Coconut source)



        if _coconut_match_check_0 is False:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _adder', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)




if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _add_line(env: Env, result: Maybe[str]) -> _IO[T.Any]:  #206 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        if _coconut.isinstance(result, Just):  #208 (line in Coconut source)
            line = _coconut.fields_of(Just)(result)[0]  #208 (line in Coconut source)
            if env.settings.autoAddHistory and line.strip():  #208 (line in Coconut source)
                return modifyIORef(env.history, _coconut_partial(_adder(env.prefs), line))  #209 (line in Coconut source)
        return _IO.__pure__(())  #210 (line in Coconut source)


# Input:


else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('2 env, result', {"env": 'Env', "result": 'Maybe[str]', "return": '_IO[T.Any]'})  #206 (line in Coconut source)
    def _add_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_1:  #208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #208 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #208 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Just):  #208 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_13[0]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                env = _coconut_match_set_name_env  #208 (line in Coconut source)
                line = _coconut_match_set_name_line  #208 (line in Coconut source)
                if env.settings.autoAddHistory and line.strip():  #208 (line in Coconut source)

                    return _coconut_tail_call_of(modifyIORef)(env.history, _coconut_partial(_adder(env.prefs), line))  #209 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut_match_check_1 = False  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            if _coconut_match_args_len == 2:  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)

                return _coconut_tail_call_of(_IO.__pure__)(())  #210 (line in Coconut source)






        if _coconut_match_check_1 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_line', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)




@_coconut_tco  #216 (line in Coconut source)
def _prompted(  #216 (line in Coconut source)
    on_terminal: _coconut.typing.Callable[[Env, Terminal, Graphemes], T.Any],  #217 (line in Coconut source)
    on_file: _coconut.typing.Callable[[T.Any], _IO[T.Any]],  #218 (line in Coconut source)
    prompt: str  #219 (line in Coconut source)
    ) -> InputT:  #220 (line in Coconut source)
    """Ask for something. The lines of the prompt but its last are only printed."""  #221 (line in Coconut source)
    *_, last = prompt.replace("\r", "\n").split("\n")  #222 (line in Coconut source)

    @_coconut_tco  #224 (line in Coconut source)
    def run(env: Env) -> T.Any:  #224 (line in Coconut source)
        _coconut_case_match_to_0 = env.term.terminal  #225 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_match_set_name_terminal = _coconut_sentinel  #226 (line in Coconut source)
            terminal = _coconut_sentinel  #226 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #226 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #226 (line in Coconut source)
                _coconut_match_set_name_terminal = _coconut_match_temp_14[0]  #226 (line in Coconut source)
                _coconut_case_match_check_0 = True  #226 (line in Coconut source)
        if _coconut_case_match_check_0:  #226 (line in Coconut source)
            terminal = _coconut_match_set_name_terminal  #226 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #226 (line in Coconut source)
            return _coconut_tail_call_of((bind))(liftIO(env.term.putStrOut(prompt[:len(prompt) - len(last)])),  #226 (line in Coconut source)
                (lambda _: on_terminal(env, terminal, stringToGraphemes(last))))  #227 (line in Coconut source)
        return _coconut_tail_call_of(liftIO)(env.term.putStrOut(prompt).__bind__(lambda _: on_file(env.term.source)))  #229 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"Env": lambda: Env, "T": lambda: T})  #224 (line in Coconut source)


    return _coconut_tail_call_of(inputT)(run)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prompted)  #216 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _editing(  #234 (line in Coconut source)
    env: Env,  #235 (line in Coconut source)
    terminal: Terminal,  #236 (line in Coconut source)
    prefix: Graphemes,  #237 (line in Coconut source)
    command: CmdM[T.Any],  #238 (line in Coconut source)
    state: LineState  #239 (line in Coconut source)
    ) -> T.Any:  #240 (line in Coconut source)
    """Run a command, which starts from a state, on a terminal, in the monad under InputT."""  #241 (line in Coconut source)

    @_coconut_tco  #243 (line in Coconut source)
    def start(lines: History, ring: T.Any) -> _coconut.typing.Union[Done, Waiting]:  #243 (line in Coconut source)
        shown = lineChars(prefix, state)  #244 (line in Coconut source)
        editor = Editor(  #245 (line in Coconut source)
            env.prefs,  #246 (line in Coconut source)
            terminal.size(),  #247 (line in Coconut source)
            histLog(lines.histLines),  #248 (line in Coconut source)
            killRing=ring,  #249 (line in Coconut source)
            vi=emptyViState)  #250 (line in Coconut source)
        terminal.write(drawLineDiff(editor.size[0], ((), ()), shown))  #252 (line in Coconut source)
        return _coconut_tail_call_of(runCommand)(terminal, prefix, shown, command, editor)  #253 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"History": lambda: History, "T": lambda: T, "_coconut": lambda: _coconut, "Done": lambda: Done, "Waiting": lambda: Waiting})  #243 (line in Coconut source)


    if TYPE_CHECKING:  #255 (line in Coconut source)
        @_coconut_tco  #255 (line in Coconut source)
        def go_on(result: _coconut.typing.Union[Done, Waiting]) -> T.Any:  #255 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #255 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Done, 2)[0] or Done) or _coconut.isinstance(result, _coconut.unhandled_data_type(Waiting, 5)[0] or Waiting):  #255 (line in Coconut source)
                    pass  #255 (line in Coconut source)
                else:  #255 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #255 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, Done, 'Done', 2)  # type: _coconut_matched_fields  #257 (line in Coconut source)
            _coconut_case_fields_4 = _coconut_match_fields(None, Waiting, 'Waiting', 5)  # type: _coconut_matched_fields  #260 (line in Coconut source)
            if _coconut.isinstance(result, Done):  #257 (line in Coconut source)
                value = _coconut.fields_of(Done)(result)[0]  #257 (line in Coconut source)
                _coconut_case_editor_0 = _coconut.fields_of(Done)(result)[1]  #257 (line in Coconut source)
                return ((bind)(liftIO(writeIORef(env.killRing, _coconut_case_editor_0.killRing)), (lambda _: pure(value))))  #258 (line in Coconut source)
            if _coconut.isinstance(result, Waiting):  #261 (line in Coconut source)
                shown = _coconut.fields_of(Waiting)(result)[0]  #261 (line in Coconut source)
                _coconut_case_editor_1 = _coconut.fields_of(Waiting)(result)[1]  #261 (line in Coconut source)
                line = _coconut.fields_of(Waiting)(result)[2]  #261 (line in Coconut source)
                next_ = _coconut.fields_of(Waiting)(result)[3]  #261 (line in Coconut source)
                keys = _coconut.fields_of(Waiting)(result)[4]  #261 (line in Coconut source)
                return (bind)(env.settings.complete(line),  #262 (line in Coconut source)
                    (lambda found:  #263 (line in Coconut source)
                    (bind)(  #267 (line in Coconut source)
                    liftIO(  #263 (line in Coconut source)
                        _IO(  #264 (line in Coconut source)
                            lambda: runCommand(terminal, prefix, shown, next_(found), _coconut_case_editor_1, keys))),  #265 (line in Coconut source)
                    go_on)))  #267 (line in Coconut source)

            raise _coconut.NotImplementedError  #255 (line in Coconut source)
    else:  #255 (line in Coconut source)
        @_coconut_tco  #255 (line in Coconut source)
        @_coconut_match_params('1 result', {"result": '_coconut.typing.Union[Done, Waiting]', "return": 'T.Any'}, closure={"_coconut": lambda: _coconut, "Done": lambda: Done, "Waiting": lambda: Waiting, "T": lambda: T})  #255 (line in Coconut source)
        def go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #255 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
            if not _coconut_match_check_2:  #257 (line in Coconut source)
                if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #257 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Done):  #257 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Done, 'Done', 2)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #257 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_16[0]  #257 (line in Coconut source)
                            _coconut_match_set_name_editor = _coconut_match_temp_16[1]  #257 (line in Coconut source)
                            if not _coconut_match_kwargs:  #257 (line in Coconut source)
                                _coconut_match_check_2 = True  #257 (line in Coconut source)
                if _coconut_match_check_2:  #257 (line in Coconut source)
                    value = _coconut_match_set_name_value  #257 (line in Coconut source)
                    editor = _coconut_match_set_name_editor  #257 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(liftIO(writeIORef(env.killRing, editor.killRing)), (lambda _: pure(value)))  #258 (line in Coconut source)

            if not _coconut_match_check_2:  #260 (line in Coconut source)
                if _coconut_match_args_len == 1:  #260 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #260 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Waiting):  #260 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Waiting, 'Waiting', 5)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #260 (line in Coconut source)
                            _coconut_match_set_name_shown = _coconut_match_temp_18[0]  #260 (line in Coconut source)
                            _coconut_match_set_name_editor = _coconut_match_temp_18[1]  #260 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_match_temp_18[2]  #260 (line in Coconut source)
                            _coconut_match_set_name_next_ = _coconut_match_temp_18[3]  #260 (line in Coconut source)
                            _coconut_match_set_name_keys = _coconut_match_temp_18[4]  #260 (line in Coconut source)
                            if not _coconut_match_kwargs:  #260 (line in Coconut source)
                                _coconut_match_check_2 = True  #260 (line in Coconut source)
                if _coconut_match_check_2:  #260 (line in Coconut source)
                    shown = _coconut_match_set_name_shown  #260 (line in Coconut source)
                    editor = _coconut_match_set_name_editor  #260 (line in Coconut source)
                    line = _coconut_match_set_name_line  #260 (line in Coconut source)
                    next_ = _coconut_match_set_name_next_  #260 (line in Coconut source)
                    keys = _coconut_match_set_name_keys  #260 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(env.settings.complete(line),  #262 (line in Coconut source)
                        (lambda found:  #263 (line in Coconut source)
                        (bind)(  #267 (line in Coconut source)
                        liftIO(  #263 (line in Coconut source)
                            _IO(  #264 (line in Coconut source)
                                lambda: runCommand(terminal, prefix, shown, next_(found), editor, keys))),  #265 (line in Coconut source)
                        go_on)))  #267 (line in Coconut source)


            if _coconut_match_check_2 is False:  #255 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs)  #255 (line in Coconut source)




    started = readIORef(env.history).__bind__(  #270 (line in Coconut source)
        lambda lines: readIORef(env.killRing).__bind__(lambda ring: _IO(lambda: start(lines, ring))))  #271 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #273 (line in Coconut source)
        liftIO(_IO(lambda: terminal.enter(env.prefs))),  #274 (line in Coconut source)
        lambda before: liftIO(_IO(lambda: terminal.leave(before))),  #275 (line in Coconut source)
        lambda _: (bind)(liftIO(started), go_on))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_editing)  #234 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def _file_line(source: T.Any) -> _IO[Maybe[str]]:  #280 (line in Coconut source)
    return _coconut_tail_call_of(hIsEOF(source).__bind__)(  #281 (line in Coconut source)
        lambda ended: _IO.__pure__(Nothing()) if ended else hGetLine(source).__fmap__(Just))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_line)  #280 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def _edited_line(  #286 (line in Coconut source)
    initial: InsertMode,  #287 (line in Coconut source)
    env: Env,  #288 (line in Coconut source)
    terminal: Terminal,  #289 (line in Coconut source)
    prefix: Graphemes  #290 (line in Coconut source)
    ) -> T.Any:  #291 (line in Coconut source)
    return _coconut_tail_call_of(_editing)(  #292 (line in Coconut source)
        env,  #293 (line in Coconut source)
        terminal,  #294 (line in Coconut source)
        prefix,  #295 (line in Coconut source)
        (viCommands if env.prefs.editMode == _Vi() else emacsCommands)(initial),  #296 (line in Coconut source)
        initial)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edited_line)  #286 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _line(prompt: str, initial: InsertMode) -> InputT[T.Any, Maybe[str]]:  #301 (line in Coconut source)
    return _coconut_tail_call_of(_prompted(_coconut_partial(_edited_line, initial), _file_line, prompt).__bind__)(  #302 (line in Coconut source)
        lambda line: inputT(lambda env: (bind)(liftIO(_add_line(env, line)), (lambda _: pure(line)))))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #301 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def getInputLine(prompt: str) -> InputT[T.Any, Maybe[str]]:  #307 (line in Coconut source)
    """
    getInputLine :: (MonadIO m, MonadMask m) => String -> InputT m (Maybe String)
    -- read a line, or Nothing if control-D is pressed (or the file ends)
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(_line)(prompt, emptyIM)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getInputLine)  #307 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def getInputLineWithInitial(  #315 (line in Coconut source)
    prompt: str,  #316 (line in Coconut source)
    initial: (_coconut.typing.Tuple[str, str])  #317 (line in Coconut source)
    ) -> InputT[T.Any, Maybe[str]]:  #318 (line in Coconut source)
    """
    getInputLineWithInitial :: (MonadIO m, MonadMask m) => String -> (String, String) -> InputT m (Maybe String)
    -- a line that starts with some text, to the left of the cursor and to
    --  the right of it, that can be edited (unless it's from a file)
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(_line)(  #324 (line in Coconut source)
        prompt, insertString(initial[0], InsertMode((), stringToGraphemes(initial[1]))))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getInputLineWithInitial)  #315 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def _one_char(im: InsertMode) -> CmdM[Maybe[str]]:  #329 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #329 (line in Coconut source)
        if TYPE_CHECKING:  #329 (line in Coconut source)
            c = _coconut.typing.cast(_coconut.typing.Any, None)  #329 (line in Coconut source)
        else:  #329 (line in Coconut source)
            try: c = _coconut_lambda_locals_0['c'] if 'c' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #329 (line in Coconut source)
            except _coconut.NameError: pass  #329 (line in Coconut source)
        @_coconut_tco  #329 (line in Coconut source)
        def _coconut_lambda_0(im_: InsertMode):  #332 (line in Coconut source)
            return _coconut_tail_call_of(change(_coconut_partial(insertChar, c))(im_).__bind__)(  #332 (line in Coconut source)
                            lambda _: Result(Just(c)))  #333 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"InsertMode": lambda: InsertMode})  #329 (line in Coconut source)




        return _coconut_lambda_0  #329 (line in Coconut source)
    @_coconut_tco  #329 (line in Coconut source)
    def _coconut_lambda_1(im_: InsertMode):  #340 (line in Coconut source)
        return _coconut_tail_call_of(clearScreenCmd(im_).__bind__)(_one_char)  #340 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"InsertMode": lambda: InsertMode})  #329 (line in Coconut source)



    return _coconut_tail_call_of(keyChoiceCmd([  #329 (line in Coconut source)
        useChar(lambda c: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: c, ))))),  #330 (line in Coconut source)
        keyMap({  #337 (line in Coconut source)
                ctrlChar("l"): (_coconut_lambda_1),  #339 (line in Coconut source)
                ctrlChar("d"): failCmd})])  #342 (line in Coconut source)
        )(im)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_char)  #329 (line in Coconut source)


@do  #348 (line in Coconut source)
async def _file_char(source: T.Any) -> _IO[Maybe[str]]:  #349 (line in Coconut source)
    ended = await hIsEOF(source)  #350 (line in Coconut source)
    if ended:  #351 (line in Coconut source)
        return _IO.__pure__(Nothing())  #352 (line in Coconut source)
    c = await hGetChar(source)  #353 (line in Coconut source)
    if not c.isprintable():  #354 (line in Coconut source)
        return _file_char(source)  #355 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    def _coconut_lambda_2(_: EOFError):  #356 (line in Coconut source)
        return _coconut_tail_call_of(_IO.__pure__)(False)  #356 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"EOFError": lambda: EOFError})  #356 (line in Coconut source)



    ready = await handle((_coconut_lambda_2), hReady(source))  #356 (line in Coconut source)
    following = await (hLookAhead(source) if ready else _IO.__pure__(""))  #357 (line in Coconut source)
    if following == "\n":  #358 (line in Coconut source)
        await hGetChar(source)  #359 (line in Coconut source)
    return pure(Just(c))  #360 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_char)  #348 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def getInputChar(prompt: str) -> InputT[T.Any, Maybe[str]]:  #363 (line in Coconut source)
    """
    getInputChar :: (MonadIO m, MonadMask m) => String -> InputT m (Maybe Char)
    -- read one printable character, without waiting for a newline (though
    --  one that's after it in a file is skipped)
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(_prompted)(  #369 (line in Coconut source)
        lambda env, terminal, prefix: _editing(  #370 (line in Coconut source)
            env, terminal, prefix, _one_char(emptyIM), emptyIM),  #371 (line in Coconut source)
        _file_char,  #373 (line in Coconut source)
        prompt)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getInputChar)  #363 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def waitForAnyKey(prompt: str) -> InputT[T.Any, bool]:  #378 (line in Coconut source)
    """
    waitForAnyKey :: (MonadIO m, MonadMask m) => String -> InputT m Bool
    -- False if it's control-D, or the end of the file
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(_prompted)(  #383 (line in Coconut source)
        lambda env, terminal, prefix: _editing(env, terminal, prefix, keyChoiceCmd([  #384 (line in Coconut source)
            keyMap({ctrlChar("d"): (lambda _: Result(False))}),  #385 (line in Coconut source)
            KeyMap(lambda _: Just((True, lambda _: Result(True))))])(  #386 (line in Coconut source)
        emptyIM), emptyIM),  #387 (line in Coconut source)
        lambda source: hIsEOF(source).__bind__(  #388 (line in Coconut source)
            lambda ended: _IO.__pure__(False) if ended else hGetChar(source).__fmap__(  #389 (line in Coconut source)
                const(True))),  #390 (line in Coconut source)
        prompt)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitForAnyKey)  #378 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def _password_keys(password: Password) -> CmdM[Maybe[str]]:  #397 (line in Coconut source)
    return _coconut_tail_call_of(keyChoiceCmd([  #397 (line in Coconut source)
        keyMap({  #398 (line in Coconut source)
            simpleChar("\n"): finish,  #399 (line in Coconut source)
            ctrlChar("d"): failCmd if not password.passwordState else finish}),  #400 (line in Coconut source)
        doAfter(keyMap({  #402 (line in Coconut source)
            simpleKey(Backspace()): change(deletePasswordChar),  #403 (line in Coconut source)
            ctrlChar("l"): clearScreenCmd}),  #404 (line in Coconut source)
        _password_keys),  #405 (line in Coconut source)
        doAfter(useChar(lambda c: change(_coconut_partial(addPasswordChar, c))), _password_keys)])  #406 (line in Coconut source)
        )(password)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_password_keys)  #397 (line in Coconut source)


@do  #410 (line in Coconut source)
async def _without_echo(source: T.Any) -> _IO[Maybe[str]]:  #411 (line in Coconut source)
    is_terminal = await hIsTerminalDevice(source)  #412 (line in Coconut source)
    if not is_terminal:  #413 (line in Coconut source)
        return _file_line(source)  #414 (line in Coconut source)
    return bracket(  #415 (line in Coconut source)
        hGetEcho(source),  #416 (line in Coconut source)
        _coconut_partial(hSetEcho, source),  #417 (line in Coconut source)
        lambda _: hSetEcho(source, False).__bind__(lambda _: _file_line(source)))  #418 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_echo)  #410 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def getPassword(mask: Maybe[str], prompt: str) -> InputT[T.Any, Maybe[str]]:  #422 (line in Coconut source)
    """
    getPassword :: (MonadIO m, MonadMask m) => Maybe Char -> String -> InputT m (Maybe String)
    -- a line that's not shown: Just("*") shows a * for each character of
    --  it, and Nothing doesn't show anything
    """  #427 (line in Coconut source)
    _coconut_where_empty_0 = Password("", mask)  #435 (line in Coconut source)


    return _coconut_tail_call_of(_prompted)(  #428 (line in Coconut source)
        lambda env, terminal, prefix: _editing(  #429 (line in Coconut source)
            env, terminal, prefix, _password_keys(_coconut_where_empty_0), _coconut_where_empty_0),  #430 (line in Coconut source)
        _without_echo,  #432 (line in Coconut source)
        prompt)  #433 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPassword)  #422 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #438 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #438 (line in Coconut source)

@_coconut_tco  #442 (line in Coconut source)
def handleInterrupt(handler: T.Any, m: InputT[_coconut_typevar_M_0, _coconut_typevar_A_0]) -> InputT[_coconut_typevar_M_0, _coconut_typevar_A_0]:  #438 (line in Coconut source)
    """
    handleInterrupt :: MonadMask m => m a -> m a -> m a
    -- run handler if m throws an Interrupt (see withInterrupt)
    """  #442 (line in Coconut source)
    def _coconut_lambda_3(_: Interrupt):  #443 (line in Coconut source)
        return handler  #443 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"Interrupt": lambda: Interrupt})  #443 (line in Coconut source)



    return _coconut_tail_call_of(handle)((_coconut_lambda_3), m)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleInterrupt)  #438 (line in Coconut source)


__all__ = [  #446 (line in Coconut source)
    "InputT",  #447 (line in Coconut source)
    "asInputT",  #448 (line in Coconut source)
    "runInputT",  #449 (line in Coconut source)
    "runInputTWithPrefs",  #450 (line in Coconut source)
    "runInputTBehavior",  #451 (line in Coconut source)
    "runInputTBehaviorWithPrefs",  #452 (line in Coconut source)
    "mapInputT",  #453 (line in Coconut source)
    "withRunInBase",  #454 (line in Coconut source)
    "Behavior",  #455 (line in Coconut source)
    "defaultBehavior",  #456 (line in Coconut source)
    "preferTerm",  #457 (line in Coconut source)
    "useFile",  #458 (line in Coconut source)
    "useFileHandle",  #459 (line in Coconut source)
    "useTermHandles",  #460 (line in Coconut source)
    "useTermHandlesWith",  #461 (line in Coconut source)
    "Settings",  #462 (line in Coconut source)
    "defaultSettings",  #463 (line in Coconut source)
    "setComplete",  #464 (line in Coconut source)
    "Prefs",  #465 (line in Coconut source)
    "defaultPrefs",  #466 (line in Coconut source)
    "readPrefs",  #467 (line in Coconut source)
    "Completion",  #468 (line in Coconut source)
    "CompletionFunc",  #469 (line in Coconut source)
    "noCompletion",  #470 (line in Coconut source)
    "simpleCompletion",  #471 (line in Coconut source)
    "fallbackCompletion",  #472 (line in Coconut source)
    "completeWord",  #473 (line in Coconut source)
    "completeWord_",  #474 (line in Coconut source)
    "completeWordWithPrev",  #475 (line in Coconut source)
    "completeWordWithPrev_",  #476 (line in Coconut source)
    "completeQuotedWord",  #477 (line in Coconut source)
    "completeFilename",  #478 (line in Coconut source)
    "listFiles",  #479 (line in Coconut source)
    "filenameWordBreakChars",  #480 (line in Coconut source)
    "outputStr",  #481 (line in Coconut source)
    "outputStrLn",  #482 (line in Coconut source)
    "getExternalPrint",  #483 (line in Coconut source)
    "haveTerminalUI",  #484 (line in Coconut source)
    "getHistory",  #485 (line in Coconut source)
    "putHistory",  #486 (line in Coconut source)
    "modifyHistory",  #487 (line in Coconut source)
    "getInputLine",  #488 (line in Coconut source)
    "getInputLineWithInitial",  #489 (line in Coconut source)
    "getInputChar",  #490 (line in Coconut source)
    "waitForAnyKey",  #491 (line in Coconut source)
    "getPassword",  #492 (line in Coconut source)
    "Interrupt",  #493 (line in Coconut source)
    "withInterrupt",  #494 (line in Coconut source)
    "handleInterrupt"]  #495 (line in Coconut source)
