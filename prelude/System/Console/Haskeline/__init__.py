#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeccd7639

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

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
from prelude.System.Console.Haskeline.Completion import Completion  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import CompletionFunc  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeFilename  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeQuotedWord  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWord  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWord_  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWordWithPrev  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeWordWithPrev_  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import fallbackCompletion  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import filenameWordBreakChars  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import listFiles  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import noCompletion  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import simpleCompletion  #55 (line in Coconut source)
from prelude.System.Console.Haskeline.Emacs import emacsCommands  #70 (line in Coconut source)
from prelude.System.Console.Haskeline.History import History  #71 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistory  #71 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistoryRemovingAllDupes  #71 (line in Coconut source)
from prelude.System.Console.Haskeline.History import addHistoryUnlessConsecutiveDupe  #71 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import Behavior  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import Env  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import InputT  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import Settings  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import asInputT  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import defaultBehavior  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import defaultSettings  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import inputT  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import mapInputT  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import preferTerm  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputT  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputTBehavior  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputTBehaviorWithPrefs  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import runInputTWithPrefs  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import setComplete  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useFile  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useFileHandle  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useTermHandles  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import useTermHandlesWith  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import withInterrupt  #77 (line in Coconut source)
from prelude.System.Console.Haskeline.InputT import withRunInBase  #77 (line in Coconut source)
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
from prelude.System.Console.Haskeline.Prefs import AlwaysAdd  #119 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import IgnoreConsecutive  #119 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Prefs  #119 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Vi as _Vi  #119 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import defaultPrefs  #119 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import readPrefs  #119 (line in Coconut source)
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
        if not TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #197 (line in Coconut source)
        if not _coconut_match_check_0:  #199 (line in Coconut source)
            if not TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Prefs if TYPE_CHECKING or _coconut_type(Prefs) is _coconut_type else _coconut_checkable(Prefs))) if _coconut_match_args_len == 1 else False  #199 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #199 (line in Coconut source)
                if _coconut_match_args_len == 1:  #199 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #199 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, Prefs if TYPE_CHECKING or _coconut_type(Prefs) is _coconut_type else _coconut_checkable(Prefs))):  #199 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Prefs, 'Prefs', 0, ('historyDuplicates',), dubstar=True)  #199 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #199 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_1, 'historyDuplicates', _coconut_sentinel)  #199 (line in Coconut source)
                            if (_coconut_match_temp_2 is not _coconut_sentinel) and (_coconut.isinstance(_coconut_match_temp_2, AlwaysAdd if TYPE_CHECKING or _coconut_type(AlwaysAdd) is _coconut_type else _coconut_checkable(AlwaysAdd))):  #199 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, AlwaysAdd, 'AlwaysAdd', 0)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #199 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #199 (line in Coconut source)
                                        _coconut_match_check_0 = True  #199 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #199 (line in Coconut source)
                                    _coconut_match_check_0 = None  #199 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_2, AlwaysAdd, 'AlwaysAdd', 0, ())  #199 (line in Coconut source)
                if _coconut_match_check_0:  #199 (line in Coconut source)

                    return addHistory  #199 (line in Coconut source)

        if not _coconut_match_check_0:  #200 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #200 (line in Coconut source)
                if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #200 (line in Coconut source)
                    if (not TYPE_CHECKING or  #200 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_4, Prefs if TYPE_CHECKING or  #201 (line in Coconut source)
                        _coconut_type(  #200 (line in Coconut source)
                        Prefs) is _coconut_type else _coconut_checkable(Prefs))):  #201 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Prefs, 'Prefs', 0, ('historyDuplicates',), dubstar=True) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  #200 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #200 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_4, 'historyDuplicates', _coconut_sentinel)  #200 (line in Coconut source)
                            if (_coconut_match_temp_6 is not _coconut_sentinel) and (  #200 (line in Coconut source)
                                _coconut.isinstance(_coconut_match_temp_6, IgnoreConsecutive if TYPE_CHECKING or _coconut_type(IgnoreConsecutive) is _coconut_type else _coconut_checkable(IgnoreConsecutive))):  #201 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, IgnoreConsecutive, 'IgnoreConsecutive', 0)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #200 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                        _coconut_match_check_0 = True  #200 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #200 (line in Coconut source)
                                    _coconut_match_check_0 = None  #200 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_6, IgnoreConsecutive, 'IgnoreConsecutive', 0, ())  #200 (line in Coconut source)
                if _coconut_match_check_0:  #200 (line in Coconut source)

                    return addHistoryUnlessConsecutiveDupe  #202 (line in Coconut source)

        if not _coconut_match_check_0:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_0 = True  #203 (line in Coconut source)
            if _coconut_match_check_0:  #203 (line in Coconut source)

                return addHistoryRemovingAllDupes  #203 (line in Coconut source)



        if not _coconut_match_check_0:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _adder', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #197 (line in Coconut source)




