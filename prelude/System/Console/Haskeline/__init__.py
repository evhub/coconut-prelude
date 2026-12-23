#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xad97094d

# Compiled with Coconut version 3.4.0-post_dev36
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
from prelude.System.Console.Haskeline.Command import CmdM  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import Editor  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import KeyMap  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import Result  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import change  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import clearScreenCmd  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import doAfter  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import failCmd  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import finish  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import histLog  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import keyChoiceCmd  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import keyMap  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Command import useChar  #31 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import Completion  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import CompletionFunc  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeFilename  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeQuotedWord  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWord  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWord_  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWordWithPrev  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWordWithPrev_  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import fallbackCompletion  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import filenameWordBreakChars  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import listFiles  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import noCompletion  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import simpleCompletion  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.System.Console.Haskeline.Emacs import emacsCommands  #61 (line in Coconut source)
from prelude.System.Console.Haskeline.History import History  #62 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistory  #62 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistoryRemovingAllDupes  #62 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistoryUnlessConsecutiveDupe  #62 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import Behavior  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import Env  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import InputT  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import Settings  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import asInputT  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import defaultBehavior  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import defaultSettings  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import inputT  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import mapInputT  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import preferTerm  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputT  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputTBehavior  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputTBehaviorWithPrefs  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputTWithPrefs  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import setComplete  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useFile  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useFileHandle  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useTermHandles  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useTermHandlesWith  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import withInterrupt  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import withRunInBase  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import Backspace  #91 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import ctrlChar  #91 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleChar  #91 (line in Coconut source)
from prelude.System.Console.Haskeline.Key import simpleKey  #91 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Graphemes  #92 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import InsertMode  #92 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import LineState  #92 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Password  #92 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import addPasswordChar  #92 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import deletePasswordChar  #92 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import emptyIM  #92 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import insertChar  #92 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import insertString  #92 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import lineChars  #92 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import stringToGraphemes  #92 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import AlwaysAdd  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import IgnoreConsecutive  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Prefs  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Vi as _Vi  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import defaultPrefs  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import readPrefs  # NOQA (re-exported)  #105 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Done  #113 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Interrupt  #113 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Terminal  #113 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Waiting  #113 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import drawLineDiff  #113 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import runCommand  #113 (line in Coconut source)
from prelude.System.Console.Haskeline.Vi import emptyViState  #121 (line in Coconut source)
from prelude.System.Console.Haskeline.Vi import viCommands  #121 (line in Coconut source)


# Output:


@_coconut_tco  #127 (line in Coconut source)
def outputStr(text: str) -> InputT[T.Any, Unit]:  #127 (line in Coconut source)
    """
    outputStr :: MonadIO m => String -> InputT m ()
    -- print something where the lines are being read
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(inputT)(lambda env: liftIO(env.term.putStrOut(text)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputStr)  #127 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def outputStrLn(text: str) -> InputT[T.Any, Unit]:  #135 (line in Coconut source)
    """
    outputStrLn :: MonadIO m => String -> InputT m ()
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(outputStr)(text + "\n")  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outputStrLn)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _external_print(env: Env) -> (_coconut.typing.Callable[[str], _IO[Unit]]):  #142 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(env.term.putStrOut, lambda terminal: (lambda text: _IO(lambda: terminal.printAbove(text))), env.term.terminal)  #143 (line in Coconut source)


#: getExternalPrint :: MonadIO m => InputT m (String -> IO ())
#: -- a function that other threads can print with while a line is being
#: --  edited: what it prints goes above the line
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_external_print)  #142 (line in Coconut source)


getExternalPrint: InputT[T.Any, _coconut.typing.Callable[[str], _IO[Unit]]] = inputT(_coconut_base_compose(_external_print, (pure, 0, False)))  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)

#: haveTerminalUI :: Monad m => InputT m Bool
#: -- is it a terminal, rather than a file, that the lines come from?
haveTerminalUI: InputT[T.Any, bool] = inputT(lambda env: pure((isinstance)(env.term.terminal, Just)))  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)