if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _add_line(env: Env, result: Maybe[str]) -> _IO[T.Any]:  #206 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        if _coconut.isinstance(result, Just):  #208 (line in Coconut source)
            line = _coconut.data_fields_tuple(_coconut.fields_of(Just)(result))[0]  #208 (line in Coconut source)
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
                _coconut_match_temp_8 = _coconut_match_args[1]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #208 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_9[0]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_1 = True  #208 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #208 (line in Coconut source)
                        _coconut_match_check_1 = None  #208 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #208 (line in Coconut source)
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






        if not _coconut_match_check_1:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add_line', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #206 (line in Coconut source)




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
            _coconut_match_set_name_terminal = _coconut.unmatched  #226 (line in Coconut source)
            terminal = _coconut.unmatched  #226 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #226 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #226 (line in Coconut source)
                _coconut_match_set_name_terminal = _coconut_match_temp_10[0]  #226 (line in Coconut source)
                _coconut_case_match_check_0 = True  #226 (line in Coconut source)
        if _coconut_case_match_check_0:  #226 (line in Coconut source)
            terminal = _coconut_match_set_name_terminal  #226 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #226 (line in Coconut source)
            return _coconut_tail_call_of((bind))(liftIO(env.term.putStrOut(prompt[:len(prompt) - len(last)])),  #226 (line in Coconut source)
                (lambda _: on_terminal(env, terminal, stringToGraphemes(last))))  #227 (line in Coconut source)
        return _coconut_tail_call_of(liftIO)(  #229 (line in Coconut source)
            env.term.putStrOut(prompt).__bind__(lambda _: on_file(env.term.source)))  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"Env": lambda: Env, "T": lambda: T})  #224 (line in Coconut source)


    return _coconut_tail_call_of(inputT)(run)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prompted)  #216 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _editing(  #236 (line in Coconut source)
    env: Env,  #237 (line in Coconut source)
    terminal: Terminal,  #238 (line in Coconut source)
    prefix: Graphemes,  #239 (line in Coconut source)
    command: CmdM[T.Any],  #240 (line in Coconut source)
    state: LineState  #241 (line in Coconut source)
    ) -> T.Any:  #242 (line in Coconut source)
    """Run a command, which starts from a state, on a terminal, in the monad under InputT."""  #243 (line in Coconut source)

    @_coconut_tco  #245 (line in Coconut source)
    def start(lines: History, ring: T.Any) -> _coconut.typing.Union[Done, Waiting]:  #245 (line in Coconut source)
        shown = lineChars(prefix, state)  #246 (line in Coconut source)
        editor = Editor(  #247 (line in Coconut source)
            env.prefs,  #248 (line in Coconut source)
            terminal.size(),  #249 (line in Coconut source)
            histLog(lines.histLines),  #250 (line in Coconut source)
            killRing=ring,  #251 (line in Coconut source)
            vi=emptyViState)  #252 (line in Coconut source)
        terminal.write(drawLineDiff(editor.size[0], ((), ()), shown))  #254 (line in Coconut source)
        return _coconut_tail_call_of(runCommand)(terminal, prefix, shown, command, editor)  #255 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(start, None, lambda: {"History": lambda: History, "T": lambda: T, "_coconut": lambda: _coconut, "Done": lambda: Done, "Waiting": lambda: Waiting})  #245 (line in Coconut source)


    if TYPE_CHECKING:  #257 (line in Coconut source)
        @_coconut_tco  #257 (line in Coconut source)
        def go_on(result: _coconut.typing.Union[Done, Waiting]) -> T.Any:  #257 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #257 (line in Coconut source)
                if _coconut.isinstance(result, _coconut.unhandled_data_type(Done, 2)[0] or Done) or _coconut.isinstance(result, _coconut.unhandled_data_type(Waiting, 5)[0] or Waiting):  #257 (line in Coconut source)
                    pass  #257 (line in Coconut source)
                else:  #257 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #257 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, Done, 'Done', 2)  # type: _coconut_matched_fields  #259 (line in Coconut source)
            _coconut_case_fields_4 = _coconut_match_fields(None, Waiting, 'Waiting', 5)  # type: _coconut_matched_fields  #262 (line in Coconut source)
            if _coconut.isinstance(result, Done):  #259 (line in Coconut source)
                value = _coconut.data_fields_tuple(_coconut.fields_of(Done)(result))[0]  #259 (line in Coconut source)
                _coconut_case_editor_0 = _coconut.data_fields_tuple(_coconut.fields_of(Done)(result))[1]  #259 (line in Coconut source)
                return ((bind)(liftIO(writeIORef(env.killRing, _coconut_case_editor_0.killRing)), (lambda _: pure(value))))  #260 (line in Coconut source)
            if _coconut.isinstance(result, Waiting):  #263 (line in Coconut source)
                shown = _coconut.data_fields_tuple(_coconut.fields_of(Waiting)(result))[0]  #263 (line in Coconut source)
                _coconut_case_editor_1 = _coconut.data_fields_tuple(_coconut.fields_of(Waiting)(result))[1]  #263 (line in Coconut source)
                line = _coconut.data_fields_tuple(_coconut.fields_of(Waiting)(result))[2]  #263 (line in Coconut source)
                next_ = _coconut.data_fields_tuple(_coconut.fields_of(Waiting)(result))[3]  #263 (line in Coconut source)
                keys = _coconut.data_fields_tuple(_coconut.fields_of(Waiting)(result))[4]  #263 (line in Coconut source)
                return (bind)(env.settings.complete(line),  #264 (line in Coconut source)
                    (lambda found:  #265 (line in Coconut source)
                    (bind)(  #269 (line in Coconut source)
                    liftIO(  #265 (line in Coconut source)
                        _IO(  #266 (line in Coconut source)
                            lambda: runCommand(terminal, prefix, shown, next_(found), _coconut_case_editor_1, keys))),  #267 (line in Coconut source)
                    go_on)))  #269 (line in Coconut source)

            raise _coconut.NotImplementedError  #257 (line in Coconut source)
    else:  #257 (line in Coconut source)
        @_coconut_tco  #257 (line in Coconut source)
        @_coconut_match_params('1 result', {"result": '_coconut.typing.Union[Done, Waiting]', "return": 'T.Any'}, closure={"_coconut": lambda: _coconut, "Done": lambda: Done, "Waiting": lambda: Waiting, "T": lambda: T})  #257 (line in Coconut source)
        def go_on(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #257 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
            if not _coconut_match_check_2:  #259 (line in Coconut source)
                if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #259 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #259 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Done, 'Done', 2)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #259 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_12[0]  #259 (line in Coconut source)
                            _coconut_match_set_name_editor = _coconut_match_temp_12[1]  #259 (line in Coconut source)
                            if not _coconut_match_kwargs:  #259 (line in Coconut source)
                                _coconut_match_check_2 = True  #259 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #259 (line in Coconut source)
                            _coconut_match_check_2 = None  #259 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_11, Done, 'Done', 2, ())  #259 (line in Coconut source)
                if _coconut_match_check_2:  #259 (line in Coconut source)
                    value = _coconut_match_set_name_value  #259 (line in Coconut source)
                    editor = _coconut_match_set_name_editor  #259 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(liftIO(writeIORef(env.killRing, editor.killRing)), (lambda _: pure(value)))  #260 (line in Coconut source)

            if not _coconut_match_check_2:  #262 (line in Coconut source)
                if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #262 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, Waiting if TYPE_CHECKING or _coconut_type(  #262 (line in Coconut source)
                        Waiting) is _coconut_type else _coconut_checkable(Waiting)):  #263 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Waiting, 'Waiting', 5)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #262 (line in Coconut source)
                            _coconut_match_set_name_shown = _coconut_match_temp_14[0]  #262 (line in Coconut source)
                            _coconut_match_set_name_editor = _coconut_match_temp_14[1]  #262 (line in Coconut source)
                            _coconut_match_set_name_line = _coconut_match_temp_14[2]  #262 (line in Coconut source)
                            _coconut_match_set_name_next_ = _coconut_match_temp_14[3]  #262 (line in Coconut source)
                            _coconut_match_set_name_keys = _coconut_match_temp_14[4]  #262 (line in Coconut source)
                            if not _coconut_match_kwargs:  #262 (line in Coconut source)
                                _coconut_match_check_2 = True  #262 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #262 (line in Coconut source)
                            _coconut_match_check_2 = None  #262 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_13, Waiting, 'Waiting', 5, ())  #262 (line in Coconut source)
                if _coconut_match_check_2:  #262 (line in Coconut source)
                    shown = _coconut_match_set_name_shown  #262 (line in Coconut source)
                    editor = _coconut_match_set_name_editor  #262 (line in Coconut source)
                    line = _coconut_match_set_name_line  #262 (line in Coconut source)
                    next_ = _coconut_match_set_name_next_  #262 (line in Coconut source)
                    keys = _coconut_match_set_name_keys  #262 (line in Coconut source)

                    return _coconut_tail_call_of((bind))(env.settings.complete(line),  #264 (line in Coconut source)
                        (lambda found:  #265 (line in Coconut source)
                        (bind)(  #269 (line in Coconut source)
                        liftIO(  #265 (line in Coconut source)
                            _IO(  #266 (line in Coconut source)
                                lambda: runCommand(terminal, prefix, shown, next_(found), editor, keys))),  #267 (line in Coconut source)
                        go_on)))  #269 (line in Coconut source)


            if not _coconut_match_check_2:  #257 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go_on', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #257 (line in Coconut source)




    started = readIORef(env.history).__bind__(  #272 (line in Coconut source)
        lambda lines: readIORef(env.killRing).__bind__(  #273 (line in Coconut source)
            lambda ring: _IO(lambda: start(lines, ring))))  #274 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #277 (line in Coconut source)
        liftIO(_IO(lambda: terminal.enter(env.prefs))),  #278 (line in Coconut source)
        lambda before: liftIO(_IO(lambda: terminal.leave(before))),  #279 (line in Coconut source)
        lambda _: (bind)(liftIO(started), go_on))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_editing)  #236 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _file_line(source: T.Any) -> _IO[Maybe[str]]:  #284 (line in Coconut source)
    return _coconut_tail_call_of(hIsEOF(source).__bind__)(  #285 (line in Coconut source)
        lambda ended: _IO.__pure__(Nothing()) if ended else hGetLine(source).__fmap__(Just))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_line)  #284 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def _edited_line(  #290 (line in Coconut source)
    initial: InsertMode,  #291 (line in Coconut source)
    env: Env,  #292 (line in Coconut source)
    terminal: Terminal,  #293 (line in Coconut source)
    prefix: Graphemes  #294 (line in Coconut source)
    ) -> T.Any:  #295 (line in Coconut source)
    return _coconut_tail_call_of(_editing)(  #296 (line in Coconut source)
        env,  #297 (line in Coconut source)
        terminal,  #298 (line in Coconut source)
        prefix,  #299 (line in Coconut source)
        (viCommands if env.prefs.editMode == _Vi() else emacsCommands)(initial),  #300 (line in Coconut source)
        initial)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_edited_line)  #290 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _line(prompt: str, initial: InsertMode) -> InputT[T.Any, Maybe[str]]:  #305 (line in Coconut source)
    return _coconut_tail_call_of(_prompted(_coconut_partial(_edited_line, initial), _file_line, prompt).__bind__)(  #306 (line in Coconut source)
        lambda line: inputT(  #307 (line in Coconut source)
            lambda env: (bind)(liftIO(_add_line(env, line)), (lambda _: pure(line)))))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #305 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def getInputLine(prompt: str) -> InputT[T.Any, Maybe[str]]:  #313 (line in Coconut source)
    """
    getInputLine :: (MonadIO m, MonadMask m) => String -> InputT m (Maybe String)
    -- read a line, or Nothing if control-D is pressed (or the file ends)
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(_line)(prompt, emptyIM)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getInputLine)  #313 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def getInputLineWithInitial(  #321 (line in Coconut source)
    prompt: str,  #322 (line in Coconut source)
    initial: (_coconut.typing.Tuple[str, str])  #323 (line in Coconut source)
    ) -> InputT[T.Any, Maybe[str]]:  #324 (line in Coconut source)
    """
    getInputLineWithInitial :: (MonadIO m, MonadMask m) => String -> (String, String) -> InputT m (Maybe String)
    -- a line that starts with some text, to the left of the cursor and to
    --  the right of it, that can be edited (unless it's from a file)
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(_line)(  #330 (line in Coconut source)
        prompt, insertString(initial[0], InsertMode((), stringToGraphemes(initial[1]))))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getInputLineWithInitial)  #321 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def _one_char(im: InsertMode) -> CmdM[Maybe[str]]:  #335 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #335 (line in Coconut source)
        if TYPE_CHECKING:  #335 (line in Coconut source)
            c = _coconut.typing.cast(_coconut.typing.Any, None)  #335 (line in Coconut source)
        else:  #335 (line in Coconut source)
            try: c = _coconut_lambda_locals_0['c'] if 'c' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #335 (line in Coconut source)
            except _coconut.NameError: pass  #335 (line in Coconut source)
        @_coconut_tco  #335 (line in Coconut source)
        def _coconut_lambda_0(im_: InsertMode):  #338 (line in Coconut source)
            return _coconut_tail_call_of(change(_coconut_partial(insertChar, c))(im_).__bind__)(  #338 (line in Coconut source)
                            lambda _: Result(Just(c)))  #339 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"InsertMode": lambda: InsertMode})  #335 (line in Coconut source)




        return _coconut_lambda_0  #335 (line in Coconut source)
    @_coconut_tco  #335 (line in Coconut source)
    def _coconut_lambda_1(im_: InsertMode):  #346 (line in Coconut source)
        return _coconut_tail_call_of(clearScreenCmd(im_).__bind__)(_one_char)  #346 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"InsertMode": lambda: InsertMode})  #335 (line in Coconut source)



    return _coconut_tail_call_of(keyChoiceCmd([  #335 (line in Coconut source)
        useChar(lambda c: (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: c, ))))),  #336 (line in Coconut source)
        keyMap({  #343 (line in Coconut source)
                ctrlChar("l"): (_coconut_lambda_1),  #345 (line in Coconut source)
                ctrlChar("d"): failCmd})])  #348 (line in Coconut source)
        )(im)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_char)  #335 (line in Coconut source)