# History:


#: getHistory :: MonadIO m => InputT m History
getHistory: InputT[T.Any, History] = inputT(lambda env: liftIO(readIORef(env.history)))  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def putHistory(history: History) -> InputT[T.Any, Unit]:  #163 (line in Coconut source)
    """
    putHistory :: MonadIO m => History -> InputT m ()
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(inputT)(lambda env: liftIO(writeIORef(env.history, history)))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putHistory)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def modifyHistory(func: _coconut.typing.Callable[[History], History]) -> InputT[T.Any, Unit]:  #170 (line in Coconut source)
    """
    modifyHistory :: MonadIO m => (History -> History) -> InputT m ()
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(inputT)(lambda env: liftIO(modifyIORef(env.history, func)))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyHistory)  #170 (line in Coconut source)


if TYPE_CHECKING:  #177 (line in Coconut source)
    def _adder(prefs: Prefs) -> (_coconut.typing.Callable[[str, History], History]):  #177 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, AlwaysAdd, 'AlwaysAdd', 0)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, IgnoreConsecutive, 'IgnoreConsecutive', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut.isinstance(prefs, Prefs) and _coconut.bool():  #179 (line in Coconut source)
            return addHistory  #179 (line in Coconut source)
        if _coconut.isinstance(prefs, Prefs) and _coconut.bool():  #180 (line in Coconut source)
            return addHistoryUnlessConsecutiveDupe  #180 (line in Coconut source)
        return addHistoryRemovingAllDupes  #181 (line in Coconut source)


else:  #177 (line in Coconut source)
    @_coconut_match_params('1 prefs', {"prefs": 'Prefs', "return": '(_coconut.typing.Callable[[str, History], History])'})  #177 (line in Coconut source)
    def _adder(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #177 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #177 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #177 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #177 (line in Coconut source)
        if not _coconut_match_check_0:  #179 (line in Coconut source)
            if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Prefs):  #179 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Prefs, 'Prefs', 0, ('historyDuplicates',), dubstar=True)  #179 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #179 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_0, 'historyDuplicates', _coconut_sentinel)  #179 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.dict((_coconut_match_temp_4, _coconut.getattr(obj, _coconut_match_temp_4)) for obj, obj_args in ((_coconut_match_temp_0, _coconut.getattr(_coconut_match_temp_0 if _coconut_is_data_type(Prefs) else Prefs, '__match_args__', ())),) for _coconut_match_temp_4 in obj_args[0:] if _coconut_match_temp_4 not in ('historyDuplicates',))  #179 (line in Coconut source)
                        if (_coconut_match_temp_2 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_2, AlwaysAdd)):  #179 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_2, AlwaysAdd, 'AlwaysAdd', 0)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #179 (line in Coconut source)
                                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                    _coconut_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_match_check_0:  #179 (line in Coconut source)

                return addHistory  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #180 (line in Coconut source)
            if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Prefs):  #180 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Prefs, 'Prefs', 0, ('historyDuplicates',), dubstar=True)  #180 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #180 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut.getattr(_coconut_match_temp_6, 'historyDuplicates', _coconut_sentinel)  #180 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut.dict((_coconut_match_temp_10, _coconut.getattr(obj, _coconut_match_temp_10)) for obj, obj_args in ((_coconut_match_temp_6, _coconut.getattr(_coconut_match_temp_6 if _coconut_is_data_type(Prefs) else Prefs, '__match_args__', ())),) for _coconut_match_temp_10 in obj_args[0:] if _coconut_match_temp_10 not in ('historyDuplicates',))  #180 (line in Coconut source)
                        if (_coconut_match_temp_8 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_8, IgnoreConsecutive)):  #180 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, IgnoreConsecutive, 'IgnoreConsecutive', 0)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #180 (line in Coconut source)
                                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                    _coconut_match_check_0 = True  #180 (line in Coconut source)
            if _coconut_match_check_0:  #180 (line in Coconut source)

                return addHistoryUnlessConsecutiveDupe  #180 (line in Coconut source)

        if not _coconut_match_check_0:  #181 (line in Coconut source)
            if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)

                return addHistoryRemovingAllDupes  #181 (line in Coconut source)



        if _coconut_match_check_0 is False:  #177 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _adder:', _coconut_match_args, _coconut_match_kwargs)  #177 (line in Coconut source)