@do  #354 (line in Coconut source)
@_coconut_lazy_annotated  #355 (line in Coconut source)
async def _file_char(source: T.Any) -> _IO[Maybe[str]]:  #355 (line in Coconut source)
    ended = await hIsEOF(source)  #356 (line in Coconut source)
    if ended:  #357 (line in Coconut source)
        return _IO.__pure__(Nothing())  #358 (line in Coconut source)
    c = await hGetChar(source)  #359 (line in Coconut source)
    if not c.isprintable():  #360 (line in Coconut source)
        return _file_char(source)  #361 (line in Coconut source)
    @_coconut_tco  #362 (line in Coconut source)
    def _coconut_lambda_2(_: EOFError):  #362 (line in Coconut source)
        return _coconut_tail_call_of(_IO.__pure__)(False)  #362 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"EOFError": lambda: EOFError})  #362 (line in Coconut source)



    ready = await handle((_coconut_lambda_2), hReady(source))  #362 (line in Coconut source)
    following = await (hLookAhead(source) if ready else _IO.__pure__(""))  #363 (line in Coconut source)
    if following == "\n":  #364 (line in Coconut source)
        await hGetChar(source)  #365 (line in Coconut source)
    return pure(Just(c))  #366 (line in Coconut source)



@_coconut_tco  #369 (line in Coconut source)
def getInputChar(prompt: str) -> InputT[T.Any, Maybe[str]]:  #369 (line in Coconut source)
    """
    getInputChar :: (MonadIO m, MonadMask m) => String -> InputT m (Maybe Char)
    -- read one printable character, without waiting for a newline (though
    --  one that's after it in a file is skipped)
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(_prompted)(  #375 (line in Coconut source)
        lambda env, terminal, prefix: _editing(  #376 (line in Coconut source)
            env, terminal, prefix, _one_char(emptyIM), emptyIM),  #377 (line in Coconut source)
        _file_char,  #379 (line in Coconut source)
        prompt)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getInputChar)  #369 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def waitForAnyKey(prompt: str) -> InputT[T.Any, bool]:  #384 (line in Coconut source)
    """
    waitForAnyKey :: (MonadIO m, MonadMask m) => String -> InputT m Bool
    -- False if it's control-D, or the end of the file
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(_prompted)(  #389 (line in Coconut source)
        lambda env, terminal, prefix: _editing(env, terminal, prefix, keyChoiceCmd([  #390 (line in Coconut source)
            keyMap({ctrlChar("d"): (lambda _: Result(False))}),  #391 (line in Coconut source)
            KeyMap(lambda _: Just((True, lambda _: Result(True))))])(  #392 (line in Coconut source)
        emptyIM), emptyIM),  #393 (line in Coconut source)
        lambda source: hIsEOF(source).__bind__(  #394 (line in Coconut source)
            lambda ended: _IO.__pure__(False) if ended else hGetChar(source).__fmap__(  #395 (line in Coconut source)
                const(True))),  #396 (line in Coconut source)
        prompt)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitForAnyKey)  #384 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def _password_keys(password: Password) -> CmdM[Maybe[str]]:  #403 (line in Coconut source)
    return _coconut_tail_call_of(keyChoiceCmd([  #403 (line in Coconut source)
        keyMap({  #404 (line in Coconut source)
            simpleChar("\n"): finish,  #405 (line in Coconut source)
            ctrlChar("d"): failCmd if not password.passwordState else finish}),  #406 (line in Coconut source)
        doAfter(keyMap({  #408 (line in Coconut source)
            simpleKey(Backspace()): change(deletePasswordChar),  #409 (line in Coconut source)
            ctrlChar("l"): clearScreenCmd}),  #410 (line in Coconut source)
        _password_keys),  #411 (line in Coconut source)
        doAfter(useChar(lambda c: change(_coconut_partial(addPasswordChar, c))), _password_keys)])  #412 (line in Coconut source)
        )(password)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_password_keys)  #403 (line in Coconut source)


@do  #416 (line in Coconut source)
@_coconut_lazy_annotated  #417 (line in Coconut source)
async def _without_echo(source: T.Any) -> _IO[Maybe[str]]:  #417 (line in Coconut source)
    is_terminal = await hIsTerminalDevice(source)  #418 (line in Coconut source)
    if not is_terminal:  #419 (line in Coconut source)
        return _file_line(source)  #420 (line in Coconut source)
    return bracket(  #421 (line in Coconut source)
        hGetEcho(source),  #422 (line in Coconut source)
        _coconut_partial(hSetEcho, source),  #423 (line in Coconut source)
        lambda _: hSetEcho(source, False).__bind__(lambda _: _file_line(source)))  #424 (line in Coconut source)



@_coconut_tco  #428 (line in Coconut source)
def getPassword(mask: Maybe[str], prompt: str) -> InputT[T.Any, Maybe[str]]:  #428 (line in Coconut source)
    """
    getPassword :: (MonadIO m, MonadMask m) => Maybe Char -> String -> InputT m (Maybe String)
    -- a line that's not shown: Just("*") shows a * for each character of
    --  it, and Nothing doesn't show anything
    """  #433 (line in Coconut source)
    _coconut_where_empty_0 = Password("", mask)  #441 (line in Coconut source)


    return _coconut_tail_call_of(_prompted)(  #434 (line in Coconut source)
        lambda env, terminal, prefix: _editing(  #435 (line in Coconut source)
            env, terminal, prefix, _password_keys(_coconut_where_empty_0), _coconut_where_empty_0),  #436 (line in Coconut source)
        _without_echo,  #438 (line in Coconut source)
        prompt)  #439 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPassword)  #428 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #444 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #444 (line in Coconut source)