if TYPE_CHECKING:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def _add_line(env: Env, result: Maybe[str]) -> _IO[T.Any]:  #184 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
        if _coconut.isinstance(result, Just):  #186 (line in Coconut source)
            line = _coconut.fields_of(Just)(result)[0]  #186 (line in Coconut source)
            if env.settings.autoAddHistory and line.strip():  #186 (line in Coconut source)
                return modifyIORef(env.history, _coconut_partial(_adder(env.prefs), line))  #187 (line in Coconut source)
        return _IO.__pure__(())  #188 (line in Coconut source)


# Input:


else:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    @_coconut_match_params('2 env, result', {"env": 'Env', "result": 'Maybe[str]', "return": '_IO[T.Any]'})  #185 (line in Coconut source)
    def _add_line(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        if not _coconut_match_check_1:  #186 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #186 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #186 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #186 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Just):  #186 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #186 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #186 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_13[0]  #186 (line in Coconut source)
                        if not _coconut_match_kwargs:  #186 (line in Coconut source)
                            _coconut_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                env = _coconut_match_set_name_env  #186 (line in Coconut source)
                line = _coconut_match_set_name_line  #186 (line in Coconut source)
                if env.settings.autoAddHistory and line.strip():  #186 (line in Coconut source)

                    return _coconut_tail_call_of(modifyIORef)(env.history, _coconut_partial(_adder(env.prefs), line))  #187 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_check_1 = False  #186 (line in Coconut source)

        if not _coconut_match_check_1:  #188 (line in Coconut source)
            if _coconut_match_args_len == 2:  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_1 = True  #188 (line in Coconut source)
            if _coconut_match_check_1:  #188 (line in Coconut source)

                return _coconut_tail_call_of(_IO.__pure__)(())  #188 (line in Coconut source)






        if _coconut_match_check_1 is False:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_line:', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)




@_coconut_tco  #194 (line in Coconut source)
def _prompted(  #194 (line in Coconut source)
    on_terminal: _coconut.typing.Callable[[Env, Terminal, Graphemes], T.Any], on_file: _coconut.typing.Callable[[T.Any], _IO[T.Any]], prompt: str,  #195 (line in Coconut source)
    ) -> InputT:  #196 (line in Coconut source)
    """Ask for something. The lines of the prompt but its last are only printed."""  #197 (line in Coconut source)
    *_, last = prompt.replace("\r", "\n").split("\n")  #198 (line in Coconut source)

    @_coconut_tco  #200 (line in Coconut source)
    def run(env: Env) -> T.Any:  #200 (line in Coconut source)
        _coconut_case_match_to_0 = env.term.terminal  #201 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #202 (line in Coconut source)
        if TYPE_CHECKING:  #202 (line in Coconut source)
            _coconut_match_set_name_terminal = _coconut_sentinel  #202 (line in Coconut source)
            terminal = _coconut_sentinel  #202 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #202 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #202 (line in Coconut source)
                _coconut_match_set_name_terminal = _coconut_match_temp_14[0]  #202 (line in Coconut source)
                _coconut_case_match_check_0 = True  #202 (line in Coconut source)
        if _coconut_case_match_check_0:  #202 (line in Coconut source)
            terminal = _coconut_match_set_name_terminal  #202 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #202 (line in Coconut source)
            return _coconut_tail_call_of((bind))(liftIO(env.term.putStrOut(prompt[:len(prompt) - len(last)])),  #202 (line in Coconut source)
                (lambda _: on_terminal(env, terminal, stringToGraphemes(last))))  #203 (line in Coconut source)
        return _coconut_tail_call_of(liftIO)(env.term.putStrOut(prompt).__bind__(lambda _: on_file(env.term.source)))  #205 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"Env": lambda: Env, "T": lambda: T})  #200 (line in Coconut source)


    return _coconut_tail_call_of(inputT)(run)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prompted)  #194 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def _editing(env: Env, terminal: Terminal, prefix: Graphemes, command: CmdM[T.Any], state: LineState) -> T.Any:  #210 (line in Coconut source)
    """Run a command, which starts from a state, on a terminal, in the monad under InputT."""  #211 (line in Coconut source)

    @_coconut_tco  #213 (line in Coconut source)
    def start(lines: History, ring: T.Any) -> _coconut.typing.Union[Done, Waiting]:  #213 (line in Coconut source)
        shown = lineChars(prefix, state)  #214 (line in Coconut source)
        editor = Editor(env.prefs, terminal.size(), histLog(lines.histLines), killRing=ring, vi=emptyViState)  #215 (line in Coconut source)
        terminal.write(drawLineDiff(editor.size[0], ((), ()), shown))  #216 (line in Coconut source)
        return _coconut_tail_call_of(runCommand)(terminal, prefix, shown, command, editor)  #217 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"History": lambda: History, "T": lambda: T, "_coconut": lambda: _coconut, "Done": lambda: Done, "Waiting": lambda: Waiting})  #213 (line in Coconut source)


    if TYPE_CHECKING:  #219 (line in Coconut source)
        @_coconut_tco  #219 (line in Coconut source)
        def go_on(result: _coconut.typing.Union[Done, Waiting]) -> T.Any:  #219 (line in Coconut source)

            _coconut_case_fields_3 = _coconut_match_fields(None, Done, 'Done', 2)  # type: _coconut_matched_fields  #221 (line in Coconut source)
            _coconut_case_fields_4 = _coconut_match_fields(None, Waiting, 'Waiting', 5)  # type: _coconut_matched_fields  #222 (line in Coconut source)
            if _coconut.isinstance(result, Done):  #221 (line in Coconut source)
                value = _coconut.fields_of(Done)(result)[0]  #221 (line in Coconut source)
                _coconut_case_editor_0 = _coconut.fields_of(Done)(result)[1]  #221 (line in Coconut source)
                return (bind)(liftIO(writeIORef(env.killRing, _coconut_case_editor_0.killRing)), (lambda _: pure(value)))  #221 (line in Coconut source)
            if _coconut.isinstance(result, Waiting):  #222 (line in Coconut source)
                shown = _coconut.fields_of(Waiting)(result)[0]  #222 (line in Coconut source)
                _coconut_case_editor_1 = _coconut.fields_of(Waiting)(result)[1]  #222 (line in Coconut source)
                line = _coconut.fields_of(Waiting)(result)[2]  #222 (line in Coconut source)
                next_ = _coconut.fields_of(Waiting)(result)[3]  #222 (line in Coconut source)
                keys = _coconut.fields_of(Waiting)(result)[4]  #222 (line in Coconut source)
                return (bind)(env.settings.complete(line),  #222 (line in Coconut source)
                    (lambda found: (bind)(liftIO(_IO(lambda: runCommand(terminal, prefix, shown, next_(found), _coconut_case_editor_1, keys))), go_on)))  #223 (line in Coconut source)

            raise _coconut.NotImplementedError  #219 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(result: _coconut.typing.Union[Done, Waiting]) -> None:  #219 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Done, 2)[0] or Done) or _coconut.isinstance(result, _coconut.unhandled_data_type(Waiting, 5)[0] or Waiting):  #219 (line in Coconut source)
                pass  #219 (line in Coconut source)
            else:  #219 (line in Coconut source)
                _coconut.match_must_be_total(result)  #219 (line in Coconut source)

    else:  #219 (line in Coconut source)
        @_coconut_tco  #219 (line in Coconut source)
        @_coconut_match_params('1 result', {"result": '_coconut.typing.Union[Done, Waiting]', "return": 'T.Any'}, closure={"_coconut": lambda: _coconut, "Done": lambda: Done, "Waiting": lambda: Waiting, "T": lambda: T})  #220 (line in Coconut source)
        def go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #219 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
            if not _coconut_match_check_2:  #221 (line in Coconut source)
                if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #221 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, Done):  #221 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Done, 'Done', 2)  # type: _coconut_matched_fields  #221 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #221 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_16[0]  #221 (line in Coconut source)
                            _coconut_match_set_name_editor = _coconut_match_temp_16[1]  #221 (line in Coconut source)
                            if not _coconut_match_kwargs:  #221 (line in Coconut source)
                                _coconut_match_check_2 = True  #221 (line in Coconut source)
                if _coconut_match_check_2:  #221 (line in Coconut source)
                    value = _coconut_match_set_name_value  #221 (line in Coconut source)
                    editor = _coconut_match_set_name_editor  #221 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(liftIO(writeIORef(env.killRing, editor.killRing)), (lambda _: pure(value)))  #221 (line in Coconut source)

            if not _coconut_match_check_2:  #222 (line in Coconut source)
                if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #222 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Waiting):  #222 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Waiting, 'Waiting', 5)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #222 (line in Coconut source)
                            _coconut_match_set_name_shown = _coconut_match_temp_18[0]  #222 (line in Coconut source)
                            _coconut_match_set_name_editor = _coconut_match_temp_18[1]  #222 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_match_temp_18[2]  #222 (line in Coconut source)
                            _coconut_match_set_name_next_ = _coconut_match_temp_18[3]  #222 (line in Coconut source)
                            _coconut_match_set_name_keys = _coconut_match_temp_18[4]  #222 (line in Coconut source)
                            if not _coconut_match_kwargs:  #222 (line in Coconut source)
                                _coconut_match_check_2 = True  #222 (line in Coconut source)
                if _coconut_match_check_2:  #222 (line in Coconut source)
                    shown = _coconut_match_set_name_shown  #222 (line in Coconut source)
                    editor = _coconut_match_set_name_editor  #222 (line in Coconut source)
                    line = _coconut_match_set_name_line  #222 (line in Coconut source)
                    next_ = _coconut_match_set_name_next_  #222 (line in Coconut source)
                    keys = _coconut_match_set_name_keys  #222 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(env.settings.complete(line),  #222 (line in Coconut source)
                        (lambda found: (bind)(liftIO(_IO(lambda: runCommand(terminal, prefix, shown, next_(found), editor, keys))), go_on)))  #223 (line in Coconut source)


            if _coconut_match_check_2 is False:  #219 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on:', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)




    started = readIORef(env.history).__bind__(  #226 (line in Coconut source)
        lambda lines: readIORef(env.killRing).__bind__(lambda ring: _IO(lambda: start(lines, ring))))  #227 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #229 (line in Coconut source)
        liftIO(_IO(lambda: terminal.enter(env.prefs))),  #230 (line in Coconut source)
        lambda before: liftIO(_IO(lambda: terminal.leave(before))),  #231 (line in Coconut source)
        lambda _: (bind)(liftIO(started), go_on))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_editing)  #210 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _file_line(source: T.Any) -> _IO[Maybe[str]]:  #236 (line in Coconut source)
    return _coconut_tail_call_of(hIsEOF(source).__bind__)(lambda ended: _IO.__pure__(Nothing()) if ended else hGetLine(source).__fmap__(Just))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_line)  #236 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def _edited_line(initial: InsertMode, env: Env, terminal: Terminal, prefix: Graphemes) -> T.Any:  #240 (line in Coconut source)
    return _coconut_tail_call_of(_editing)(env, terminal, prefix, (viCommands if env.prefs.editMode == _Vi() else emacsCommands)(initial), initial)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edited_line)  #240 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _line(prompt: str, initial: InsertMode) -> InputT[T.Any, Maybe[str]]:  #244 (line in Coconut source)
    return _coconut_tail_call_of(_prompted(_coconut_partial(_edited_line, initial), _file_line, prompt).__bind__)(  #245 (line in Coconut source)
        lambda line: inputT(lambda env: (bind)(liftIO(_add_line(env, line)), (lambda _: pure(line)))))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #244 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def getInputLine(prompt: str) -> InputT[T.Any, Maybe[str]]:  #250 (line in Coconut source)
    """
    getInputLine :: (MonadIO m, MonadMask m) => String -> InputT m (Maybe String)
    -- read a line, or Nothing if control-D is pressed (or the file ends)
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(_line)(prompt, emptyIM)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getInputLine)  #250 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def getInputLineWithInitial(prompt: str, initial: (_coconut.typing.Tuple[str, str])) -> InputT[T.Any, Maybe[str]]:  #258 (line in Coconut source)
    """
    getInputLineWithInitial :: (MonadIO m, MonadMask m) => String -> (String, String) -> InputT m (Maybe String)
    -- a line that starts with some text, to the left of the cursor and to
    --  the right of it, that can be edited (unless it's from a file)
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(_line)(prompt, insertString(initial[0], InsertMode((), stringToGraphemes(initial[1]))))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getInputLineWithInitial)  #258 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def _one_char(im: InsertMode) -> CmdM[Maybe[str]]:  #267 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #267 (line in Coconut source)
        if TYPE_CHECKING:  #267 (line in Coconut source)
            c = _coconut.typing.cast(_coconut.typing.Any, None)  #268 (line in Coconut source)
        else:  #267 (line in Coconut source)
            try: c = _coconut_lambda_locals_0['c'] if 'c' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #267 (line in Coconut source)
            except _coconut.NameError: pass  #267 (line in Coconut source)
        @_coconut_tco  #267 (line in Coconut source)
        def _coconut_lambda_0(im_: InsertMode):  #268 (line in Coconut source)
            return _coconut_tail_call_of(change(_coconut_partial(insertChar, c))(im_).__bind__)(lambda _: Result(Just(c)))  #268 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"InsertMode": lambda: InsertMode})  #267 (line in Coconut source)



        return _coconut_lambda_0  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def _coconut_lambda_1(im_: InsertMode):  #273 (line in Coconut source)
        return _coconut_tail_call_of(clearScreenCmd(im_).__bind__)(_one_char)  #273 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"InsertMode": lambda: InsertMode})  #267 (line in Coconut source)



    return _coconut_tail_call_of(keyChoiceCmd([  #267 (line in Coconut source)
        useChar(lambda c: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: c, ))))),  #268 (line in Coconut source)
        keyMap(  #269 (line in Coconut source)
            {ctrlChar("l"): (_coconut_lambda_1), ctrlChar("d"): failCmd})])  #270 (line in Coconut source)
        )(im)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_char)  #267 (line in Coconut source)


@do  #275 (line in Coconut source)
async def _file_char(source: T.Any) -> _IO[Maybe[str]]:  #276 (line in Coconut source)
    ended = await hIsEOF(source)  #277 (line in Coconut source)
    if ended:  #278 (line in Coconut source)
        return _IO.__pure__(Nothing())  #279 (line in Coconut source)
    c = await hGetChar(source)  #280 (line in Coconut source)
    if not c.isprintable():  #281 (line in Coconut source)
        return _file_char(source)  #282 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    def _coconut_lambda_2(_: EOFError):  #283 (line in Coconut source)
        return _coconut_tail_call_of(_IO.__pure__)(False)  #283 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"EOFError": lambda: EOFError})  #283 (line in Coconut source)



    ready = await handle((_coconut_lambda_2), hReady(source))  #283 (line in Coconut source)
    following = await (hLookAhead(source) if ready else _IO.__pure__(""))  #284 (line in Coconut source)
    if following == "\n":  #285 (line in Coconut source)
        await hGetChar(source)  #286 (line in Coconut source)
    return pure(Just(c))  #287 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_char)  #275 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def getInputChar(prompt: str) -> InputT[T.Any, Maybe[str]]:  #290 (line in Coconut source)
    """
    getInputChar :: (MonadIO m, MonadMask m) => String -> InputT m (Maybe Char)
    -- read one printable character, without waiting for a newline (though
    --  one that's after it in a file is skipped)
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(_prompted)(  #296 (line in Coconut source)
        lambda env, terminal, prefix: _editing(env, terminal, prefix, _one_char(emptyIM), emptyIM), _file_char, prompt)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getInputChar)  #290 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def waitForAnyKey(prompt: str) -> InputT[T.Any, bool]:  #301 (line in Coconut source)
    """
    waitForAnyKey :: (MonadIO m, MonadMask m) => String -> InputT m Bool
    -- False if it's control-D, or the end of the file
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(_prompted)(  #306 (line in Coconut source)
        lambda env, terminal, prefix: _editing(env, terminal, prefix, keyChoiceCmd([  #307 (line in Coconut source)
            keyMap({ctrlChar("d"): (lambda _: Result(False))}),  #308 (line in Coconut source)
            KeyMap(lambda _: Just((True, lambda _: Result(True))))])(  #309 (line in Coconut source)
        emptyIM), emptyIM),  #310 (line in Coconut source)
        lambda source: hIsEOF(source).__bind__(  #311 (line in Coconut source)
            lambda ended: _IO.__pure__(False) if ended else hGetChar(source).__fmap__(const(True))),  #312 (line in Coconut source)
        prompt)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitForAnyKey)  #301 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def _password_keys(password: Password) -> CmdM[Maybe[str]]:  #318 (line in Coconut source)
    return _coconut_tail_call_of(keyChoiceCmd([  #318 (line in Coconut source)
        keyMap({  #319 (line in Coconut source)
            simpleChar("\n"): finish,  #320 (line in Coconut source)
            ctrlChar("d"): failCmd if not password.passwordState else finish}),  #321 (line in Coconut source)
        doAfter(keyMap({  #323 (line in Coconut source)
            simpleKey(Backspace()): change(deletePasswordChar),  #324 (line in Coconut source)
            ctrlChar("l"): clearScreenCmd}),  #325 (line in Coconut source)
        _password_keys),  #326 (line in Coconut source)
        doAfter(useChar(lambda c: change(_coconut_partial(addPasswordChar, c))), _password_keys)])  #327 (line in Coconut source)
        )(password)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_password_keys)  #318 (line in Coconut source)