@_coconut_tco  #448 (line in Coconut source)
def handleInterrupt(handler: T.Any, m: InputT[_coconut_typevar_M_0, _coconut_typevar_A_0]) -> InputT[_coconut_typevar_M_0, _coconut_typevar_A_0]:  #444 (line in Coconut source)
    """
    handleInterrupt :: MonadMask m => m a -> m a -> m a
    -- run handler if m throws an Interrupt (see withInterrupt)
    """  #448 (line in Coconut source)
    def _coconut_lambda_3(_: Interrupt):  #449 (line in Coconut source)
        return handler  #449 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"Interrupt": lambda: Interrupt})  #449 (line in Coconut source)



    return _coconut_tail_call_of(handle)((_coconut_lambda_3), m)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleInterrupt)  #444 (line in Coconut source)


__all__ = [  #452 (line in Coconut source)
    "InputT",  #453 (line in Coconut source)
    "asInputT",  #454 (line in Coconut source)
    "runInputT",  #455 (line in Coconut source)
    "runInputTWithPrefs",  #456 (line in Coconut source)
    "runInputTBehavior",  #457 (line in Coconut source)
    "runInputTBehaviorWithPrefs",  #458 (line in Coconut source)
    "mapInputT",  #459 (line in Coconut source)
    "withRunInBase",  #460 (line in Coconut source)
    "Behavior",  #461 (line in Coconut source)
    "defaultBehavior",  #462 (line in Coconut source)
    "preferTerm",  #463 (line in Coconut source)
    "useFile",  #464 (line in Coconut source)
    "useFileHandle",  #465 (line in Coconut source)
    "useTermHandles",  #466 (line in Coconut source)
    "useTermHandlesWith",  #467 (line in Coconut source)
    "Settings",  #468 (line in Coconut source)
    "defaultSettings",  #469 (line in Coconut source)
    "setComplete",  #470 (line in Coconut source)
    "Prefs",  #471 (line in Coconut source)
    "defaultPrefs",  #472 (line in Coconut source)
    "readPrefs",  #473 (line in Coconut source)
    "Completion",  #474 (line in Coconut source)
    "CompletionFunc",  #475 (line in Coconut source)
    "noCompletion",  #476 (line in Coconut source)
    "simpleCompletion",  #477 (line in Coconut source)
    "fallbackCompletion",  #478 (line in Coconut source)
    "completeWord",  #479 (line in Coconut source)
    "completeWord_",  #480 (line in Coconut source)
    "completeWordWithPrev",  #481 (line in Coconut source)
    "completeWordWithPrev_",  #482 (line in Coconut source)
    "completeQuotedWord",  #483 (line in Coconut source)
    "completeFilename",  #484 (line in Coconut source)
    "listFiles",  #485 (line in Coconut source)
    "filenameWordBreakChars",  #486 (line in Coconut source)
    "outputStr",  #487 (line in Coconut source)
    "outputStrLn",  #488 (line in Coconut source)
    "getExternalPrint",  #489 (line in Coconut source)
    "haveTerminalUI",  #490 (line in Coconut source)
    "getHistory",  #491 (line in Coconut source)
    "putHistory",  #492 (line in Coconut source)
    "modifyHistory",  #493 (line in Coconut source)
    "getInputLine",  #494 (line in Coconut source)
    "getInputLineWithInitial",  #495 (line in Coconut source)
    "getInputChar",  #496 (line in Coconut source)
    "waitForAnyKey",  #497 (line in Coconut source)
    "getPassword",  #498 (line in Coconut source)
    "Interrupt",  #499 (line in Coconut source)
    "withInterrupt",  #500 (line in Coconut source)
    "handleInterrupt"]  #501 (line in Coconut source)