@do  #331 (line in Coconut source)
async def _without_echo(source: T.Any) -> _IO[Maybe[str]]:  #332 (line in Coconut source)
    is_terminal = await hIsTerminalDevice(source)  #333 (line in Coconut source)
    if not is_terminal:  #334 (line in Coconut source)
        return _file_line(source)  #335 (line in Coconut source)
    return bracket(  #336 (line in Coconut source)
        hGetEcho(source), _coconut_partial(hSetEcho, source), lambda _: hSetEcho(source, False).__bind__(lambda _: _file_line(source)))  #337 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_echo)  #331 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def getPassword(mask: Maybe[str], prompt: str) -> InputT[T.Any, Maybe[str]]:  #341 (line in Coconut source)
    """
    getPassword :: (MonadIO m, MonadMask m) => Maybe Char -> String -> InputT m (Maybe String)
    -- a line that's not shown: Just("*") shows a * for each character of
    --  it, and Nothing doesn't show anything
    """  #346 (line in Coconut source)
    _coconut_where_empty_0 = Password("", mask)  #350 (line in Coconut source)


    return _coconut_tail_call_of(_prompted)(  #347 (line in Coconut source)
        lambda env, terminal, prefix: _editing(env, terminal, prefix, _password_keys(_coconut_where_empty_0), _coconut_where_empty_0), _without_echo, prompt)  #348 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPassword)  #341 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #353 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def handleInterrupt(handler: T.Any, m: InputT[_coconut_typevar_M_0, _coconut_typevar_A_0]) -> InputT[_coconut_typevar_M_0, _coconut_typevar_A_0]:  #353 (line in Coconut source)
    """
    handleInterrupt :: MonadMask m => m a -> m a -> m a
    -- run handler if m throws an Interrupt (see withInterrupt)
    """  #357 (line in Coconut source)
    def _coconut_lambda_3(_: Interrupt):  #358 (line in Coconut source)
        return handler  #358 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"Interrupt": lambda: Interrupt})  #358 (line in Coconut source)



    return _coconut_tail_call_of(handle)((_coconut_lambda_3), m)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleInterrupt)  #353 (line in Coconut source)


__all__ = [  #361 (line in Coconut source)
    "InputT",  #362 (line in Coconut source)
    "asInputT",  #363 (line in Coconut source)
    "runInputT",  #364 (line in Coconut source)
    "runInputTWithPrefs",  #365 (line in Coconut source)
    "runInputTBehavior",  #366 (line in Coconut source)
    "runInputTBehaviorWithPrefs",  #367 (line in Coconut source)
    "mapInputT",  #368 (line in Coconut source)
    "withRunInBase",  #369 (line in Coconut source)
    "Behavior",  #370 (line in Coconut source)
    "defaultBehavior",  #371 (line in Coconut source)
    "preferTerm",  #372 (line in Coconut source)
    "useFile",  #373 (line in Coconut source)
    "useFileHandle",  #374 (line in Coconut source)
    "useTermHandles",  #375 (line in Coconut source)
    "useTermHandlesWith",  #376 (line in Coconut source)
    "Settings",  #377 (line in Coconut source)
    "defaultSettings",  #378 (line in Coconut source)
    "setComplete",  #379 (line in Coconut source)
    "Prefs",  #380 (line in Coconut source)
    "defaultPrefs",  #381 (line in Coconut source)
    "readPrefs",  #382 (line in Coconut source)
    "Completion",  #383 (line in Coconut source)
    "CompletionFunc",  #384 (line in Coconut source)
    "noCompletion",  #385 (line in Coconut source)
    "simpleCompletion",  #386 (line in Coconut source)
    "fallbackCompletion",  #387 (line in Coconut source)
    "completeWord",  #388 (line in Coconut source)
    "completeWord_",  #389 (line in Coconut source)
    "completeWordWithPrev",  #390 (line in Coconut source)
    "completeWordWithPrev_",  #391 (line in Coconut source)
    "completeQuotedWord",  #392 (line in Coconut source)
    "completeFilename",  #393 (line in Coconut source)
    "listFiles",  #394 (line in Coconut source)
    "filenameWordBreakChars",  #395 (line in Coconut source)
    "outputStr",  #396 (line in Coconut source)
    "outputStrLn",  #397 (line in Coconut source)
    "getExternalPrint",  #398 (line in Coconut source)
    "haveTerminalUI",  #399 (line in Coconut source)
    "getHistory",  #400 (line in Coconut source)
    "putHistory",  #401 (line in Coconut source)
    "modifyHistory",  #402 (line in Coconut source)
    "getInputLine",  #403 (line in Coconut source)
    "getInputLineWithInitial",  #404 (line in Coconut source)
    "getInputChar",  #405 (line in Coconut source)
    "waitForAnyKey",  #406 (line in Coconut source)
    "getPassword",  #407 (line in Coconut source)
    "Interrupt",  #408 (line in Coconut source)
    "withInterrupt",  #409 (line in Coconut source)
    "handleInterrupt"]  #410 (line in Coconut source)
